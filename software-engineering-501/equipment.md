# Whole Life · Equipment and network plan

[Course](index.md) · [Architecture](architecture.md) · [Download the itemized CSV](equipment.csv)

[UniFi mesh and wireless camera alternatives](network-lab.md) · [Compare Amazon prices](network-lab.csv)

**Original single-host exercise · base estimate $7,278 USD** for a two-level, roughly 3,200 sq ft home with a large attached garage. Optional items add up to $1,285 before wiring. Do not automatically purchase every option. December 2026 planning allowances, rounded to dollars. The three core UniFi prices use the US store totals including the displayed surcharge. Other prices are estimates, not checkout quotes. Amazon links search by model to let you compare sellers. Verify the exact SKU, regional radio, power, return policy and firmware.

Excludes the Studio, taxes, shipping, monthly services, ISP construction, professional work, battery storage, solar, major appliances and HVAC changes. The ISP normally specifies the fiber terminal. Confirm its inclusion and Ethernet handoff. Obtain site quotes before ordering. No address, guest identities or actual network settings are included.

## Start with a bench test

Buy one Zigbee coordinator, one lamp plug, a temperature sensor and one voice endpoint with power. Reuse the laptop. Test local pairing, command feedback and microphone mute with the internet off. Then install the network, pilot one room and expand. Confirm hardwired device compatibility with the appropriate installer. Independent smoke and CO alarms, egress and manual controls remain essential.

## Network · $3,053

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [Cloud Gateway Fiber UCG-Fiber](https://store.ui.com/us/en/products/ucg-fiber) | 1 | $307 | $307 | Dual WAN router |
| [USW Pro Max 16 PoE 180W](https://store.ui.com/us/en/products/usw-pro-max-16-poe) | 1 | $439 | $439 | 4 multigig and 12 gigabit access ports |
| [UniFi U7 Pro](https://store.ui.com/us/en/products/u7-pro) | 3 | $208 | $624 | Main floor, lower level, garage |
| [Ubiquiti UACC-DAC-SFP10-0.5M](https://www.amazon.com/s?k=Ubiquiti+UACC-DAC-SFP10-0.5M) | 1 | $13 | $13 | Short gateway to switch link |
| [Cat6 solid copper cable patch panel keystones](https://www.amazon.com/s?k=Cat6+solid+copper+cable+patch+panel+keystones) | 1 | $350 | $350 | Materials allowance for APs and cameras |
| [12U network rack shelf PDU](https://www.amazon.com/s?k=12U+network+rack+shelf+PDU) | 1 | $250 | $250 | Check ventilation and UPS depth |
| [APC BR1500MS2](https://www.amazon.com/s?k=APC+BR1500MS2) | 2 | $300 | $600 | Separate network and compute UPS. Measure load before ordering |
| [Starlink Standard kit](https://www.starlink.com/residential) | 1 | $350 | $350 | Provisional. Check location offer and obstructions |
| [Starlink Standard mount](https://www.starlink.com/) | 1 | $120 | $120 | Choose after survey |

## Radios · $95

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [SONOFF ZBDongle-P CC2652P](https://www.amazon.com/s?k=SONOFF+ZBDongle-P+CC2652P) | 1 | $35 | $35 | Zigbee2MQTT coordinator |
| [Zooz ZST39 LR US](https://www.amazon.com/s?k=Zooz+ZST39+LR+US) | 1 | $40 | $40 | US Z-Wave JS adapter |
| [USB 2.0 shielded extension 3ft](https://www.amazon.com/s?k=USB+2.0+shielded+extension+3ft) | 2 | $10 | $20 | Separate radios from computer and metal |

## Lighting · $1,345

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [Inovelli Blue VZM31-SN](https://www.amazon.com/s?k=Inovelli+Blue+VZM31-SN) | 18 | $65 | $1,170 | Pilot two. Check loads, box depth and multiway circuits |
| [SONOFF S31 Lite ZB Zigbee US](https://www.amazon.com/s?k=SONOFF+S31+Lite+ZB+Zigbee+US) | 5 | $20 | $100 | Portable lamps only |
| [SONOFF SNZB-01P](https://www.amazon.com/s?k=SONOFF+SNZB-01P) | 5 | $15 | $75 | Physical scene buttons |

## Sensors · $950

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [Aqara temperature humidity sensor T1 Zigbee](https://www.amazon.com/s?k=Aqara+temperature+humidity+sensor+T1+Zigbee) | 8 | $22 | $176 | Piano, bedrooms, gym, office and utility spaces |
| [SONOFF SNZB-03P](https://www.amazon.com/s?k=SONOFF+SNZB-03P) | 6 | $18 | $108 | Hallways, stairs and shared rooms |
| [SONOFF SNZB-04P](https://www.amazon.com/s?k=SONOFF+SNZB-04P) | 12 | $18 | $216 | Doors and windows. Check installation clearances |
| [Zooz ZSE42 800LR](https://www.amazon.com/s?k=Zooz+ZSE42+800LR) | 10 | $26 | $260 | Well area, heaters, sinks and laundry |
| [ESP32 SCD41 CO2 development kit](https://www.amazon.com/s?k=ESP32+SCD41+CO2+development+kit) | 2 | $65 | $130 | Office and gym. Include enclosure and power |
| [ESP32 DS18B20 probe kit](https://www.amazon.com/s?k=ESP32+DS18B20+probe+kit) | 2 | $30 | $60 | Freezer temperature. Check cable entry |

## Access · $605

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [Schlage Connect BE469ZP Z-Wave Plus](https://www.amazon.com/s?k=Schlage+Connect+BE469ZP+Z-Wave+Plus) | 2 | $250 | $500 | Verify fit, offline operation and user-code support |
| [Zooz ZSE43 tilt sensor](https://www.amazon.com/s?k=Zooz+ZSE43+tilt+sensor) | 3 | $35 | $105 | One status sensor per overhead door |

## Video · $910

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [Reolink RLC-810A PoE](https://www.amazon.com/s?k=Reolink+RLC-810A+PoE) | 5 | $100 | $500 | Confirm local streams, field of view and low light |
| [Reolink video doorbell PoE](https://www.amazon.com/s?k=Reolink+video+doorbell+PoE) | 1 | $140 | $140 | Verify cable path and chime |
| [WD Purple 8TB surveillance drive](https://www.amazon.com/s?k=WD+Purple+8TB+surveillance+drive) | 1 | $200 | $200 | Choose compatible storage enclosure |
| [USB 3.2 powered 3.5 inch drive enclosure](https://www.amazon.com/s?k=USB+3.2+powered+3.5+inch+drive+enclosure) | 1 | $70 | $70 | Benchmark sustained writes on Studio |

## Voice · $320

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [ESP32-S3-BOX-3](https://www.amazon.com/s?k=ESP32-S3-BOX-3) | 4 | $65 | $260 | Pilot one satellite before buying more. Test mute and echo |
| [USB C wall charger cable](https://www.amazon.com/s?k=USB+C+wall+charger+cable) | 4 | $15 | $60 | Room satellite power |

## Optional · $1,285

| Model or buying link | Qty | Each | Total | Check |
|---|---:|---:|---:|---|
| [UniFi U7 Outdoor](https://store.ui.com/us/en/products/u7-outdoor) | 1 | $219 | $219 | Only after deck and yard coverage survey |
| [Ubiquiti U-PoE+ 30W](https://www.amazon.com/s?k=Ubiquiti+U-PoE%2B+30W) | 2 | $15 | $30 | Only for wireless AP uplinks with local power |
| [ratgdo32](https://ratcloud.llc/products/ratgdo32) | 3 | $62 | $186 | Only if each exact opener is supported. Verify stock |
| [Zooz Titan ZAC36 valve actuator](https://www.amazon.com/s?k=Zooz+Titan+ZAC36+valve+actuator) | 1 | $160 | $160 | Plumber checks valve, well layout and manual override |
| [IoTaWatt energy monitor current transformers](https://stuff.iotawatt.com/) | 1 | $450 | $450 | System allowance. Verify supply and electrician scope |
| [Intel N100 mini PC 16GB Linux](https://www.amazon.com/s?k=Intel+N100+mini+PC+16GB+Linux) | 1 | $240 | $240 | Move Frigate here if Studio decoding tests fail |
