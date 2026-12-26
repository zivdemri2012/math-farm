// Google and Microsoft sign-in. Only "openid" is asked for: no email, no name, no picture.
import { b64u, rand, sha } from './util.js';
const P = {
  google: e => ({ id: e.GOOGLE_CLIENT_ID, secret: e.GOOGLE_SECRET, auth: 'https://accounts.google.com/o/oauth2/v2/auth', token: e.GOOGLE_TOKEN_URL || 'https://oauth2.googleapis.com/token', iss: i => i === 'https://accounts.google.com' || i === 'accounts.google.com' }),
  microsoft: e => ({ id: e.MICROSOFT_CLIENT_ID, secret: e.MICROSOFT_SECRET, auth: 'https://login.microsoftonline.com/common/oauth2/v2.0/authorize', token: e.MICROSOFT_TOKEN_URL || 'https://login.microsoftonline.com/common/oauth2/v2.0/token', iss: (i, c) => i === `https://login.microsoftonline.com/${c.tid}/v2.0` }),
};
export const has = (env, p) => { const c = Object.hasOwn(P, p) && P[p](env); return !!(c && c.id && c.secret); };

export async function start(env, p, origin, mode) {
  const c = P[p](env), state = rand(24), nonce = rand(24), ver = rand(32);
  const q = new URLSearchParams({ client_id: c.id, redirect_uri: `${origin}/api/oauth/${p}/back`, response_type: 'code', scope: 'openid', state, nonce, code_challenge: await sha(ver), code_challenge_method: 'S256', prompt: 'select_account' });
  return { go: c.auth + '?' + q, cookie: [p, state, nonce, ver, mode].join('.') };
}
// returns "google:<number>" or null
export async function back(env, p, origin, q, cookie) {
  const c = P[p](env), [cp, state, nonce, ver, mode] = (cookie || '').split('.');
  if (cp !== p || !state || q.get('state') !== state || !q.get('code')) return null;
  const r = await fetch(c.token, { method: 'POST', headers: { 'content-type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams({ client_id: c.id, client_secret: c.secret, code: q.get('code'), code_verifier: ver, grant_type: 'authorization_code', redirect_uri: `${origin}/api/oauth/${p}/back` }) });
  if (!r.ok) return null;
  // the token comes straight from the provider over TLS, so its claims are checked and not its signature
  const t = (await r.json()).id_token?.split('.')[1]; if (!t) return null;
  const k = JSON.parse(new TextDecoder().decode(b64u.dec(t)));
  if (k.aud !== c.id || k.nonce !== nonce || !(k.exp * 1000 > Date.now()) || !c.iss(k.iss, k) || typeof k.sub !== 'string') return null;
  return { ident: `${p}:${k.sub}`, mode };
}
