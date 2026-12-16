// POST /api/subscribe — newsletter signup via a provider adapter (Beehiiv by default; Kit-ready).
import { json, verifyTurnstile, rateLimit, clientIp, type Env } from '../_lib';

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

async function beehiiv(env: Env, email: string, source: string) {
  const r = await fetch(`https://api.beehiiv.com/v2/publications/${env.BEEHIIV_PUBLICATION_ID}/subscriptions`, {
    method: 'POST',
    headers: { authorization: `Bearer ${env.BEEHIIV_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ email, reactivate_existing: false, send_welcome_email: true, utm_source: 'rankindle', utm_medium: 'website', utm_campaign: source, referring_site: 'https://rankindle.com' }),
  });
  return r.ok;
}

export const onRequestPost: PagesFunction<Env> = async ({ request, env, waitUntil }) => {
  const wantsJson = (request.headers.get('accept') || '').includes('application/json');
  const done = (ok: boolean, message: string, status = ok ? 200 : 400) =>
    wantsJson ? json({ ok, message }, status) : Response.redirect(new URL(`/newsletter/?${ok ? 'subscribed=1' : 'error=1'}`, request.url).href, 303);

  const form = await request.formData();
  if (String(form.get('company') || '')) return done(true, 'Thanks!'); // honeypot: pretend success
  const email = String(form.get('email') || '').trim().toLowerCase();
  const source = String(form.get('source') || 'site').slice(0, 60);
  if (!EMAIL.test(email)) return done(false, 'Please enter a valid email address.');

  const ip = clientIp(request);
  if (!(await rateLimit(env, `sub:${ip}`, 5, 3600))) return done(false, 'Too many attempts. Please try again later.', 429);
  if (!(await verifyTurnstile(env, String(form.get('cf-turnstile-response') || '') || null, ip))) return done(false, 'Please complete the security check.');

  if (!env.BEEHIIV_API_KEY || !env.BEEHIIV_PUBLICATION_ID) return done(false, 'The newsletter isn’t connected yet. Please try again soon.', 503);
  const ok = await beehiiv(env, email, source);
  if (ok) {
    // Mirror into "Website Lead Intelligence" sheet (Rankindle tab) and
    // notify the mailboxes. Fire-and-forget: never fail a signup.
    if (env.APPS_SCRIPT_URL) {
      waitUntil(fetch(env.APPS_SCRIPT_URL, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({
          submitted_at: new Date().toISOString(), name: '', email,
          phone: '', url: '', business: 'Newsletter signup', managed: '',
          services: 'newsletter', page: request.headers.get('referer') || '',
          source: 'rankindle-newsletter-' + source, website_tab: 'Rankindle',
        }),
      }).catch(() => {}));
    }
    if (env.RESEND_API_KEY) {
      waitUntil(fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
        body: JSON.stringify({
          from: 'Rankindle Website <enquiries@rankindle.com>',
          to: ['hello@rankindle.com', 'anjamjaved1@yahoo.com'],
          reply_to: email,
          subject: 'New newsletter signup — Rankindle',
          text: `New newsletter signup on rankindle.com\n\nEmail: ${email}\nSource: ${source}\nSubmitted at: ${new Date().toISOString()}`,
        }),
      }).catch(() => {}));
    }
  }
  return ok ? done(true, 'You’re in. Check your inbox to confirm.') : done(false, 'Something went wrong. Please try again.', 502);
};
