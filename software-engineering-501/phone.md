# SE 501 · From Bland to a Twilio test line

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

[![Room and phone voice diagram](voice-path.svg)](voice-path.svg)

A caller asks to reschedule a repair. The old service still answers. In the simulator the proposed replacement must turn that same request into one private callback draft without opening a door or sending a message.

**Illustrative TwiML response for a simulator.** The reserved domain cannot serve a real stream. Generate the opaque reference for each call. A separate fallback handler covers an unreachable initial webhook.

    <Response>
      <Connect>
        <Stream url="wss://relay.example.invalid/media">
          <Parameter name="session" value="synthetic-once"/>
        </Stream>
      </Connect>
      <Say>The assistant is unavailable. Please try again later.</Say>
    </Response>

## Keep calls working while the replacement earns trust

Migration pattern   /   Preserve the incumbent. Simulate the full loop. Use a separate authorized test number before any live transfer.

**Carrier** → **Boundary** → **Fast path** → **Local workflow** → **Reconciliation**

### Establish control first

A number on a Twilio-backed Bland plan does not establish control in your Twilio account. Verify administrator, portability, emergency calling arrangements, line inventory, billing, recording settings, short-code behavior and export permissions. Keep a separate direct mobile fallback.

### Incumbent adapter

Obtain actual event samples and signature documentation before implementing. If authenticity cannot be established, ingest via authenticated read-only polling. Do not apply Twilio signature rules to another vendor. Map provider line ID to a tenant before parsing content. Keep the old writer authoritative.

### Fast path outside AI

Filter verification traffic in an isolated deterministic boundary. Do not place codes in conversations, traces, prompts, embeddings or durable logs. Prefer native direct delivery. Route urgent flight changes to a private notification lane. Unknown formats get a generic private review request.

### Shadow reconciliation

Correlate by provider, line and event ID. Where native and fallback sources use different IDs, quarantine uncertain matches. Reconcile twice daily using overlapping UTC windows, provider cursors and receipt counts. Acknowledge only committed writes. Backfill missed records without re-sending notifications.

### Outgoing decisions

A callback draft records the public line, destination, purpose and expiry. Require a new authenticated confirmation for any edit. Never expose a private mobile number to the caller. Reject arbitrary transfer destinations. Check opt-out, consent, applicable disclosure and messaging registration before sending.

### Exit gate

Use synthetic non-secret messages, repeated callbacks, voicemail, busy line, simultaneous calls, provider outages, loss of power and late delivery receipts. Require no missing urgent events or extra sends. Preserve fallback routing. Porting can take time to reverse. A route rollback is not a port reversal.

**Primary references** · [Bland](https://www.bland.ai/ai-phone-number/phone-number-api-for-ai-agents) · [Twilio streams](https://www.twilio.com/docs/voice/media-streams) · [A2P](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc/quickstart) · [Validation](https://www.twilio.com/docs/usage/webhooks/webhooks-security)

## Trace a conversation from TwiML to a verified task

Design only   /   Public relay terminates provider traffic. The Studio opens an outbound authenticated tunnel. No public model endpoint.

**POST /voice** → **TwiML** → **WSS /media** → **Studio** → **Response**

### 1   Start the call

Validate X-Twilio-Signature with the official SDK, original public URL and correct parameters behind a trusted proxy. Accept expected AccountSid and line only. Return TwiML promptly. Use a fixed WSS URL and short-lived opaque custom parameter bound to the call. No secrets in query strings.

### 2   Pump audio

Validate the WebSocket upgrade separately. Associate start with the expected call and stream, check sequence numbers and cap buffers. Bidirectional streams receive the inbound track. Decode base64 mono mu-law at 8 kHz, resample to 16 kHz for ASR. Never log frames.

### 3   Speak and interrupt

Convert synthesized audio to raw mu-law 8 kHz, no file header. Send media and a mark per utterance. On barge-in cancel generation, clear buffered audio and discard stale chunks. Track cleared marks separately from heard responses. On stop erase session audio and finalize a minimal disposition.

### 4   Degrade gracefully

Connect/Stream blocks later TwiML until disconnect. Close the socket on watchdog timeout. Provide a fixed message path after disconnect and a provider fallback for initial webhook failure. Test both. Enforce a call cap and per-line spend cap. Never turn a caller's request into a physical command.

### 5   Handle messages independently

POST /sms verifies signature, screens before storage and records a unique MessageSid. Return an empty Response when sending no reply. Fetch no untrusted media automatically. POST /status records signed transitions idempotently. Late sent cannot overwrite delivered. Unknown status triggers reconciliation.

### 6   Simulated acceptance

Replay a technician asking for Thursday. Match a fictional ticket, ask which Thursday, check availability and draft a callback. Reject an added request for entry. Duplicate inbound events yield one draft. A changed recipient voids approval. Disconnect during TTS and demonstrate fallback with zero outgoing calls.

**Primary references** · [TwiML](https://www.twilio.com/docs/voice/twiml/stream) · [Media events](https://www.twilio.com/docs/voice/media-streams/websocket-messages) · [Signatures](https://www.twilio.com/docs/usage/webhooks/webhooks-security) · [SMS](https://www.twilio.com/docs/messaging/twiml) · [Status callbacks](https://www.twilio.com/docs/messaging/guides/track-outbound-message-status)

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

## Lab evidence to hand in

Use a local fixture runner, a fake clock and stub transports. No carrier credentials belong in the course project.

| Input | Expected record | Fail the lab if |
| --- | --- | --- |
| Valid simulated incoming call and matching start event | One temporary call tied to a stream | Another session accepts the same reference |
| Invalid request signature | Rejection before parsing the caller's words | A task or transcript exists |
| Duplicate synthetic SMS and late status | One inbox event, one terminal delivery state | Two notifications appear or delivery goes backwards |
| Caller interrupts during a reply | Cleared audio and canceled generation | A canceled sentence resumes |
| Lost relay during a repair call | Fixed fallback, pending ticket, no entry capability | The caller hears private data or a successful dispatch claim |
| Changed recipient after owner approval | Expired decision and a fresh review | Anything is sent |

**Cost exercise.** Compare the incumbent invoice against a separate quote for number rental, inbound and outbound minutes, both transfer legs, streaming minutes, message segments, carrier surcharges, registration, relay and tax. Use [voice pricing](https://www.twilio.com/en-us/voice/pricing/us) and [messaging pricing](https://www.twilio.com/en-us/sms/pricing/us). A local model removes only the hosted inference line.
