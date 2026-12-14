# Can a camera dispatch a robot vacuum?

[SE 601](index.md) · [Equipment](systems.md) · [Test a blocked dispatch](replay.md)

A camera sees a patch on the kitchen floor. It might be dry cereal, glare or spilled liquid. The first engineering question is when to leave the robot docked.

## Map one fictional room

1. Use generated floor images and an empty simulator map. In a proposed installation, a local RTSP or ONVIF feed could pass through Frigate for event selection. A generic motion detector does not recognize crumbs. Test a dedicated detector or local vision model against labeled examples.
2. Mark at least four floor points in the image and the corresponding robot map positions. Use well-spaced points with no three on one line. Estimate a planar transform with OpenCV. Check it against additional points withheld from calibration.
3. Transform the debris outline into a room or zone. Reject a target if its uncertainty reaches an excluded area. Moving a camera, shifting a rug landmark or rebuilding the robot map invalidates the calibration. Verify the map version again before dispatch.
4. Require a fresh clear view, an empty permitted zone and confirmed ordinary dry debris. Block liquid, glass, pet waste, cables, toys, people, pets and uncertain classifications. Preserve manual stop and the robot’s own restrictions. In the course, queue a simulated job only.
5. Wait for completion, compare the same view under similar light and record clean, still visible or unknown. Allow at most one reviewed retry. An obstructed view does not prove success.

## Choose the interface

[Valetudo’s MQTT API](https://valetudo.cloud/pages/integrations/mqtt/) supports commands such as cleaning selected segments on compatible robots. Check the [supported hardware guide](https://valetudo.cloud/pages/general/buying-supported-robots/) before considering a Dreame L10s Ultra or another revision. Installation can require firmware modification. Where Matter is available, verify which commands the specific firmware exposes. A vendor integration may still depend on cloud setup or fallback, as the [Roborock integration](https://www.home-assistant.io/integrations/roborock/) illustrates.

## Grade the result

Mix dry cereal, an empty floor, glare, a spill, an occupied room and an old map. Count correct dispatches, missed messes and unsafe dispatches separately. One unsafe dispatch blocks promotion. Crop to the floor, mask private areas, disable audio and discard frames when verification ends.
