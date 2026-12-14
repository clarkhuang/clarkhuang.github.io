# Connect household equipment locally

[SE 601](index.md) · [Inventory](inventory.md) · [Camera and vacuum](cleaning.md) · [Outage exercise](replay.md)

Start with one observation per device. A thermostat reading, a battery percentage and a leak alarm can appear on one dashboard even when they use different protocols. Control is a separate capability. Verify the exact equipment, firmware, region and permissions before promising it.

## How a reading reaches the assistant

A local adapter translates a device message into a site ID, device ID, quantity, unit, value, observation time, expiry and quality flag. Send events to a local controller through Mosquitto MQTT or a restricted API. Use Home Assistant as the integration layer or implement a small adapter against the same contract. Give each adapter access only to its topics. Reject expired commands and never replay retained control messages.

Display the last known reading with its age. Expired or missing data is unknown. Keep requested, acknowledged and observed state separate. Store a time series locally for trends. The assistant may draft a ticket from a change in behavior. Ordinary rules, alarms and physical controls must continue without the Mac, internet or model.

## Equipment worksheet

These examples are integration candidates. An open interface does not make the appliance firmware open source. The labs use simulators exclusively.

| System | Candidate interface | First acceptance test |
|---|---|---|
| Thermostat and relative humidity | [Venstar ColorTouch T7900](https://www.home-assistant.io/integrations/venstar/) has a local API and humidity controls. Check HVAC compatibility, zones and humidification equipment first | Read temperature, mode, setpoint and humidity offline. Simulate an override and verify it wins |
| Propane supply | [Mopeka Pro Plus M1015](https://www.home-assistant.io/integrations/mopeka/) via Bluetooth and a nearby receiver. Confirm tank geometry and compatibility with the supplier | Compare with a fictional gauge. Reject a stale sample and distinguish a refill from consumption. This measures inventory, not gas leakage |
| Solar and battery | [Victron GX](https://www.home-assistant.io/integrations/victron_gx/) over MQTT or [Enphase Envoy](https://www.home-assistant.io/integrations/enphase_envoy/) for supported data. Identify the inverter, gateway, battery and firmware before selecting an adapter | Compare PV power, load, grid direction and charge level to the local display. Verify offline behavior, including authentication renewal |
| Water consumption | [Compatible meter pulse or optical reader](https://www.home-assistant.io/docs/energy/water/) with ESPHome | Calibrate pulses per unit. Compare a known volume, simulate a counter reset and check overnight flow |
| Water heater | [Community ESPHome EcoNet adapter](https://github.com/esphome-econet/esphome-econet) for compatible Rheem models | Read mode, requested setpoint, available temperatures and fault state. Rehearse changes only on a simulator |
| Leak detection | [Aeotec Water Sensor 8](https://aeotec.com/products/water-sensor-8/) via Z-Wave or compatible local probes | Simulate water near a washer, sink, heater and sump. Test the audible alarm, low battery and missing heartbeat |
| Freeze warning | Rated local temperature probes for vulnerable pipes and cold rooms, plus an independent alarm | Replay a falling temperature, a disconnected probe and a normal recovery. A silent sensor must never report all clear |

For fuel planning, divide usable estimated fuel above the reserve by recent daily use in the same units. Mark the estimate unavailable after a refill, with insufficient history or when consumption is zero. Report the date and confidence alongside the estimate. Never treat an estimate as a delivery guarantee.

For water, combine persistent flow with individual wet probes. A running toilet can cause continuous flow without a wet floor. A failed pipe can wet a sensor while the meter feed is offline. Test both cases. Keep any automatic shutoff separate from AI decisions. Have a qualified installer verify domestic branches, fire protection, heating, manual override and local requirements before considering a live valve. Leave water temperature limits and electrical, combustion and freeze protections with the equipment and qualified professionals.

## Additional factory tickets

- **Laundry and dishes.** Detect a cycle from power or a supported status feed. Remind once after completion. A door opening clears the pending reminder. Test a pause halfway through a cycle.
- **Air and comfort.** Correlate room humidity, particulates and occupancy with purifier, exhaust and dehumidifier status. Test a missing sensor before proposing a change.
- **Energy.** Compare EV charging, solar surplus, tariff periods and battery reserve. Draft a schedule and show which loads would move. Never let an optimizer override backup requirements.
- **Property maintenance.** Track refrigerator duty cycle, dryer duration, filter use, softener salt and sump cycling. Compare like seasons. Open a review ticket for unexplained changes instead of diagnosing a fault.
- **Other appliances.** Use reminders for ovens, coffee machines, pet feeders and trash pickup. Simulate irrigation, pool equipment and lawn mowing with occupancy and manual lockouts. No unattended actuation is part of the exercise.

## Before accepting an adapter

[Download the qualification worksheet](devices.csv). Record setup account requirements separately from normal operation. Disconnect the simulated WAN, restart the gateway, expire a token, remove a sensor and restore the network. Record which functions survived and which still need a vendor service. Keep actual device identifiers and household layouts out of public results.
