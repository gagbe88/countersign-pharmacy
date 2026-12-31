// CounterSign Pharmacy — server-only IRIS 5 session minter.
// The Sign-Speak API key lives ONLY in the Vercel env var SIGN_SPEAK_API_KEY.
// The browser receives a short-lived client_secret, never the API key.
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  const key = process.env.SIGN_SPEAK_API_KEY;
  if (!key) return res.status(500).json({ error: 'SIGN_SPEAK_API_KEY is not set on the server' });
  try {
    const r = await fetch('https://client.sign-speak.com/api/realtime/client_secrets', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json' },
      body: JSON.stringify({ modalities: ['slr', 'asr', 'slg'], expires_after: { anchor: 'created_at', seconds: 600 } })
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) return res.status(r.status).json({ error: 'IRIS 5 session failed: ' + (data.error?.message || data.message || r.status) });
    return res.status(200).json({ client_secret: data.client_secret, ws_url: data.ws_url, expires_at: data.expires_at });
  } catch (e) {
    return res.status(502).json({ error: 'Could not reach Sign-Speak: ' + e.message });
  }
}
