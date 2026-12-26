// All accounts, orders and progress live in one SQLite-backed Durable Object. It handles one call at a time,
// so "one order opens one account" and "one device at a time" cannot be raced.
import { DurableObject } from 'cloudflare:workers';
const DAY = 864e5, SESSION = 60 * DAY;

export class Store extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    for (const q of [
      `CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY, name TEXT UNIQUE, salt TEXT, pass TEXT, rsalt TEXT, rec TEXT, paid INTEGER NOT NULL DEFAULT 0, blocked INTEGER NOT NULL DEFAULT 0, via TEXT, created INTEGER NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS idents(ident TEXT PRIMARY KEY, uid TEXT NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, uid TEXT NOT NULL, created INTEGER NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS devices(uid TEXT, dev TEXT, last INTEGER, PRIMARY KEY(uid, dev))`,
      `CREATE TABLE IF NOT EXISTS orders(id TEXT PRIMARY KEY, uid TEXT NOT NULL, price TEXT, cur TEXT, capture TEXT, state TEXT NOT NULL, created INTEGER NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS progress(uid TEXT PRIMARY KEY, data TEXT NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS gifts(code TEXT PRIMARY KEY, uid TEXT, created INTEGER NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS hits(k TEXT PRIMARY KEY, n INTEGER NOT NULL, until INTEGER NOT NULL)`,
      `CREATE TABLE IF NOT EXISTS accepts(uid TEXT, version TEXT, at INTEGER, PRIMARY KEY(uid, version))`,
      `CREATE TABLE IF NOT EXISTS msgs(id TEXT PRIMARY KEY, uid TEXT, kind TEXT, who TEXT, reply TEXT, ref TEXT, text TEXT, created INTEGER, done INTEGER)`,
      `CREATE INDEX IF NOT EXISTS s_uid ON sessions(uid)`, `CREATE INDEX IF NOT EXISTS o_uid ON orders(uid)`, `CREATE INDEX IF NOT EXISTS o_cap ON orders(capture)`,
    ]) this.sql.exec(q);
    this.via = env.PAYPAL_ENV === 'live' ? 'paypal' : 'test';
    // accounts opened with pretend money close the moment real payments start
    if (this.via === 'paypal') { this.sql.exec(`UPDATE orders SET state='test' WHERE state='paid' AND uid IN (SELECT id FROM users WHERE via='test')`); this.sql.exec(`UPDATE users SET paid=0, via=NULL WHERE via='test'`); }
  }
  one(q, ...a) { return this.sql.exec(q, ...a).toArray()[0] || null; }

  // true while under the limit
  hit(k, max, ms) {
    const now = Date.now(), r = this.one('SELECT * FROM hits WHERE k=?', k);
    if (!r || r.until < now) { this.sql.exec('INSERT OR REPLACE INTO hits VALUES(?,1,?)', k, now + ms); if (Math.random() < .02) this.sql.exec('DELETE FROM hits WHERE until<?', now); return true; }
    if (r.n >= max) return false;
    this.sql.exec('UPDATE hits SET n=n+1 WHERE k=?', k); return true;
  }
  unhit(k) { this.sql.exec('DELETE FROM hits WHERE k=?', k); }

  drop(uid) { for (const t of ['sessions', 'devices', 'progress', 'idents']) this.sql.exec(`DELETE FROM ${t} WHERE uid=?`, uid); this.sql.exec('DELETE FROM users WHERE id=?', uid); }
  // accounts that never paid are removed after two days, unless a payment is being checked
  sweep() {
    const now = Date.now();
    for (const u of this.sql.exec(`SELECT id FROM users WHERE paid=0 AND via IS NULL AND created<? AND id NOT IN (SELECT uid FROM orders WHERE state='pending')`, now - 2 * DAY).toArray()) this.drop(u.id);
    this.sql.exec('DELETE FROM sessions WHERE created<?', now - SESSION);
  }
  accept(uid, version) { this.sql.exec('INSERT OR IGNORE INTO accepts VALUES(?,?,?)', uid, version, Date.now()); }
  message(m) { this.sql.exec('DELETE FROM msgs WHERE created<?', Date.now() - 730 * DAY); this.sql.exec('INSERT INTO msgs VALUES(?,?,?,?,?,?,?,?,NULL)', m.id, m.uid, m.kind, m.who, m.reply, m.ref, m.text, Date.now()); }
  deal(uid) { return this.one(`SELECT capture,price,cur,created FROM orders WHERE uid=? AND state='paid' ORDER BY created DESC LIMIT 1`, uid); }
  join({ id, name, salt, pass }) {
    this.sweep();
    if (this.one('SELECT id FROM users WHERE name=?', name)) return { error: 'taken' };
    this.sql.exec('INSERT INTO users(id,name,salt,pass,created) VALUES(?,?,?,?,?)', id, name, salt, pass, Date.now());
    return { ok: 1 };
  }
  byName(name) { return this.one('SELECT * FROM users WHERE name=?', name); }

  // One device at a time: signing in ends every other session. New devices are also counted over 30 days.
  open(uid, token, dev, max) {
    const u = this.one('SELECT * FROM users WHERE id=?', uid), now = Date.now();
    if (!u) return { error: 'none' };
    if (u.blocked) return { error: 'blocked' };
    if (u.paid && !this.seat(uid, dev, max)) return { error: 'devices' };
    this.sql.exec('DELETE FROM sessions WHERE uid=?', uid);
    this.sql.exec('INSERT INTO sessions VALUES(?,?,?)', token, uid, now);
    return { ok: 1, paid: u.paid };
  }
  seat(uid, dev, max) {
    const now = Date.now();
    this.sql.exec('DELETE FROM devices WHERE uid=? AND last<?', uid, now - 30 * DAY);
    if (!this.one('SELECT dev FROM devices WHERE uid=? AND dev=?', uid, dev) && this.one('SELECT COUNT(*) n FROM devices WHERE uid=?', uid).n >= max) return false;
    this.sql.exec('INSERT OR REPLACE INTO devices VALUES(?,?,?)', uid, dev, now); return true;
  }
  who(token) {
    const r = this.one(`SELECT u.id,u.name,u.paid,u.blocked,u.via,u.pass IS NOT NULL AS pw,u.rec IS NOT NULL AS rec FROM sessions s JOIN users u ON u.id=s.uid WHERE s.token=? AND s.created>?`, token, Date.now() - SESSION);
    return r && !r.blocked ? { ...r, idents: this.sql.exec('SELECT ident FROM idents WHERE uid=?', r.id).toArray().map(x => x.ident.split(':')[0]) } : null;
  }
  close(token) { this.sql.exec('DELETE FROM sessions WHERE token=?', token); }

  // Google / Microsoft: only an opaque number is kept
  ident(ident, uid) {
    const r = this.one('SELECT u.* FROM idents i JOIN users u ON u.id=i.uid WHERE ident=?', ident);
    if (r) return { uid: r.id, paid: r.paid };
    this.sweep();
    this.sql.exec('INSERT INTO users(id,created) VALUES(?,?)', uid, Date.now());
    this.sql.exec('INSERT INTO idents VALUES(?,?)', ident, uid);
    return { uid, paid: 0 };
  }
  link(ident, uid) {
    const r = this.one('SELECT u.id,u.paid FROM idents i JOIN users u ON u.id=i.uid WHERE ident=?', ident);
    if (r && r.id === uid) return { ok: 1 };
    if (r && (r.paid || this.one(`SELECT id FROM orders WHERE uid=? AND state='pending'`, r.id))) return { error: 'used' };
    if (r) this.drop(r.id);
    this.sql.exec('DELETE FROM idents WHERE uid=? AND ident LIKE ?', uid, ident.split(':')[0] + ':%');
    this.sql.exec('INSERT INTO idents VALUES(?,?)', ident, uid); return { ok: 1 };
  }

  order(id, uid, price, cur) { this.sql.exec(`INSERT INTO orders VALUES(?,?,?,?,NULL,'new',?)`, id, uid, price, cur, Date.now()); }
  getOrder(id) { return this.one('SELECT * FROM orders WHERE id=? OR capture=?', id, id); }
  openOrders(uid) { return this.sql.exec(`SELECT * FROM orders WHERE uid=? AND state IN ('new','pending') ORDER BY created DESC LIMIT 3`, uid).toArray(); }
  hasUser(uid) { return !!this.one('SELECT id FROM users WHERE id=? AND paid=0', uid); }
  settle(id, state, capture) {
    const o = this.one('SELECT * FROM orders WHERE id=?', id); if (!o) return;
    this.sql.exec('UPDATE orders SET state=?, capture=COALESCE(?,capture) WHERE id=?', state, capture || null, id);
    if (state === 'paid') this.sql.exec(`UPDATE users SET paid=1, via=? WHERE id=? AND blocked=0`, this.via, o.uid);
    // money went back: the account closes, unless another order still pays for it
    if (state === 'refunded' && !this.one(`SELECT id FROM orders WHERE uid=? AND state='paid'`, o.uid)) {
      this.sql.exec(`UPDATE users SET paid=0 WHERE id=? AND via IN ('paypal','test')`, o.uid); this.sql.exec('DELETE FROM sessions WHERE uid=?', o.uid);
    }
  }
  redeem(code, uid) {
    const g = this.one('SELECT * FROM gifts WHERE code=? AND uid IS NULL', code); if (!g || !this.hasUser(uid)) return false;
    this.sql.exec('UPDATE gifts SET uid=? WHERE code=?', uid, code); this.sql.exec(`UPDATE users SET paid=1, via='gift' WHERE id=?`, uid); return true;
  }

  setRec(uid, rsalt, rec) { const r = this.one('SELECT rec FROM users WHERE id=?', uid); if (!r || r.rec) return false; this.sql.exec('UPDATE users SET rsalt=?,rec=? WHERE id=?', rsalt, rec, uid); return true; }
  // a recovery code works once; every device is signed out
  reset(uid, oldRec, salt, pass) {
    if (!this.one('SELECT id FROM users WHERE id=? AND rec=?', uid, oldRec)) return false;
    this.sql.exec('UPDATE users SET salt=?,pass=?,rec=NULL,rsalt=NULL WHERE id=?', salt, pass, uid); this.sql.exec('DELETE FROM sessions WHERE uid=?', uid); return true;
  }

  load(uid) { return this.one('SELECT data FROM progress WHERE uid=?', uid)?.data || null; }
  keep(uid, data) { this.sql.exec('INSERT OR REPLACE INTO progress VALUES(?,?)', uid, data); }

  admin(act, arg) {
    const f = arg && this.one('SELECT * FROM users WHERE name=? OR id=?', arg, arg);
    if (act === 'list') return {
      paid: this.one(`SELECT COUNT(*) n FROM users WHERE paid=1 AND via IN ('paypal','test')`).n, gift: this.one(`SELECT COUNT(*) n FROM users WHERE paid=1 AND via='gift'`).n, waiting: this.one('SELECT COUNT(*) n FROM users WHERE paid=0').n,
      gifts: this.sql.exec('SELECT code FROM gifts WHERE uid IS NULL ORDER BY created DESC LIMIT 50').toArray().map(x => x.code),
      msgs: this.sql.exec('SELECT * FROM msgs WHERE done IS NULL ORDER BY created LIMIT 100').toArray(),
      users: this.sql.exec(`SELECT id,name,paid,blocked,via,created,(SELECT COUNT(*) FROM devices d WHERE d.uid=users.id) devices,(SELECT capture FROM orders o WHERE o.uid=users.id AND capture IS NOT NULL LIMIT 1) payment FROM users ORDER BY created DESC LIMIT 200`).toArray() };
    if (act === 'gift') { this.sql.exec('INSERT INTO gifts VALUES(?,NULL,?)', arg, Date.now()); return { ok: 1 }; }
    if (act === 'done') { this.sql.exec('UPDATE msgs SET done=? WHERE id=?', Date.now(), arg); return { ok: 1 }; }
    if (!f) return { error: 'none' };
    if (act === 'erase') { this.drop(f.id); return { ok: 1 }; }
    if (act === 'devices') this.sql.exec('DELETE FROM devices WHERE uid=?', f.id);
    if (act === 'block') { this.sql.exec('UPDATE users SET blocked=1 WHERE id=?', f.id); this.sql.exec('DELETE FROM sessions WHERE uid=?', f.id); }
    if (act === 'unblock') this.sql.exec('UPDATE users SET blocked=0 WHERE id=?', f.id);
    return { ok: 1 };
  }
  setRecAdmin(uid, rsalt, rec) { const f = this.one('SELECT id FROM users WHERE (id=? OR name=?) AND pass IS NOT NULL', uid, uid); if (!f) return false; this.sql.exec('UPDATE users SET rsalt=?,rec=? WHERE id=?', rsalt, rec, f.id); return true; }
}
