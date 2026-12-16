// Shared helpers for Cloudflare Pages Functions (BUILD_BRIEF.md §9–10)

export interface Env {
  BEEHIIV_API_KEY?: string;
  BEEHIIV_PUBLICATION_ID?: string;
  GOOGLE_PLACES_API_KEY?: string;
  PAGESPEED_API_KEY?: string;
  TURNSTILE_SECRET_KEY?: string;
  RESEND_API_KEY?: string;
  APPS_SCRIPT_URL?: string;
  CACHE?: KVNamespace; // optional KV binding for caching and rate limits
}

export const json = (data: unknown, status = 200, headers: Record<string, string> = {}) =>
  new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json; charset=utf-8', ...headers } });

/** Verify a Cloudflare Turnstile token. Skipped (allowed) when no secret is configured. */
export async function verifyTurnstile(env: Env, token: string | null, ip: string | null): Promise<boolean> {
  if (!env.TURNSTILE_SECRET_KEY) return true;
  if (!token) return false;
  const body = new FormData();
  body.append('secret', env.TURNSTILE_SECRET_KEY);
  body.append('response', token);
  if (ip) body.append('remoteip', ip);
  const r = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body });
  const d = (await r.json()) as { success?: boolean };
  return Boolean(d.success);
}

/** Simple fixed-window rate limit per IP using KV. Allows everything when KV isn't bound. */
export async function rateLimit(env: Env, key: string, limit: number, windowSec: number): Promise<boolean> {
  if (!env.CACHE) return true;
  const bucket = `rl:${key}:${Math.floor(Date.now() / 1000 / windowSec)}`;
  const n = Number((await env.CACHE.get(bucket)) ?? 0);
  if (n >= limit) return false;
  await env.CACHE.put(bucket, String(n + 1), { expirationTtl: windowSec + 60 });
  return true;
}

export const clientIp = (req: Request) => req.headers.get('cf-connecting-ip');
