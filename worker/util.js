export const b64u = { enc: b => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''), dec: s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0)) };
export const rand = n => b64u.enc(crypto.getRandomValues(new Uint8Array(n)));
export const sha = async s => b64u.enc(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
export const same = async (a, b) => await sha(a) === await sha(b);
const AZ = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; // 32 signs, without 0 O 1 I
export const code = n => Array.from(crypto.getRandomValues(new Uint8Array(n)), x => AZ[x & 31]).join('').replace(/(.{4})(?=.)/g, '$1-');
export const cleanCode = s => String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 32).replace(/(.{4})(?=.)/g, '$1-');
