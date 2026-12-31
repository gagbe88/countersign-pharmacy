# CounterSign Pharmacy

**Problem:** At a pharmacy counter, a deaf customer picking up a prescription has no safe, private way to confirm they are receiving the right medicine at the right dose. Handwritten notes are slow, error-prone and expose health details to the queue.

**Prototype (new, built for the IRIS 5 hackathon):** The customer signs their name, medicine and dose to the camera. IRIS 5 sign recognition (SLR) transcribes it; CounterSign checks name + item + dose + negation and **blocks release** on any mismatch, on negation ("not / no / wrong"), or on confidence below 0.70. Staff replies are captioned (ASR) and signed back by the IRIS 5 avatar (SLG). A privacy wipe stops all tracks, closes WebRTC and clears every field — nothing is stored, no database, no recording.

## Run it
Deploy to Vercel (static `index.html` + serverless `api/session.js`). Set one environment variable:

```
SIGN_SPEAK_API_KEY=your-sign-speak-api-key
```

The key is used only server-side in `api/session.js` to mint a 10-minute IRIS 5 realtime `client_secret` (modalities `slr`, `asr`, `slg`) via `POST https://client.sign-speak.com/api/realtime/client_secrets`. The browser then opens WebRTC directly to IRIS 5 with that short-lived secret; the API key never reaches the client.

## Safety logic
- Token match for customer name, item and dose against the prescription on the counter.
- Negation detection overrides everything — release is blocked.
- Low-confidence segments (< 0.70) block release and ask staff to re-check.
- Privacy wipe ends the session and clears all personal data from the page.

Built solo by Goodluck Agbe for the Sign-Speak IRIS 5 Hackathon.
