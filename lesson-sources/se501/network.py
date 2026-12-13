"""Generate the comparison worksheet and its Markdown table from one set of prices."""
from pathlib import Path
from urllib.parse import quote_plus
import csv

root = Path(__file__).resolve().parents[2]/'software-engineering-501'
parts = [
    ('Core','Ubiquiti UCG-Fiber',1,307,'ucg-fiber'),
    ('Core','Ubiquiti USW-Pro-Max-16-PoE',1,439,'usw-pro-max-16-poe'),
    ('Core','Ubiquiti U7-Pro',3,208,'u7-pro'),
    ('Core','Ubiquiti UACC-DAC-SFP10-0.5M',1,13,'10gbps-direct-attach-cable?variant=uacc-dac-sfp10-05m'),
    ('Optional','Ubiquiti U-PoE+ 30W',0,15,'u-poe-plus'),
    ('Optional','Ubiquiti U7 Outdoor',0,219,'u7-outdoor'),
    ('Pilot','Reolink FE-W',1,180,'https://www.walmart.com/ip/5638226340'),
    ('Pilot','Tapo C120',2,35,'https://www.tp-link.com/us/home-networking/cloud-camera/tapo-c120/fb01/'),
    ('Optional','Aqara G100',0,40,'https://us.aqara.com/products/camera-g100'),
]
totals = {}
marker = '<!-- generated prices -->'
path = root/'network-lab.md'
page = path.read_text().split(marker)[0].rstrip()+'\n\n'+marker+'\n\n'
page += '| Package | Product | Qty | Each | Extended | Compare |\n| --- | --- | ---: | ---: | ---: | --- |\n'
with (root/'network-lab.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Package','Product','Quantity','Unit USD','Extended USD','Source','Amazon search'])
    for group,name,qty,price,url in parts:
        if not url.startswith('https://'):
            url='https://store.ui.com/us/en/products/'+url
        amazon='https://www.amazon.com/s?k='+quote_plus(name)
        total=qty*price
        totals[group]=totals.get(group,0)+total
        w.writerow([group,name,qty,price,total,url,amazon])
        page+=f'| {group} | [{name}]({url}) | {qty} | ${price} | ${total} | [Amazon]({amazon}) |\n'
page+=f"""
**Core network ${totals['Core']:,}. Camera pilot ${totals['Pilot']:,}. Combined ${sum(totals.values()):,}.** Optional items have zero baseline quantity. Budget separately for cabling, backup power, recorder, ISP service, domain and paid service tiers. Check commercial-use terms separately.

Use wired PoE backhaul for the three roaming APs where possible. To compare [wireless meshing](https://help.ui.com/hc/en-us/articles/360012622613-UniFi-Device-Adoption), model one wireless hop to a wired parent. Each unwired AP still needs a local injector or another PoE+ source. Two injectors add $30. Test capacity with camera traffic before expanding.
"""
path.write_text(page)
