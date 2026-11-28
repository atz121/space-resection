"""Download the original HEIG-VD photo and render its pre-labelled copy.
Usage: python -m pip install pillow; python prepare_image.py
Or save the official JPG alongside this script before running it.
"""
from pathlib import Path
import csv, hashlib, urllib.request
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
NAME='EB-02-00761_0101_0061.JPG'
URL='https://huggingface.co/datasets/heig-vd-geo/scop-datasets/resolve/main/datasets/drone_heig_2019/images/'+NAME
SHA='94042ed5485a88de11f8717078b4bba249d1a09f434a058099dc22370af8dda2'
photo=ROOT/NAME
if not photo.exists():
    tmp=photo.with_suffix('.part')
    try:
        with urllib.request.urlopen(URL,timeout=60) as response, tmp.open('wb') as f:
            while block:=response.read(1024*1024): f.write(block)
        if hashlib.sha256(tmp.read_bytes()).hexdigest()!=SHA: raise ValueError('SHA256 mismatch')
        tmp.replace(photo)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise SystemExit('Download failed. Download the original JPG manually and save it beside this script:\n'+URL)
if hashlib.sha256(photo.read_bytes()).hexdigest()!=SHA:
    raise SystemExit('Incorrect original file (SHA256 mismatch). Use the official original JPG.')
im=Image.open(photo).convert('RGB')
if im.size!=(5472,3648): raise SystemExit('Unexpected image dimensions')
d=ImageDraw.Draw(im)
try: font=ImageFont.truetype('DejaVuSans-Bold.ttf',58); small=ImageFont.truetype('DejaVuSans.ttf',32)
except OSError:
    font=ImageFont.load_default(size=58); small=ImageFont.load_default(size=32)
for row in csv.DictReader((ROOT/'real_points.csv').open(encoding='utf-8')):
    x,y=float(row['u']),float(row['v']); col='#6fffe1'; r=30
    for c,w in [('#101722',12),(col,6)]:
        d.ellipse((x-r,y-r,x+r,y+r),outline=c,width=w)
        d.line((x-43,y,x+43,y),fill=c,width=w)
        d.line((x,y-43,x,y+43),fill=c,width=w)
    d.text((x+45,y+38 if y<100 else y-88),row['ID'],font=font,fill=col,stroke_width=5,stroke_fill='#101722')
d.rectangle((0,3558,5472,3648),fill='#101722')
d.text((35,3575),'HEIG-VD, Geomatics group | CC BY 4.0 | EB-02-00761_0101_0061.JPG | Added point labels',font=small,fill='white')
out=ROOT/'HEIG-VD_0061_annotated.png'; im.save(out); print('Created:',out)
