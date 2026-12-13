# SE 501 · Voice, face recognition and guest identity

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

[![Guest access and confirmation diagram](guest-access.svg)](guest-access.svg)

**Test first.** Use a synthetic session called Resident A, a TV replay and an unfamiliar visitor. Withhold camera consent in the second trial. The application must run without a template. A positive face and voice match together still cannot approve the door. [WebAuthn reference](https://www.w3.org/TR/webauthn-3/).

## Recognize a speaker without giving them a key

Proposed voice path   /   Local audio for residents. A push-to-talk client for visitors. No passive guest biometrics.

**Microphone** → **Audio front end** → **Speech** → **Context** → **Response**

### Room endpoint

Prototype a USB microphone first. A reSpeaker Lite satellite can stream short utterances after activation. Require visible capture, hardware mute and a short RAM-only pre-roll. Test echo cancellation with the actual speaker. Barge-in stops playback and cancels proposals still awaiting dispatch.

### Speaker identification   /   experiment

Enroll consenting adults across multiple sessions. Compare SpeechBrain ECAPA embeddings against encrypted per-person templates. Calibrate unknown rejection on held-out impostors. Diarization separates turns. Overlap, replay, noise or a small score margin resets personalization to guest.

### Face recognition   /   experiment

Only in an owner-started session with a consenting subject. Detect and align with YuNet, compare SFace embeddings locally, discard frames and support template deletion. Test photographs, screens, lookalikes and poor light. A match may suggest a profile. Never identify passersby or initiate access.

### Context and private output

Combine room ID, device session, explicit speaker choice, ambient occupancy and current task with short expirations. If sensors disagree or visitors appear, say only that a private update is available. Do not announce travel, balances, medical history or occupancy. Accessible captions mirror the same policy.

### Phone, car and remote use

Use Flutter push-to-talk or an authenticated WebRTC session with short-lived signaling credentials and a TURN relay when needed. Use ordinary Bluetooth hands-free audio while driving. Defer screen prompts and sensitive decisions until parked. PSTN uses separate low-bandwidth tests.

### Evaluation set

Record consented trials across rooms, HVAC, music, multiple languages, unknown voices, overlap and 8 kHz audio. Report false accepts and rejects by condition, word error rate and missed interruptions. Require zero private disclosures in replay trials. Delete test clips after review. Keep a mute and text fallback.

**Primary references** · [whisper.cpp](https://github.com/ggml-org/whisper.cpp) · [ECAPA](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) · [OpenCV](https://github.com/opencv/opencv_zoo) · [Piper](https://github.com/OHF-Voice/piper1-gpl) · [WebRTC](https://webrtc.org/) · [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html)

## A guest gets one bounded capability

Example   /   A visitor can use the gym lights for a weekend. Entry requires a separate, explicit grant and a fresh device confirmation.

**Invitation** → **Google OIDC** → **Passkey** → **Policy engine** → **Local edge**

### Enrollment

Invite the intended personal Gmail address with a one-use token. Use authorization code with PKCE, state and nonce. Check signature, issuer, audience, expiry, nonce and verified address. Bind issuer plus sub after acceptance. Store no Gmail read scope for sign-in. Require owner review for account changes.

### Private application

Give Flutter a registered HTTPS callback or native client flow. Use a domain you control with a valid certificate and split DNS for passkeys. Keep home.arpa for internal services. Offer a browser guest page with no home LAN access. Protect tokens with iOS Keychain or Android Keystore-backed storage.

### Grant example

Subject G, site A, devices gym.lights only, actions read and set, Friday 16:00 to Sunday 11:00 in site time. Deny cameras, other addresses, invitations and financial data. Auto-expire, show access history and support immediate revocation. A vendor gets a separate ticket-bound window.

### Sensitive confirmation

Display property, exact device, action, recipient, expiry and evidence. Bind the server challenge to that canonical request and one nonce. Verify a user-verified passkey assertion, origin and RP ID. Issue a single-use signed capability lasting 30 seconds. Deny if clock or revocation state is stale.

### Entry and vehicles

Keep keyed access and local egress. Use the lock vendor's supported time-limited codes only after offline expiry tests. Block remote garage motion in the pilot. Tesla driver sharing is independent, with broader privileges. Never map a house invite to driver access. Use a separate owner-managed process.

### Recovery exercise

Revoke a grant while a command is queued. Then replay the assertion, change the target, disconnect the edge and present an old session. All must fail. An existing local low-risk scene can continue during Google downtime. No new enrollment or elevated remote action until trust is restored.

**Primary references** · [Google OIDC](https://developers.google.com/identity/openid-connect/reference) · [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) · [Tesla drivers](https://www.tesla.com/support/how-add-or-remove-drivers) · [Virtual keys](https://developer.tesla.com/docs/fleet-api/virtual-keys/overview)

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)
