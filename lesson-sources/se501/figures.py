"""Deterministic, accessible architecture plates for the SE501 design review."""
from html import escape
from pathlib import Path

out = Path(__file__).resolve().parents[2] / 'software-engineering-501'
mint,blue,gold,pink,white,soft = '#64edc3','#80bcff','#ffc77d','#e4adff','#f3f8ff','#bed0e5'
parts=[]
def rect(x,y,w,h,c='#14263b',edge='#304861',r=16):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{edge}"/>')
def label(x,y,s,size=21,c=white,b=400,a='start'):
    parts.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{size}" fill="{c}" font-weight="{b}">{escape(s)}</text>')
def line(path,c=mint,end=True,dash=False):
    extra=' stroke-dasharray="7 7"' if dash else ''
    if end: extra+=f' marker-end="url(#a{c[1:]})"'
    parts.append(f'<path d="{path}" stroke="{c}" fill="none" stroke-width="2.5"{extra}/>')
def start(n,title,sub):
    parts.clear()
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 900" width="1440" height="900" role="img" aria-labelledby="title desc" font-family="Arial, Helvetica, sans-serif"><title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>')
    for c in [mint,blue,gold,pink,soft]:
        parts.append(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="{c}"/></marker>')
    rect(0,0,1440,900,'#091523','#091523',0)
    for i,h in enumerate([9,18,28,16,23,10]):
        rect(48+i*7,43-h/2,4,h,mint,mint,2)
    label(106,50,'WHOLE LIFE    /    SE 501',19,mint,700)
    label(1392,50,f'TARGET ARCHITECTURE      {n:02} / 06',18,soft,700,'end')
    label(48,112,title,46,white,700)
    label(49,152,sub,23,soft)
def finish(name,note):
    line('M48 822 H1392','#39516a',False)
    label(48,868,'PROVE IT',18,gold,700)
    label(174,869,note,21)
    (out/(name+'.svg')).write_text('\n'.join(parts+['</svg>\n']))
def box(x,y,w,h,tag,title,desc,c=mint):
    rect(x,y,w,h)
    rect(x+1,y+17,4,h-34,c,c,2)
    label(x+22,y+32,tag,16,c,700)
    label(x+22,y+69,title,25,white,700)
    for i,s in enumerate(desc.split('|')): label(x+22,y+102+i*26,s,20,soft)
def down(x,y,h,c=mint):
    line(f'M{x} {y} v{h}',c)

start(1,'One Studio, three ways in','Planned M5 Ultra  /  512 GB unified memory  /  Production, staging and engineering share one physical host.')
for i,(t,a,b,c) in enumerate([
    ('01   /   RESIDENT','Room voice','Wake word or push-to-talk',mint),
    ('02   /   PRIVATE DEVICE','Flutter companion','Direct controls and approvals',blue),
    ('03   /   PUBLIC CALLER','Twilio + Cloudflare Tunnel','Signed requests and live audio',gold)]):
    x=48+460*i
    box(x,190,424,125,t,a,b,c)

rect(30,352,1380,451,'#0c2030','#426175',22)
label(55,383,'MAC STUDIO',17,soft,700)
label(1382,383,'PRODUCTION',17,soft,700,'end')
for i,(t,a,b,c,d,e) in enumerate([
    ('LOCAL SPEECH','Whisper → intent router','Goose + Ollama for complex tasks','HOUSEHOLD','Home MCP service','Named scenes and room readings|No generic device commands'),
    ('OWNER SESSION','Authenticated API','REST actions · WebSocket events','PERSONAL','Specialist tasks','Calendar · property · travel|Separate records per role'),
    ('RESTRICTED SESSION','Phone receptionist','Local transcription and synthesis','CALL QUEUE','Callback drafts only','No home or calendar credentials|Owner reviews on private device')]):
    x=48+460*i
    col=[mint,blue,gold][i]
    down(x+212,316,82,col)
    box(x,400,424,124,t,a,b,col)
    down(x+212,525,32,col)
    box(x,631,424,149,c,d,e,col)
    down(x+212,600,31,col)
rect(48,557,1344,43,'#25304b','#7768a0',10)
label(720,585,'POLICY CHECK     /     Who asked?     •     Which actions are allowed?     •     Is approval still valid?',20,pink,700,'middle')
finish('whole-life','Try the same lighting request in the lounge and on a public call. Only the authorized room can act.')

start(2,'A conversation with two possible outcomes','Example request   /   “Turn on the reading light.”     The source of the request changes what the system can do.')
for i,t in enumerate(['Speaker','Audio gateway','Local runtime','Policy service','Lamp']):
    x=134+i*290
    rect(x-96,197,192,54,'#17334a','#375369',12)
    label(x,231,t,21,white,700,'middle')
    line(f'M{x} 252 V792','#48617b',False,True)
def event(y,a,b,t,c):
    x=134+290*a; z=134+290*b
    line(f'M{x} {y} H{z}',c)
    label((x+z)/2,y-11,t,19,c,700,'middle')
event(308,0,1,'01   Spoken request',soft)
event(362,1,2,'02   Audio + source',soft)
event(416,2,3,'03   Named action',soft)
rect(48,440,1344,34,'#123b36','#123b36',7)
label(62,464,'A    /    RESIDENT IN THE ROOM     •     Known lighting intent bypasses the language model',18,mint,700)
event(522,3,4,'04   Zigbee command',mint)
event(570,4,3,'05   Observed state',mint)
event(617,3,0,'06   Local speech confirms the light is on only after device feedback',mint)
rect(48,644,1344,34,'#3b3026','#3b3026',7)
label(62,668,'B    /    CALLER VIA TWILIO     •     The relay identifies the phone channel, not the identity of the speaker',18,gold,700)
event(726,3,2,'04   Deny device action',gold)
event(779,2,0,'05   Offer to take a message via the voice gateway',gold)
finish('voice-path','Mute the lamp response. The assistant must report an unconfirmed result. It must never invent success.')

start(3,'From physical hardware to useful state','One registry normalizes different device protocols. A command is a request. Device feedback is evidence.')
for i,(t,a,b,c) in enumerate([
    ('LIGHTING','Zigbee mesh','Dimmers · buttons · room sensors',mint),
    ('PROPERTY','Z-Wave network','Leak sensors · door contacts',blue),
    ('CUSTOM DEVICES','Wi-Fi / Ethernet','ESP32 sensors · energy meters',pink),
    ('VIDEO','PoE / Wi-Fi cameras','Local streams · no audio by default',gold)]):
    y=191+i*146
    box(48,y,384,121,t,a,b,c)
    line(f'M433 {y+61} H485',c)
    box(486,y,402,121,*[
      ('USB COORDINATOR','Zigbee2MQTT','Pair, identify and map capabilities'),
      ('US RADIO','Z-Wave JS','Normalize readings and battery state'),
      ('LOCAL ADAPTER','ESPHome / MQTT','Per-device topics and permissions'),
      ('RTSP / ONVIF','Frigate recorder','Send event metadata, keep video local')][i],c)
    line(f'M889 {y+61} H957',c)
rect(958,191,434,559,'#112c34','#378477')
for i,(t,a,b) in enumerate([
    ('01    DEVICE REGISTRY','Stable identity','Room, capabilities, trusted pairing'),
    ('02    OBSERVED STATE','Event history','Value, timestamp, source, freshness'),
    ('03    LOCAL RULES','Deterministic actions','Manual overrides take precedence'),
    ('04    PRIVATE API','Scoped tools','Flutter, voice and notifications')]):
    y=228+i*139
    label(988,y,t,17,mint,700);label(988,y+37,a,26,white,700);label(988,y+70,b,20,soft)
    if i<3:line(f'M988 {y+93} h372','#386170',False)
label(48,793,'Expansion path    /    Matter.js over Wi-Fi or Thread. Add a Thread border router for Thread accessories.',21,soft)
finish('device-map','Disconnect a sensor and verify its state becomes stale. Stop the Studio and verify manual controls.')

start(4,'Build locally, release deliberately','One 512 GB memory pool  /  Production audio gets priority  /  Staging has synthetic events and no live credentials.')
for i,(tag,title,detail,c) in enumerate([
 ('01    ENGINEERING','Local build','Prioritized ticket → OpenCode|Qwen3-Coder-Next candidate|Offline tests and model logs',blue),
 ('02    STAGING','Replay the household','Simulated switches and calls|Duplicate messages and outages|Independent acceptance tests',gold),
 ('03    PRODUCTION','Last approved release','Goose · rules · speech service|Real devices and personal data|Health checks and rollback',mint)]):
    x=48+464*i
    box(x,211,416,181,tag,title,detail,c)
    if i<2:line(f'M{x+417} 298 h45',c)
line('M1184 394 V448 H256 V394',pink)
rect(438,426,564,45,'#262743','#785e9b',12)
label(720,455,'Failed health check → revert and file a defect',20,pink,700,'middle')
label(48,528,'Proposed memory budget',29,white,700)
label(1392,526,'GB   /   PLANNING ESTIMATES ONLY',17,soft,700,'end')
x=48
for i,(v,t,c) in enumerate([(290,'Large coding weights',blue),(44,'Voice, small model and vision',mint),(48,'Build, staging and live apps',gold),(36,'macOS, data and services',pink),(94,'Unallocated reserve','#a7bbd4')]):
    w=v*1344/512
    rect(x,554,w-3,57,c,c,5)
    label(x+w/2,591,str(v),23,'#091523',700,'middle')
    x+=w
    xx=48+(i%3)*460; yy=656+(i//3)*48
    rect(xx,yy-16,14,14,c,c,3)
    label(xx+26,yy,t,21,white,600)
label(48,774,'290 GB represents the larger Qwen3-Coder 480B download. Budget separately for context and runtime overhead.',20,soft)
finish('release-map','Run a build during a call. Measure delay, memory pressure and dropped audio. Pause the build on regression.')

start(5,'Fiber first, Starlink on standby','Three UniFi U7 Pro access points  /  One roaming network  /  Wired backhaul wherever available')
box(48,192,390,130,'WAN 1    /    PRIMARY','Fiber or cable modem','Confirm Ethernet handoff and tier',mint)
box(48,356,390,130,'WAN 2    /    BACKUP','Starlink Standard','Check handoff and sky view',gold)
box(506,273,396,134,'DUAL WAN    /    FAILOVER','UniFi Cloud Gateway Fiber','Health checks and recovery',blue)
line('M439 257 H470 V310 H505',mint)
line('M439 421 H470 V370 H505',gold)
line('M903 340 H969',blue)
box(970,273,422,134,'10G SFP+    /    DAC UPLINK','UniFi Pro Max 16 PoE','4 × 2.5 GbE · 12 × 1 GbE · 180 W',blue)
label(1181,217,'Local paths stay on the LAN',23,mint,700,'middle')
label(1181,246,'Studio · recorder · device radios',20,soft,400,'middle')
line('M1181 408 V530 H264',blue,False)
for i,(name,desc) in enumerate([('Main floor','Living spaces · piano lounge'),('Lower level','Media room · office'),('Attached garage','Gym · workbench · parking')]):
    x=48+i*456
    down(x+216,530,40,blue)
    box(x,571,432,126,f'AP 0{i+1}    /    U7 PRO    •    PoE+',name,desc,blue)
label(48,747,'Cat6 from switch to each AP. If a cable route is blocked, try one wireless hop with local PoE+ power.',21,white)
label(48,788,'Separate trusted, IoT, camera and guest traffic. Keep the ONT, Starlink, gateway and switch on backup power.',20,soft)
finish('network','Disconnect fiber, start a new call, restore fiber, then disconnect both WANs and test a local scene.')

start(6,'One invitation, separate permissions','Example   /   A Saturday gym visit from 9 to 11 AM local time. The house checks each action separately.')
for i,(tag,t,d,c) in enumerate([
    ('01    OWNER','Invite one Gmail address','Choose rooms, actions and expiry|One use · no shared accounts',blue),
    ('02    GOOGLE SIGN-IN','Confirm the account','Validate ID token and invitation|Bind issuer + stable subject ID',mint),
    ('03    LOCAL POLICY','Check each request','Scope · time · device · revocation|Reject stale or unknown grants',gold)]):
    x=48+i*464
    box(x,206,416,157,tag,t,d,c)
    if i<2:line(f'M{x+417} 282 h45',c)
line('M1184 364 V410 H256',blue,False)
for i,(tag,t,d,c) in enumerate([
    ('ALLOWED','Gym scene','Lights and music in one room|Guest Wi-Fi remains isolated',mint),
    ('SEPARATE GRANT','One designated entry','Fresh device authentication|No other doors or openers',gold),
    ('OUTSIDE THE GRANT','Vehicle and private data','No Tesla access or camera feeds|Use Tesla’s own driver workflow',pink)]):
    x=48+i*464
    down(x+208,410,48,blue)
    box(x,459,416,158,tag,t,d,c)
rect(48,668,1344,111,'#102c37','#306376')
label(74,706,'11 AM OR EARLY REVOCATION',18,mint,700)
label(74,748,'Deny new actions, end active sessions, cancel queued requests and verify any independent credentials.',23)
finish('guest-access','Try a forwarded link, an expired session and a command queued before expiry. All three must fail.')

start(0,'Whole Life   /   the Sample reference build','The Studio proposes work. Policy decides. Local hardware checks again and reports what actually happened.')
parts[:] = [item.replace('TARGET ARCHITECTURE      00 / 06','REFERENCE BUILD     /     V2') for item in parts]
for i,(a,b,d,e,f,g,col) in enumerate([
    ('UNTRUSTED INPUT','Room, car or phone','Wake or tap  /  Twilio test line','LOCAL INFERENCE','Whisper + Qwen + Piper','Private output on personal device',mint),
    ('CONFIRMED IDENTITY','Owner or invited guest','Google sign-in  /  passkey','DURABLE WORK','Nine scoped roles','Temporal  /  PostgreSQL outbox',blue),
    ('ISOLATED BUILD','T3 + OpenCode','M4 Pro to 512 GB Studio','RELEASE CANDIDATE','Coder Next + local CI','Replay  /  stage  /  signed artifact',gold)
]):
    x=48+460*i
    box(x,180,424,120,a,b,d,col)
    down(x+212,300,33,col)
    box(x,334,424,120,e,f,g,col)
    down(x+212,454,30,col)
rect(48,485,1344,87,'#25304b','#7768a0',10)
label(720,519,'AUTHORIZATION    /    Scope + exact request + fresh state + approval + expiry + single writer',24,pink,700,'middle')
label(720,551,'MCP tools propose typed operations. No model, caller, voiceprint or face match can grant access.',21,white,400,'middle')
for i,(a,b,d,col) in enumerate([
    ('SITE CONTROLLER','Pi 5 + local rules','UniFi  /  Zigbee  /  Z-Wave|Manual controls survive outages',mint),
    ('DIGITAL SERVICES','Approved adapters','Draft, verify and reconcile|No duplicate calls or messages',blue),
    ('RECOVERY','Independent evidence','Readback and minimal receipts|Sanitized failures inform tests',gold)
]):
    x=48+460*i
    down(x+212,572,38,col)
    box(x,611,424,158,a,b,d,col)
finish('reference','Disconnect the Studio. Verify a local scene, then replay a stale request and show that it fails.')

start(0,'One Studio, separate ways to connect','Private administration, personal app calls and public telephone calls cross different trust boundaries.')
parts[:] = [item.replace('TARGET ARCHITECTURE      00 / 06','REFERENCE BUILD     /     CLIENTS') for item in parts]
for i,(a,b,d,e,f,g,col) in enumerate([
    ('OWNER ONLY','Web administration','Browser on LAN or Tailscale','PRIVATE HTTPS','Studio console','People, grants, jobs and releases',blue),
    ('IPHONE AND ANDROID','Flutter app','LAN or Tailscale · push-to-talk','APP SESSION','API + WebRTC','Google sign-in and passkeys',mint),
    ('PUBLIC CALLER','Dedicated number','PSTN to Twilio test line','CLOUDFLARE TUNNEL','TwiML + Media Streams','Untrusted audio to local speech',gold)
]):
    x=48+460*i
    box(x,180,424,120,a,b,d,col)
    down(x+212,300,33,col)
    box(x,334,424,120,e,f,g,col)
    down(x+212,454,30,col)
rect(48,485,1344,87,'#25304b','#7768a0',10)
label(720,519,'MAC STUDIO    /    Typed proposal + site policy + fresh state + action-specific approval',24,pink,700,'middle')
label(720,551,'A familiar voice can suggest preferences. A user-verified passkey proves control of an authenticator.',21,white,400,'middle')
for i,(a,b,d,col) in enumerate([
    ('LOW RISK','Local controller','Verify grant and capability|Report observed device state',mint),
    ('SENSITIVE ACTION','Trusted review inbox','Check exact target and expiry|Deny on timeout or altered scope',blue),
    ('UNVERIFIED CALL','Public response only','Draft a callback or take a message|No private data or device authority',gold)
]):
    x=48+460*i
    down(x+212,572,38,col)
    box(x,611,424,158,a,b,d,col)
finish('clients','Replay a familiar voice over the public line. Keep private information and privileged actions on the trusted device.')

def lab_plate(name,title,subtitle,columns,summary,test):
    start(0,title,subtitle)
    parts[:] = [v.replace('TARGET ARCHITECTURE      00 / 06','SIMULATED LAB     /     SE 501') for v in parts]
    for i,rows in enumerate(columns):
        x=48+i*460
        color=[mint,blue,gold][i]
        for j,(tag,heading,detail) in enumerate(rows):
            y=180+j*180
            box(x,y,424,148,tag,heading,detail,color)
            if j<2: down(x+212,y+149,29,color)
    rect(48,726,1344,68,'#102c37','#306376')
    label(720,768,summary,22,mint,700,'middle')
    finish(name,test)

lab_plate('transport-lab','Which connection does the client need?',
    'Follow each simulated request down its column. The application still checks what a person may do.',[
    [('PRIVATE CLIENT','Enrolled laptop','Open the training dashboard|from another network.'),
     ('TAILSCALE','Private service','Check the grant for one port.|Compare direct and relayed paths.'),
     ('VERIFY','Revoke access','A fresh request must fail.|Check the application role too.')],
    [('VISITOR','Browser invitation','Use a temporary account|for a fictional class project.'),
     ('CLOUDFLARE','Tunnel and Access','Verify identity and token.|Route only to the demo service.'),
     ('VERIFY','Expire the invitation','The same URL must fail even|with an active Google session.')],
    [('NETWORK SIMULATOR','Two providers','Connect a test workstation|to a simulated dual-WAN router.'),
     ('UNIFI','Priority failover','Drop the primary link.|Launch a fresh request.'),
     ('VERIFY','Measure recovery','Restore the primary link.|Observe which path returns.')]],
    'A working WAN cannot grant permission. A valid session cannot keep a failed WAN alive.',
    'Disconnect both simulated links. Confirm that a local exercise still runs.')

lab_plate('lens-lab','One chart, three camera choices',
    'Use a synthetic scene and identical lighting. Wireless cameras still need power.',[
    [('FISHEYE','Reolink FE-W','360° indoor ceiling view|12 V DC adapter'),
     ('COMPARE','Unwrap the image','Measure detail in the center|and at the edge.'),
     ('RECORD','Playback format','Does the recorder show a circle|or a corrected image?')],
    [('WIDE ANGLE','Tapo C120','2K wide-angle image|5 V USB-C'),
     ('COMPARE','Overlap two views','Move a chart across the overlap.|Repeat in dim lighting.'),
     ('RECORD','Continuity','Does local playback recover|after a restart?')],
    [('OPTIONAL SUBSTITUTE','Aqara G100','140° diagonal view|5 V input, verify connector'),
     ('COMPARE','Swap one camera','Keep light, chart and distance|fixed for a fair comparison.'),
     ('RECORD','Cost and coverage','Does the extra angle improve|readability where it matters?')]],
    'Use synthetic footage and mute recordings. Compare timestamped frames at the same distance.',
    'Test local playback with internet disconnected. Document limitations before buying more.')
