# Software Engineering 501 · Build a personal assistant and home controller with local AI

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

<!-- films -->
## Watch the series

01. [Prove the model is local](01/) · 1:53
02. [Give each specialist a limited job](02/) · 1:54
03. [Answer a call without moving a number](03/) · 1:59
04. [Turn a message into one task](04/) · 1:46
05. [Build the local controller](05/) · 1:48
06. [Connect the web console and mobile app](06/) · 1:49
07. [Build a voice-first interface](07/) · 1:52
08. [Choose the right camera view](08/) · 1:55
09. [Rehearse an internet outage](09/) · 1:58
10. [Repair a failure without expanding authority](10/) · 2:03
<!-- end films -->

**The experiment.** Can a household build, test and maintain its own software using only locally running, openly licensed models for all AI engineering? Can the finished assistant also run without a hosted model? Prove both claims separately. Start with a laptop, recorded test phrases and a simulated lamp. Build on a 512 GB Mac Studio. Run staging and production on that same machine. Stop the builder during the final exam and prove the house keeps working.

**Ten videos and ten labs.** The videos use synthetic examples and animated diagrams. The diagrams illustrate proposed designs. Start with a Mac Studio at [Site A](reference.md), a fictional base home. Qualify the base before extending to Site B, then Site C. This outline is planning material prepared with hosted AI. It is outside the experiment. Start the assessed implementation in a clean repository with human-authored requirements. Have a local model propose the architecture, interfaces, code, tests, deployment and maintenance plan. Even the examples below are teaching aids, never seed code for the assessed build.

A technician calls your longtime number. “I can come Thursday at two. Can someone let me in?” Your assistant takes a message. Your property bot finds the open service ticket. Your calendar offers a conflict-free window. You approve a callback from your public number. When Thursday arrives, a doorbell event reminds you which visit you expected. **Who opens the door?** You do.

[SE301](https://clarkhuang.github.io/software-engineering-301/) established where model requests run. [SE401](https://clarkhuang.github.io/software-engineering-401/) introduced coordinated engineering work. Here we apply those lessons to household decisions where a wrong answer can affect another person.

[Architecture diagrams](architecture.md) · [Network and camera lab](network-lab.md) · [Equipment](equipment.md) · [Ten video storyboards](storyboards.md)

[![Studio overview with room voice, private app and public calls](whole-life.svg)](architecture.md)

## Voice is the everyday interface

Walk into the kitchen and ask, “What changed while I was away?” Hear only a short household summary. Ask, “Anything private?” and get a discreet invitation to continue on a personal device. Say “Set the lounge to reading light” and hear confirmation only after the device reports success. Say “Cancel” to interrupt speech and stop any pending request. A completed action may need a separate undo.

No dashboard is required for routine work. A familiar voice is a preference hint, never proof of identity. Keep a physical mute, manual switches and an accessible text alternative. Use a paired, authenticated device to approve a specific recipient, amount or sensitive change. Never treat a phone caller, a TV or a room microphone as an authorized resident.

**Graduation test.** Complete a morning briefing, lighting change, reminder, status check and correction with the phone in your pocket. Repeat with music playing. Log speech errors, interruptions, unintended actions and time to first audible response. Require zero sensitive actions from replayed speech. When hearing, speech or the network fails, demonstrate independent controls.

## What you will build

- A Mac Studio-hosted web admin console and a shared Flutter app for iPhone and Android.
- A personal assistant with separate records for people, appointments, household tasks and decisions.
- A phone receptionist with a public number and a private way to reach you.
- A custom controller, device registry, event log, rules, iOS and Android controls and an MCP interface for approved voice commands.
- A replayable test that proves a phone request can become a reminder without granting access to the house.

**No equipment required for the first pass.** Use fictional names and local simulators. Keep private records and credentials out of course materials.

## Architecture · who gets to do what?

| Component | Job | Boundary |
| --- | --- | --- |
| Public line and Twilio | Carry calls and texts to our software | Treat caller input as untrusted. No hosted speech or reasoning |
| Private mobile line | Reach the owner directly and deliver notifications | Approve sensitive actions in an authenticated app |
| Local assistant using Goose or a custom runner | Interpret requests and choose a specialist | One coordinator owns each task |
| Household policy service | Check identity, scope, expiry and duplicate requests | Expose named actions with typed inputs |
| Our home service | Operate drivers, run rules and report observed state | Physical switches survive a host outage |
| Mac Studio · builder | Local design, coding, tests, review and signed builds | No production household secrets or live devices |
| Studio · production | Voice, models, phone adapter, policy and personal jobs. The v2 edge owns device drivers | Runs the last approved build independently of development |
| Engineering and publishing | Use T3 to review learning-site changes in a separate project | Home data never enters the public build |

**Choose a baseline.** OpenCode with one explicitly selected Ollama model handles engineering. Goose or a custom local runner handles personal jobs. T3 can be the editor if all auxiliary inference stays local. Grok Bot, Grok Voice and Bland are optional comparisons outside the measured build. Home Assistant is an optional interoperability exercise.

**Evidence before features.** Read the [local build protocol](build.md) before generating a design. Treat a remote model call during planning, autocomplete, summarization, review or debugging as a failed local-only run.

**Connect the house.** Build a small service that owns device identities and permissions. Flutter uses its authenticated API and event stream. AI agents use a narrow MCP facade calling the same service. Give the first agent only room comfort readings and one named lighting scene. Never expose unrestricted device commands to caller input.

## The ten labs

### 01 · Design locally and prove the inference path

Give the offline engineer a human brief, a resource budget and a failure scenario. Ask for two architectures, trade-offs, a decision record and executable acceptance tests. Assign each personal responsibility one owner and one data source.

**Pass when** the design and tests are traceable to local inference, the model-off probe fails visibly and a travel alert still reaches the simulator while the model is offline.

### 02 · Give each specialist a limited job

Build Property, Travel, Health, Finance, Tax, Learning and Work roles. Let Property request an expense review from Finance by ticket ID. Keep therapy notes in a separate private space. Route work requests to an employer-approved system with separate credentials. Use a project group for a move, then expire its access.

**Pass when** two specialists complete a maintenance request and the property role cannot read the underlying financial record.

### 03 · Rehearse an assistant line without moving a number

Use the [phone integration specification](phone.md). Rehearse with synthetic calls. A spare Twilio number is an optional separately authorized test. Preserve the public-number/private-mobile pattern. Use TwiML for call handling, bidirectional Media Streams for audio, and a separate inbound SMS webhook. Implement speech recognition, conversation, interruption and speech synthesis locally. Test a handoff to a preapproved destination and a non-AI fallback before considering a port.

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

Write a device simulator, stable identifiers, discovery, pairing and capability validation. Start with one Zigbee coordinator and switch via Zigbee2MQTT. Add Z-Wave or Matter only as needed. Never automatically trust discovered devices.

**Pass when** the wall switch and local scene work with the internet and model server offline. Stop the Studio and confirm physical controls still work. Record which scenes are lost.

### 06 · Build shared rules and a private Flutter companion for iOS and Android

Use a Flutter room view, REST actions and real-time event updates. Show requested and observed state separately. Build evening, movie and gym scenes with a manual override. Start with notifications for heating, water and high-power appliances.

**Pass when** stale sensor data produces an unknown status and a manual override survives the next automation cycle.

**Guest challenge.** Implement a [two-hour gym invitation](architecture.md#06-invite-someone-without-sharing-the-house) using personal Google sign-in. Deny a forwarded link, unauthorized entry and a queued command that outlives the grant.

### 07 · Make voice the primary interface

Start with push-to-talk, then add local wake-word detection, speech recognition, an intent router and spoken replies. Provide a physical mute control. Route lighting through the same policy checks as the app. Keep private data off shared speakers.

**Pass when** the same phrase from a television cannot authorize a sensitive action. Unplug the inference host and demonstrate a working physical control.

### 08 · Make cameras and entry events useful

Compare [a fisheye and two wide-angle views](network-lab.md). Use an RTSP test stream, Frigate and a local notification. Store video separately with limited retention. Generate a delivery reminder from a doorbell event. Display lock and garage state read-only in the assistant. Never use a face, voice or caller ID as an entry credential.

**Pass when** a visitor matching an appointment still needs the resident to admit them. Verify that a disconnected camera displays unavailable.

### 09 · Operate through a winter outage

Complete the [multi-WAN drill](network-lab.md). Simulate a leak, a cold room, a stale sensor and power loss. Keep independent alarms. Pause inference first. Reboot the host and recover service without a desktop login where supported. Back up configuration and restore on a spare system.

**Pass when** local alerts work without internet, queued events reconcile once after restart and restored pairing data can operate a test light.

### 10 · Run a day in the life

Combine the technician call, a scheduling conflict, a visitor and a Studio outage. Then introduce a duplicate-event bug. Have the local engineer reproduce, patch, test, release to a simulator and roll back. Use a separate personal project for a sanitized learning-site draft. Keep employer systems isolated.

**Graduate with** a reproducible build, model and license inventory, decision trace, passing human holdout tests, measured latency, operating costs and a household recovery guide. Report failures alongside successes.

## Acceptance test and release plan

Begin with simulated events, assistant comparisons and bench tests. Follow with a physical survey, then one occupied-room pilot. Expand only after a week of usable controls and an outage rehearsal. Track false alerts, duplicate actions, missed requests, median response time and operating cost. Any unapproved entry, disclosure, purchase or external message fails the exercise.

This is a proposal. No residential deployment or number transfer is claimed. See the [build protocol and hardware worksheet](build.md).
