"""Draw the SE 401 platform overview on macOS with Pillow."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
im=Image.new('RGB',(1920,1080),'#091728')
d=ImageDraw.Draw(im)
def label(x,y,text,size,color='#F3F7FA',face=0):
    font=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',size,index=face)
    d.text((x,y),text,font=font,fill=color,anchor='lm')
def arrow(x,y,color):
    d.line((x,y,x+40,y),fill=color,width=4)
    d.polygon([(x+40,y-9),(x+54,y),(x+40,y+9)],fill=color)
label(68,65,'SE 401     /     GOOGLE CLOUD REFERENCE DESIGN',25,'#7ADCCB')
label(66,139,'How an employee request becomes a private app',57)
rows=[
 ('01    REQUEST    /    Check who is asking and what they can do','#7ADCCB',[
 ('Google sign-in','Work account','IAP checks group access'),('Cloud Run portal','Describe a change','Confirm the example'),('Policy service','Check role and budget','Select an allowed model'),('Cloud Tasks','Queue a build ID','Reserve capacity')]),
 ('02    BUILD    /    Use test data inside a disposable workspace','#F4BC76',[
 ('Isolated T3 session','Approved model broker','Schema and fixtures'),('GitHub App broker','Validate the patch','Open a monorepo PR'),('Cloud Build','Test affected apps','Check a private preview'),('Release controller','Verify policy and tests','Promote a pinned version')]),
 ('03    RUN    /    Check the current viewer on every data request','#A7BFFF',[
 ('Employee opens app','Sign in through IAP','Check app membership'),('Cloud Run runtime','Render approved bundle','Request a named query'),('Data gateway','Verify viewer and scope','Apply limits and filters'),('BigQuery view','Enforce source rights','Return permitted rows')])]
for i,(name,c,cards) in enumerate(rows):
    y=217+260*i
    label(70,y,name,29,c)
    for j,(title,a,b) in enumerate(cards):
        x=68+j*460
        d.rounded_rectangle((x,y+36,x+402,y+211),radius=18,fill='#152A40')
        label(x+20,y+77,title,32)
        label(x+20,y+132,a,27,'#D4DEEA',5)
        label(x+20,y+170,b,27,'#D4DEEA',5)
        if j<3: arrow(x+404,y+123,c)
label(68,1018,'Firestore records ownership, approvals and usage. Cloud Storage holds versioned bundles. Logs link each release to its tests.',26,'#CEDBE8',5)
im.save(Path(__file__).resolve().parents[2] / 'software-engineering-401' / 'architecture.png',optimize=True)
