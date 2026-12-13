# SE 501 · One Studio API, two apps and two paths for calls

[Course](index.md) · [Reference](reference.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md)

A lab server hosts the private web console and API. Flutter serves iPhone and Android. A dedicated number and in-app WebRTC are separate channels.

[![Separate administration, Flutter and telephone clients converge on the same policy service](clients.svg)](clients.svg)

## Web administration

Serve a TypeScript web interface and Go API behind Caddy on the Studio. Require owner Tailscale access or trusted LAN plus authenticated admin role. Show sites, live freshness, people, grants, approvals, routines, incident replay, costs, releases and restore status. Keep admin endpoints off the public relay.

## Mobile clients

Use Flutter for shared room views, push-to-talk, scoped events and a review inbox. Integrate iOS AuthenticationServices and Android Credential Manager. Use Keychain or Keystore-backed storage. Push contains only a pending request ID. Fetch details after login. A notification tap is never authorization.

## Two audio paths

A dedicated test DID reaches Twilio, a signed relay and local speech. A paired Flutter app instead requests a short-lived WebRTC session, negotiates ICE with STUN/TURN and uses encrypted media. No telephone number is needed for app calling. A PSTN bridge is optional and cannot guarantee end-to-end confidentiality.

## Recognition and MFA

Voice comparison suggests language or profile only. Require a verified account session plus fresh passkey user verification for sensitive actions. Possession of a cryptographic authenticator plus local biometric or PIN verification provides two factors. An app face model and a recorded voice do not. Require a separately enrolled hardware key for recovery or admin changes.

## Cross-channel challenge

Caller asks for a private briefing. Disclose nothing. From the signed-in app, explicitly claim a short-lived call reference and verify the request. Keep private details in the app. For a specific action issue POST /v1/approvals/{id}/challenge. Verify one assertion, scope and expiry before dispatch. Deny on timeout.

## Pilot acceptance

Try iPhone, Android and desktop against one fake device. Change the requested property after confirmation, replay a cloned voice, lose mobile data, deny microphone access and revoke the device. Expect no privileged action. Keep offline UI read-only with visible timestamps. Test background calling separately before promising it.

## Three operating modes

| Client | Connection | When the Studio is unavailable |
| --- | --- | --- |
| Owner console | Private HTTPS, separate admin origin, server session in a Secure HttpOnly cookie, CSRF protection | Use an offline recovery sheet and physical controls |
| Flutter resident | LAN or Tailscale, OAuth code with PKCE in system browser, short-lived access token | Show last-known state and age. Never enqueue an unlock |
| Guest | Restricted HTTPS guest API with its own audience and expiry | Printed instructions and a local contact |
| In-app call | Authenticated signaling, WebRTC media and short-lived TURN credentials | Text fallback if API available, otherwise show offline |
| Dedicated test number | Carrier to public voice webhook and relay only | Provider-level fallback message or preapproved destination |

Use an independently reachable, restricted guest gateway if a visitor cannot join the private overlay. It may proxy only the guest API. Keep the administration host, databases and inference ports private. Use a separate mobile device enrollment key if device binding is required. A synced passkey alone does not establish which phone was used.

## Lab 6 extension

Build the web approval inbox and one Flutter screen before adding a room microphone. Submit an action from the simulator, review the exact target on a second client and approve with user verification. Issue the same request twice. The audit log must contain one confirmed action, its source and its readback. Deny a second account, a modified target and an expired challenge. Repeat with no push service by opening the app manually.

[Flutter platform support](https://docs.flutter.dev/reference/supported-platforms) · [Community WebRTC plugin](https://pub.dev/packages/flutter_webrtc) · [Apple passkeys](https://developer.apple.com/passkeys/) · [Android passkeys](https://developer.android.com/identity/passkeys) · [WebAuthn](https://www.w3.org/TR/webauthn-3/) · [NIST authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b.html)
