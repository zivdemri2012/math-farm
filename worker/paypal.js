// PayPal Orders v2. The buyer pays on PayPal's own page; no card details ever reach this site.
const base = env => env.PAYPAL_BASE || (env.PAYPAL_ENV === 'live' ? 'https://api-m.paypal.com' : 'https://api-m.sandbox.paypal.com');
export const ready = env => !!(env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET) && (env.PAYPAL_ENV !== 'live' || !!(env.OWNER_NAME && env.OWNER_ID && env.OWNER_ADDRESS && env.OWNER_CONTACT));

let tok = null;
async function token(env) {
  if (tok && tok.until > Date.now()) return tok.v;
  const r = await fetch(base(env) + '/v1/oauth2/token', { method: 'POST', headers: { authorization: 'Basic ' + btoa(env.PAYPAL_CLIENT_ID + ':' + env.PAYPAL_SECRET), 'content-type': 'application/x-www-form-urlencoded' }, body: 'grant_type=client_credentials' });
  if (!r.ok) throw new Error('paypal token ' + r.status);
  const d = await r.json(); tok = { v: d.access_token, until: Date.now() + (d.expires_in - 120) * 1000 }; return tok.v;
}
async function call(env, method, path, body, id) {
  const r = await fetch(base(env) + path, { method, headers: { authorization: 'Bearer ' + await token(env), 'content-type': 'application/json', prefer: 'return=representation', ...(id ? { 'paypal-request-id': id } : {}) }, body: body ? JSON.stringify(body) : undefined });
  if (r.status >= 500 || r.status === 401 || r.status === 429) { if (r.status === 401) tok = null; throw new Error('paypal ' + r.status); }
  return { ok: r.ok, status: r.status, d: await r.json().catch(() => ({})) };
}

export async function startOrder(env, origin) {
  const { ok, status, d } = await call(env, 'POST', '/v2/checkout/orders', {
    intent: 'CAPTURE',
    purchase_units: [{ description: 'חוות המתמטיקה: גישה אישית', amount: { currency_code: env.CURRENCY, value: env.PRICE } }],
    payment_source: { paypal: { experience_context: { brand_name: 'חוות המתמטיקה', locale: 'he-IL', shipping_preference: 'NO_SHIPPING', user_action: 'PAY_NOW', return_url: origin + '/api/paid', cancel_url: origin + '/pay?e=cancel' } } },
  }, crypto.randomUUID());
  const go = d.links?.find(l => l.rel === 'payer-action' || l.rel === 'approve')?.href;
  if (!ok || !go) throw new Error('paypal order ' + status);
  return { id: d.id, go };
}

// Collects the money of an approved order and opens the account. Safe to repeat.
export async function finish(env, store, o) {
  if (o.state === 'paid') return 'paid';
  if (!await store.hasUser(o.uid)) return 'gone'; // no such account, or already paid: nothing is charged
  await store.settle(o.id, 'pending');
  const path = '/v2/checkout/orders/' + encodeURIComponent(o.id);
  let r = await call(env, 'GET', path);
  if (r.ok && r.d.status === 'APPROVED') { r = await call(env, 'POST', path + '/capture', {}, o.id); if (!r.ok) r = await call(env, 'GET', path); }
  const u = r.d.purchase_units?.[0], c = u?.payments?.captures?.[0];
  if (!r.ok || r.d.status !== 'COMPLETED' || !c) { await store.settle(o.id, r.ok ? 'new' : 'failed'); return 'unpaid'; }
  if (c.status === 'COMPLETED' && c.amount?.currency_code === o.cur && Number(c.amount.value) === Number(o.price)) { await store.settle(o.id, 'paid', c.id); return 'paid'; }
  if (c.status === 'PENDING') { await store.settle(o.id, 'pending', c.id); return 'pending'; }
  await store.settle(o.id, 'failed', c.id); return 'unpaid';
}

// A notice from PayPal is only a hint to look: the truth is always asked from PayPal itself.
export async function notice(env, store, ev) {
  const s = ev?.resource || {}, ids = new Set([s.id, s.supplementary_data?.related_ids?.order_id, s.supplementary_data?.related_ids?.capture_id, ...(s.links || []).map(l => /\/(?:captures|orders)\/([A-Z0-9]+)/.exec(l?.href || '')?.[1])].filter(x => typeof x === 'string' && x.length < 64));
  for (const id of [...ids].slice(0, 8)) {
    const o = await store.getOrder(id); if (!o) continue;
    if (o.state === 'paid' && o.capture) {
      const { ok, d } = await call(env, 'GET', '/v2/payments/captures/' + encodeURIComponent(o.capture));
      if (ok && ['REFUNDED', 'REVERSED'].includes(d.status)) await store.settle(o.id, 'refunded');
    } else if (o.state === 'new' || o.state === 'pending') await finish(env, store, o);
    return;
  }
}
