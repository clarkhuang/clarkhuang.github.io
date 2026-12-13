"""Edit unit allowances here. Regenerate the course to recalculate subtotals."""
from pathlib import Path
import csv
from urllib.parse import quote_plus

items = """Network|Cloud Gateway Fiber UCG-Fiber|1|307|Dual WAN router|ucg-fiber
Network|USW Pro Max 16 PoE 180W|1|439|4 multigig and 12 gigabit access ports|usw-pro-max-16-poe
Network|UniFi U7 Pro|3|208|Main floor, lower level, garage|u7-pro
Network|Ubiquiti UACC-DAC-SFP10-0.5M|1|13|Short gateway to switch link
Network|Cat6 solid copper cable patch panel keystones|1|350|Materials allowance for APs and cameras
Network|12U network rack shelf PDU|1|250|Check ventilation and UPS depth
Network|APC BR1500MS2|2|300|Separate network and compute UPS. Measure load before ordering
Network|Starlink Standard kit|1|350|Provisional. Check location offer and obstructions|https://www.starlink.com/residential
Network|Starlink Standard mount|1|120|Choose after survey|https://www.starlink.com/
Radios|SONOFF ZBDongle-P CC2652P|1|35|Zigbee2MQTT coordinator
Radios|Zooz ZST39 LR US|1|40|US Z-Wave JS adapter
Radios|USB 2.0 shielded extension 3ft|2|10|Separate radios from computer and metal
Lighting|Inovelli Blue VZM31-SN|18|65|Pilot two. Check loads, box depth and multiway circuits
Lighting|SONOFF S31 Lite ZB Zigbee US|5|20|Portable lamps only
Lighting|SONOFF SNZB-01P|5|15|Physical scene buttons
Sensors|Aqara temperature humidity sensor T1 Zigbee|8|22|Piano, bedrooms, gym, office and utility spaces
Sensors|SONOFF SNZB-03P|6|18|Hallways, stairs and shared rooms
Sensors|SONOFF SNZB-04P|12|18|Doors and windows. Check installation clearances
Sensors|Zooz ZSE42 800LR|10|26|Well area, heaters, sinks and laundry
Sensors|ESP32 SCD41 CO2 development kit|2|65|Office and gym. Include enclosure and power
Sensors|ESP32 DS18B20 probe kit|2|30|Freezer temperature. Check cable entry
Access|Schlage Connect BE469ZP Z-Wave Plus|2|250|Verify fit, offline operation and user-code support
Access|Zooz ZSE43 tilt sensor|3|35|One status sensor per overhead door
Video|Reolink RLC-810A PoE|5|100|Confirm local streams, field of view and low light
Video|Reolink video doorbell PoE|1|140|Verify cable path and chime
Video|WD Purple 8TB surveillance drive|1|200|Choose compatible storage enclosure
Video|USB 3.2 powered 3.5 inch drive enclosure|1|70|Benchmark sustained writes on Studio
Voice|ESP32-S3-BOX-3|4|65|Pilot one satellite before buying more. Test mute and echo
Voice|USB C wall charger cable|4|15|Room satellite power
Optional|UniFi U7 Outdoor|1|219|Only after deck and yard coverage survey|u7-outdoor
Optional|Ubiquiti U-PoE+ 30W|2|15|Only for wireless AP uplinks with local power
Optional|ratgdo32|3|62|Only if each exact opener is supported. Verify stock|https://ratcloud.llc/products/ratgdo32
Optional|Zooz Titan ZAC36 valve actuator|1|160|Plumber checks valve, well layout and manual override
Optional|IoTaWatt energy monitor current transformers|1|450|System allowance. Verify supply and electrician scope|https://stuff.iotawatt.com/
Optional|Intel N100 mini PC 16GB Linux|1|240|Move Frigate here if Studio decoding tests fail"""
out=Path(__file__).resolve().parents[2]/'software-engineering-501'
def generate():
    totals={}
    rows=[]
    for l in items.splitlines():
        group,title,count,price,note,*link=l.split('|')
        url=link[0] if link else 'https://www.amazon.com/s?k='+quote_plus(title)
        if not url.startswith('https:'): url='https://store.ui.com/us/en/products/'+url
        subtotal=int(count)*int(price)
        totals[group]=totals.get(group,0)+subtotal
        rows.append([group,title,count,price,subtotal,note,url])
    with (out/'equipment.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['Category','Model or search','Quantity','USD each','USD extended','Check before purchase','URL'])
        w.writerows(rows)
    base=sum(totals.values())-totals['Optional']
    md=f"""# Whole Life · Equipment and network plan

[Course](index.md) · [Architecture](architecture.md) · [Download the itemized CSV](equipment.csv)

[UniFi mesh and wireless camera alternatives](network-lab.md) · [Compare Amazon prices](network-lab.csv)

**Original single-host exercise · base estimate ${base:,} USD** for a two-level, roughly 3,200 sq ft home with a large attached garage. Optional items add up to ${totals['Optional']:,} before wiring. Do not automatically purchase every option. December 2026 planning allowances, rounded to dollars. The three core UniFi prices use the US store totals including the displayed surcharge. Other prices are estimates, not checkout quotes. Amazon links search by model to let you compare sellers. Verify the exact SKU, regional radio, power, return policy and firmware.

Excludes the Studio, taxes, shipping, monthly services, ISP construction, professional work, battery storage, solar, major appliances and HVAC changes. The ISP normally specifies the fiber terminal. Confirm its inclusion and Ethernet handoff. Obtain site quotes before ordering. No address, guest identities or actual network settings are included.

## Start with a bench test

Buy one Zigbee coordinator, one lamp plug, a temperature sensor and one voice endpoint with power. Reuse the laptop. Test local pairing, command feedback and microphone mute with the internet off. Then install the network, pilot one room and expand. Confirm hardwired device compatibility with the appropriate installer. Independent smoke and CO alarms, egress and manual controls remain essential.

"""
    for g,total in totals.items():
        md+=f'## {g} · ${total:,}\n\n| Model or buying link | Qty | Each | Total | Check |\n|---|---:|---:|---:|---|\n'
        for group,t,q,p,v,n,u in rows:
            if g==group:md+=f'| [{t}]({u}) | {q} | ${p} | ${v:,} | {n} |\n'
        md+='\n'
    (out/'equipment.md').write_text(md.rstrip()+chr(10))
    print(base,totals)
if __name__=='__main__': generate()
