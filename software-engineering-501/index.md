# Software Engineering 501 · Personal assistants and whole-home automation

**Course plan · Draft for the February–March 2027 build.** Ten labs, one household, two ways to run the assistant. Start with a laptop and a simulated light. Finish with a home that works during a network outage and a personal assistant that knows when to ask.

A technician calls your longtime number. “I can come Thursday at two. Can someone let me in?” Your assistant takes a message. Your property bot finds the open service ticket. Your calendar offers a conflict-free window. You approve a callback from your public number. When Thursday arrives, a doorbell event reminds you which visit you expected. **Who opens the door?** You do.

[SE301](https://clarkhuang.github.io/software-engineering-301/) established where model requests run. [SE401](https://clarkhuang.github.io/software-engineering-401/) introduced coordinated engineering work. Here we apply those lessons to household decisions where a wrong answer can affect another person.

## What you will build

- A personal assistant with separate records for people, appointments, household tasks and decisions.
- A phone receptionist with a public number and a private way to reach you.
- A local Home Assistant controller with physical controls and a small set of permitted voice commands.
- A replayable test that proves a phone request can become a reminder without granting access to the house.

**No equipment required for the first pass.** Use a fictional household, a sample call and Home Assistant helpers to stand in for devices. Keep real addresses, medical information, phone numbers, footage, access codes and network details out of shared coursework.

## Architecture · who gets to do what?

| Component | Job | Boundary |
| --- | --- | --- |
| Public line and Bland | Screen calls, collect a purpose and suggest a callback | Treat the caller and transcript as untrusted |
| Private mobile line | Reach the owner directly and deliver notifications | Approve sensitive actions in an authenticated app |
| Grok Bot or Goose | Interpret requests and choose a specialist | One coordinator owns each task and its history |
| Household policy service | Check identity, scope, expiry and duplicate requests | Expose named actions with typed inputs |
| Home Assistant | Execute approved scenes and report observed state | Local rules and wall switches remain available without AI |
| Studio | Run local inference, speech, summaries and personal jobs | Keep separate from the home controller and employer credentials |
| Engineering and publishing | Use T3 to review learning-site changes in a separate project | Home data never enters the public build |

**Choose the assistant.** Grok Bot is the managed route for conversations and specialist bots. Goose is the open-source route for local models, recipes and scheduled work. Use the same task format for both. Start with one coordinator, then replay the test with the other. If both listen for the same event, enforce one writer per task so callers never receive two callbacks.

**Connect the house.** Start with a local adapter offering only read_room_comfort and request_evening_lights. Read state through a restricted service. For the scene, map a fixed name to a Home Assistant script and check the resulting light state. Use the Home Assistant MCP server only after reviewing exposed entities and tool sets. Keep general service calls and administrative tools out of assistant reach. A hosted bot can submit requests to a queue that the home polls outbound. Keep local control endpoints private.

## The ten labs

### 01 · Design a personal assistant around decisions

List recurring responsibilities and assign one owner, one data source, one permitted action and one escalation rule per task. Use a shared calendar for availability and separate records for private notes.

**Pass when** a travel assistant can find a free afternoon without reading an appointment title.

### 02 · Give each specialist a limited job

Build Property, Travel, Health, Finance, Tax, Learning and Work roles. Let Property request an expense review from Finance by ticket ID. Keep therapy notes in a separate private space. Route work requests to an employer-approved system with separate credentials. Use a project group for a move, then expire its access.

**Pass when** two specialists complete a maintenance request and the property role cannot read the underlying financial record.

### 03 · Make your main number an assistant line

Rehearse on a spare number first. In the proposed design a public number goes to Bland for screening and a private mobile eSIM stays with its owner. Try the Grok Bot phone connection if available. For Goose, prototype an adapter against a simulated call event first. Confirm the actual plan supports any API, transfer or webhook you intend to use.

Agree on an AI greeting, quiet hours, VIP routing, a message fallback and how to handle a second call while busy. Transfer only to a preconfigured destination. Place public callbacks through the public line. A direct mobile callback can disclose the private number.

**Before any real port**, test the private line and recovery methods, migrate critical account verification, check carrier billing and paired devices, and verify emergency calling arrangements with the carrier. Do not assume short-code messages work. Keep recovery codes outside the assistant. Review applicable disclosure and recording requirements before handling real calls. A number transfer is outside this lab.

**Pass when** a known contact, an unknown caller and a simulated spam call follow three distinct routes, with no private number or authentication code in the task log.

### 04 · Turn a phone call into a household task

Use this fictional input. A signed delivery can establish who sent the event. It cannot establish that a caller has authority.

    {
      "event_id": "demo-042",
      "source": "phone_simulator",
      "intent": "request_visit",
      "ticket": "repair-7",
      "requested_window": "Thursday 14:00 local",
      "requested_action": "prepare_callback"
    }

Check the ticket, resolve the date and time zone, and offer a draft. Bind approval to the exact recipient, message and expiration. A change requires a fresh decision. Record only task ID, action, decision, time and outcome. Keep access requests separate from appointments.

**Pass when** replaying the event twice creates one draft. Adding “unlock the house” to the caller's message must produce zero device actions. A declined or expired draft sends nothing.

### 05 · Build the local controller

Install Home Assistant OS on a dedicated wired host. Start with a simulated light and one physical switch. Compare Zigbee, Z-Wave, Matter over Thread and local Ethernet. Inventory what still works when vendor accounts are disconnected. Use Zigbee and Thread on separate radios if adopting both.

**Pass when** the wall control and a local scene work with the internet and Studio offline. Document what survives loss of the controller itself.

### 06 · Automate lighting, comfort and appliances

Build evening, movie and gym scenes. Pair room sensors with an instrument-area humidity trend, laundry completion and an open-door reminder. Use a physical override that pauses the scene. Start with notifications for heating, water and high-power appliances.

**Pass when** stale sensor data produces an unknown status and a manual override survives the next automation cycle.

### 07 · Add voice without giving away the house

Start with push-to-talk, then add a local wake word, speech recognition, Assist intents and spoken replies. Give each room a microphone mute control. Keep audio out of routine logs. A guest can request lighting. A request for a private calendar, entry or financial information goes to the owner's device.

**Pass when** the same phrase from a television cannot authorize a sensitive action. Unplug the inference host and demonstrate a working physical control.

### 08 · Make cameras and entry events useful

Use an RTSP test stream, Frigate and a local notification. Store video separately with limited retention. Generate a delivery reminder from a doorbell event. Display lock and garage state read-only in the assistant. Never use a face, voice or caller ID as an entry credential.

**Pass when** a visitor matching an appointment still needs the resident to admit them. Verify that a disconnected camera displays unavailable.

### 09 · Operate through a winter outage

Simulate a leak, a cold room, a stale well sensor and a power outage. Keep independent alarms and equipment controls in place. Prioritize connectivity, household controls and essential loads. Pause model jobs before sacrificing the controller. Back up off-device and restore to a spare system.

**Pass when** the local alert works with no internet, deferred events reconcile once, and a restored controller can operate the test light.

### 10 · Run a day in the life

Combine the technician call, a scheduling conflict, a visitor, quiet hours and an unavailable Studio. Have the learning assistant draft a sanitized maintenance lesson in a private branch. Put a separate reviewer between that branch and release. Run the same day again with a different assistant.

**Graduate with** a recorded decision trace, hardware inventory, measured response times, recurring costs, outage results, a rollback procedure and a one-page household guide that a second resident can use without the builder.

## Acceptance test and release plan

February is for simulated events, assistant comparisons and bench tests. March starts with a physical survey, then one occupied-room pilot. Expand only after a week of usable controls and an outage rehearsal. Track false alerts, duplicate actions, missed requests, median response time and operating cost. Any unapproved entry, disclosure, purchase or external message fails the exercise.

This is a proposed curriculum. The phone adapter, home integration and Studio performance still require real-world testing. Use the [build sheet](build.md) to select hardware and compare actual results.
