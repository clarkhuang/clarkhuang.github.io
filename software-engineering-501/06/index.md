# Connect the web console and mobile app

Can a visitor use one room and nothing else?

[Video](/videos/se501-06.mp4) · [English captions](/videos/se501-06.vtt) · 1:49

## Practice

Use a Flutter room view, REST actions and real-time event updates. Show requested and observed state separately. Build evening, movie and gym scenes with a manual override. Start with notifications for heating, water and high-power appliances.

**Pass when** stale sensor data produces an unknown status and a manual override survives the next automation cycle.

**Guest challenge.** Implement a [two-hour gym invitation](../architecture.html#06-invite-someone-without-sharing-the-house) using personal Google sign-in. Deny a forwarded link, unauthorized entry and a queued command that outlives the grant.

## Transcript

### Different screens, one decision

Build a web console for administration and a Flutter app for iPhone and Android. Give both the same fictional lamp. The important design question is where permission is checked. If the restriction lives only in a hidden button, a second client can skip it entirely.

### Private access

For an owner device, try a private Tailscale connection. Allow the specific service the phone needs. Test an unrelated port and a second device. A working encrypted path proves the networks can communicate. The application still has to check who is signed in and what they may do.

### Visitor access

A visitor shouldn’t have to join a private network to use a temporary web page. A Cloudflare Tunnel can connect an isolated guest service through an outbound connection. Check the visitor’s Google identity, the invitation and its expiration. The guest service needs no access to the administration console.

### Invite one person

Invite one fictional person to control the gym lights for two hours. Match the verified account during enrollment. Bind the grant to a stable account identifier. Forward the same link to another account. The forwarded copy should fail even while the original invitation is valid.

### Approve a sensitive action

For a consequential request, show the exact target and action on a trusted screen. Use a fresh passkey challenge tied to those details. The server verifies the response and checks the grant again before acting. A push notification simply brings you to that review.

### Expire it in flight

Queue the request at ten fifty nine. Before the controller receives it, advance the clock to eleven. The grant has expired. Deny the request, even if the screen still shows a green button. Run that exercise in both the browser and the phone simulator and compare the receipts.

[Previous lesson](../05/) · [Course](../) · [Next lesson](../07/)
