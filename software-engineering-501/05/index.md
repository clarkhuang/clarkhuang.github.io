# Build the local controller

What still works when the Studio stops?

[Video](/videos/se501-05.mp4) · [English captions](/videos/se501-05.vtt) · 1:48

## Practice

Write a device simulator, stable identifiers, discovery, pairing and capability validation. Start with one Zigbee coordinator and switch via Zigbee2MQTT. Add Z-Wave or Matter only as needed. Never automatically trust discovered devices.

**Pass when** the wall switch and local scene work with the internet and model server offline. Stop the Studio and confirm physical controls still work. Record which scenes are lost.

## Transcript

### Start with a switch

Walk into a dark room and press the switch. How many servers should have to agree before the light comes on? For this lab, the answer is zero. Start with a simulated lamp. We’ll add intelligence without taking away the simplest way to use the room.

### Give it an identity

A coordinator discovers a nearby radio. During a short enrollment window, confirm the device and give it a stable identity. Record its location, capabilities and firmware. If the network address changes tomorrow, the lamp should still be the same lamp.

### Reject the wrong command

Ask a simple on and off plug to dim to thirty percent. It can’t. That’s a successful test if your controller reports unsupported. Silently turning it fully on would change the meaning of the request. Try again with a simulated dimmer that advertises brightness control.

### Wait for readback

Keep two values. Desired brightness is thirty percent. Observed brightness is still zero until the device reports back. In the interface, show pending during that gap. Remove the report and the state becomes unknown. An acknowledgement from a message broker doesn’t prove the lamp changed.

### Respect the person

Now someone switches the light off. An automation sees an unexpected value and turns it back on. That’s a fight between a person and a rule. Add a manual override with an explicit duration, then make every automatic scene check it before issuing another command.

### Test independent failure

Disconnect the simulated internet. Then stop the central host. A small controller with its own radio and rules should still run the local scene. Stop the controller too. What remains? Document the physical switch separately. That final test reveals which parts of your design really are independent.

[Previous lesson](../04/) · [Course](../) · [Next lesson](../06/)
