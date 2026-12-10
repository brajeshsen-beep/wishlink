// Password gate for the whole site (Cloudflare Pages Functions).
// Every request passes through here. Without a valid sign-in cookie,
// pages get the sign-in screen and everything else gets a 401.
// The password lives in the Pages project as the secret SITE_PASSWORD;
// changing it signs every device out.

const COOKIE = 'wl_auth';
const MAX_AGE = 60 * 60 * 24 * 180; // stay signed in for 180 days
const OPEN = [/^\/fonts\//, /^\/apple-touch-icon\.png$/, /^\/icon-192\.png$/, /^\/favicon\.ico$/];

const enc = new TextEncoder();
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');

async function token(secret) {
  const key = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, enc.encode('wishlink-signed-in-v1')));
}
async function sameText(a, b) {
  // compare hashes so the time taken does not depend on where the strings differ
  const [x, y] = await Promise.all([a, b].map(s => crypto.subtle.digest('SHA-256', enc.encode(String(s)))));
  const u = new Uint8Array(x), v = new Uint8Array(y);
  let d = 0; for (let i = 0; i < u.length; i++) d |= u[i] ^ v[i];
  return d === 0;
}
function cookie(request, name) {
  const h = request.headers.get('Cookie') || '';
  for (const part of h.split(';')) {
    const [k, ...v] = part.trim().split('=');
    if (k === name) return v.join('=');
  }
  return null;
}
const safeNext = n => (typeof n === 'string' && n.startsWith('/') && !n.startsWith('//') && !n.startsWith('/\\')) ? n : '/';
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function page(next, wrong) {
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#F1EFEA">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="wishlink"><title>wishlink</title>
<style>
@font-face{font-family:"Inter Tight";src:url(/fonts/inter-tight-latin-wght-normal.woff2) format("woff2");font-weight:100 900;font-display:swap}
*{box-sizing:border-box;margin:0;padding:0}
body{min-height:100svh;display:flex;flex-direction:column;justify-content:center;padding:32px clamp(22px,6vw,64px) calc(40px + env(safe-area-inset-bottom));background:#F1EFEA;color:#111110;font-family:"Inter Tight",system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}
.wm{font-weight:820;font-size:clamp(64px,19vw,200px);letter-spacing:-.075em;line-height:.85;color:#E5481E;margin-left:-.04em}
.sub{margin:18px 0 34px;font-size:17px;color:#5d5a55;max-width:30ch}
form{display:flex;gap:10px;max-width:440px}
input{flex:1;min-width:0;height:52px;border-radius:99px;border:1px solid rgba(17,17,16,.14);background:#FBFAF7;padding:0 20px;font:inherit;font-size:17px;outline:none}
input:focus{border-color:#111110}
button{height:52px;width:52px;flex:none;border-radius:50%;border:0;background:#111110;color:#fff;cursor:pointer;display:grid;place-items:center}
button svg{width:20px;height:20px;stroke:currentColor;stroke-width:1.8;fill:none;stroke-linecap:round;stroke-linejoin:round}
.err{margin-top:14px;font-size:14px;color:#C2381A;min-height:20px}
</style></head><body>
<div class="wm">wishlink.</div>
<p class="sub">This space is private. Enter your password to come in.</p>
<form method="post" action="/__login">
  <input type="hidden" name="next" value="${esc(next)}">
  <input type="password" name="password" placeholder="Password" autocomplete="current-password" autofocus required aria-label="Password">
  <button type="submit" aria-label="Sign in"><svg viewBox="0 0 16 16"><path d="M2 8h12M9.5 3.5 14 8l-4.5 4.5"/></svg></button>
</form>
<p class="err">${wrong ? 'That password didn’t work. Try again.' : ''}</p>
</body></html>`;
}
const html = (body, status) => new Response(body, {
  status, headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' },
});

export async function onRequest(context) {
  const { request, env, next } = context;
  const url = new URL(request.url);
  const secret = env.SITE_PASSWORD;

  // No password set yet: stay locked rather than open.
  if (!secret) return html('<h1 style="font-family:system-ui;padding:40px">Locked: no SITE_PASSWORD is set for this site yet.</h1>', 503);

  const good = await token(secret);

  if (url.pathname === '/__login' && request.method === 'POST') {
    const form = await request.formData();
    const to = safeNext(form.get('next'));
    if (await sameText(form.get('password') || '', secret)) {
      return new Response(null, { status: 303, headers: {
        Location: to,
        'Set-Cookie': `${COOKIE}=${good}; Path=/; Max-Age=${MAX_AGE}; HttpOnly; Secure; SameSite=Lax`,
        'Cache-Control': 'no-store',
      } });
    }
    await new Promise(r => setTimeout(r, 900)); // slow down guessing
    return html(page(to, true), 401);
  }
  if (url.pathname === '/__logout') {
    return new Response(null, { status: 303, headers: {
      Location: '/', 'Set-Cookie': `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax`, 'Cache-Control': 'no-store',
    } });
  }

  const have = cookie(request, COOKIE);
  if (have && await sameText(have, good)) {
    const res = await next();
    const out = new Response(res.body, res);
    out.headers.set('Cache-Control', 'private, no-cache'); // never keep a copy in shared caches
    out.headers.set('X-Robots-Tag', 'noindex');
    return out;
  }

  if (OPEN.some(r => r.test(url.pathname))) return next();

  const wantsPage = request.method === 'GET' && (request.headers.get('Accept') || '').includes('text/html');
  if (wantsPage) return html(page(url.pathname + url.search, false), 401);
  return new Response('Sign in required', { status: 401, headers: { 'Cache-Control': 'no-store' } });
}
