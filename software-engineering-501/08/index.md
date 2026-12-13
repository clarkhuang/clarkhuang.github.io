# Choose the right camera view

Can you read the chart at the edge?

[Video](/videos/se501-08.mp4) · [English captions](/videos/se501-08.vtt) · 1:55

## Practice

Compare [a fisheye and two wide-angle views](../network-lab.md). Use an RTSP test stream, Frigate and a local notification. Store video separately with limited retention. Generate a delivery reminder from a doorbell event. Display lock and garage state read-only in the assistant. Never use a face, voice or caller ID as an entry credential.

**Pass when** a visitor matching an appointment still needs the resident to admit them. Verify that a disconnected camera displays unavailable.

## Transcript

### One chart, two views

A camera can show an entire room and still miss the detail you care about. For this exercise, use a printed chart, or a synthetic image. Put the same letters at the center and edge of the view. Which ones can you actually read?

### Unwrap the image

A ceiling fisheye maps a wide scene into a circular image. Software can unwrap it into a panorama or several views. Stretching the edge cannot create missing detail. Check the recorded stream in the local player. The manufacturer’s app may be applying a correction your recorder never receives.

### Compare the hardware

The Reolink F E W is an indoor fisheye that needs twelve volts. The Tapo C one twenty uses U S B C and gives a conventional wide view. The Aqara G one hundred is another wide option. A diagonal field of view and a full circle around a ceiling mount describe different things.

### Trace the power path

Cut simulated power to the camera outlet. The access point is still on battery, but the video disappears. Compare that with a camera powered through its Ethernet cable from a backed up switch. Test the entire chain. Show the time of the last frame so nobody mistakes it for a live view.

### Calculate the disk budget

Start with four megabits per second. Divide by eight to get half a megabyte per second. Multiply by eighty six thousand four hundred seconds per day. That’s forty three point two gigabytes a day, per camera. Measure actual rates and leave room for peaks, filesystem overhead and retention cleanup.

### Prove local playback

Disable internet access in the lab, reboot the camera and open a new recording. Verify the timestamp. Check that the file has no audio track when audio is disabled. Test any microphone separately using synthetic speech. Finally, show a visitor with an appointment. The appointment must never unlock a door.

[Previous lesson](../07/) · [Course](../) · [Next lesson](../09/)
