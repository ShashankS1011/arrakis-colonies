# Render of the quest map (shots/quetes.png) from build_quests.py
import os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build_quests as b
TEXTS = b.load_texts()
TX = TEXTS.get(sys.argv[1] if len(sys.argv) > 1 else 'fr_fr') or TEXTS['en_us']
CH = b.CH
F = lambda n: ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf', n)
FB = lambda n: ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', n)
COL = {'cf_fremen': (70,140,200), 'cf_atreides': (60,150,90), 'cf_harkonnen': (190,60,50), 'c00s': (200,170,60),
       'cf_corrino': (190,150,230), 'cf_smugglers': (210,140,60), 'cf_bene_gesserit': (120,180,180),
       'c08': (230,120,90), 'c09': (110,170,220), 'c10': (240,210,120), 'c11': (200,150,100)}
SX, SY, PW, PH = 150, 80, 460, 0
panels = []
for cid, icon, qs in CH:
    xs = [q['x'] for q in qs]; ys = [q['y'] for q in qs]
    w = int((max(xs)-min(xs))*SX/2) + 260; h = int((max(ys)-min(ys))*SY) + 260
    panels.append((cid, TX[cid], qs, min(xs), min(ys), w, h))
cols = 3; gap = 30
rows = [panels[i:i+cols] for i in range(0, len(panels), cols)]
W = max(sum(p[5] for p in r) + gap*(len(r)+1) for r in rows)
H = 140 + sum(max(p[6] for p in r) + gap for r in rows)
img = Image.new('RGB', (W, H), (32, 24, 18)); d = ImageDraw.Draw(img)
d.text((gap, 30), "Dune — carte des quêtes (%d chapitres, %d quêtes)" % (len(CH), sum(len(c[2]) for c in CH)), font=FB(48), fill=(240,200,130))
y0 = 120
for r in rows:
    x0 = gap
    for cid, title, qs, mx, my, w, h in r:
        acc = COL.get(cid, (200,130,60))
        d.rounded_rectangle([x0, y0, x0+w, y0+h], 18, fill=(52,40,30), outline=acc, width=3)
        d.text((x0+18, y0+12), title, font=FB(28), fill=acc)
        pos = {q['key']: (x0+110+(q['x']-mx)*SX/2, y0+110+(q['y']-my)*SY) for q in qs}
        for q in qs:
            for dep in q['deps']:
                if dep in pos:
                    d.line([pos[dep], pos[q['key']]], fill=(150,120,90), width=3)
        for q in qs:
            x, y = pos[q['key']]
            rep = any(isinstance(rw[0], str) and rw[0].startswith('/') for rw in q['rewards'])
            d.ellipse([x-20, y-20, x+20, y+20], fill=acc, outline=(255,230,180) if rep else (20,15,10), width=3)
            lines = textwrap.wrap(TX[cid + '/' + q['key']][0], 16)
            for i, l in enumerate(lines[:2]):
                tw = d.textlength(l, font=F(17))
                d.text((x-tw/2, y+24+i*20), l, font=F(17), fill=(235,225,210))
        x0 += w + gap
    y0 += max(p[6] for p in r) + gap
out = os.path.join(ROOT, 'shots/quetes.png'); os.makedirs(os.path.dirname(out), exist_ok=True); img.save(out); print(out, img.size)
