"""Run without arguments for a silent storyboard. --narrate calls paid xAI TTS."""
import json, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / "ai-tips-19"))
import render

scenes = json.loads((here / "scenes.json").read_text())
render.SCENES = [[title, sub, labels, a + " " + b] for title, sub, labels, a, b in scenes]
render.STEM = "se401-01-platform-review"
render.ROOT = here / "review"
out = render.ROOT / "videos"
(out / "posters").mkdir(parents=True, exist_ok=True)
diagram = here.parents[2] / "software-engineering-401" / "architecture.png"

def draw(scene, index, reveal, path, *args):
    if index == 2:
        with Image.open(diagram) as im:
            im.resize((1280,720), Image.Resampling.LANCZOS).save(path)
        return
    title, sub, labels, speech = scene
    im = Image.new("RGB",(1280,720),"#091728")
    d = ImageDraw.Draw(im)
    def text(x,y,line,size,color="#F3F7FA"):
        font = ImageFont.truetype(str(render.FONT / "Arial.ttf"),size)
        assert d.textlength(line,font=font) < 1210-x, line
        d.text((x,y),line,font=font,fill=color)
    text(68,45,"SE 401    /    LESSON 01                                      EMPLOYEE APP PLATFORM",24,"#7ADCCB")
    text(66,104,title,55)
    text(68,184,sub,28,"#C7D6E7")
    rows = labels.split("|")
    for k,line in enumerate(rows[:reveal if reveal<3 else len(rows)]):
        y=260+84*k
        d.rounded_rectangle((68,y,1212,y+72),14,fill="#152A40")
        text(94,y+18,f"{k+1:02}",28,"#F4BC76")
        text(170,y+16,line,31)
    text(68,626,f"REFERENCE DESIGN    /    FICTIONAL DATA                                      {index+1:02} OF {len(scenes)}",22,"#7ADCCB")
    im.save(path)

render.draw = draw
for n,s in enumerate(render.SCENES):
    draw(s,n,3,out/f"{n:02}.png")
if sys.argv[1:] == ["--narrate"]:
    with tempfile.TemporaryDirectory() as temp:
        render.render(Path(temp), "SE 401   /   LESSON 01")
