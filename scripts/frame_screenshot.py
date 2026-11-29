#!/usr/bin/env python3
"""Quick one-image composition. For bespoke layouts use compose_scene.py (Pillow)."""
import argparse
from pathlib import Path
try:
    from .compose_scene import PRESETS, add_subject, backdrop, color, open_source
except ImportError:
    from compose_scene import PRESETS, add_subject, backdrop, color, open_source


def frame(source, destination, accent='#2DD4BF', background='studio', radius=12, max_width=1600, secondary='#5677D1', base='#111B28', shadow='floating'):
    from PIL import Image
    source,destination=Path(source),Path(destination)
    if destination.exists() or destination.is_symlink(): raise FileExistsError('Refusing to overwrite an existing file')
    if destination.suffix.lower()!='.png': raise ValueError('Output must be PNG')
    for c in (accent,secondary,base): color(c)
    if background not in PRESETS or background=='custom' or not 0<=radius<=100 or not 200<=max_width<=4096 or shadow not in ('floating','subtle','none'):
        raise ValueError('Invalid framing options')
    img=open_source(source)
    img.thumbnail((max_width,min(3200,max_width*2)),Image.Resampling.LANCZOS)
    w,h=img.size; unit=min(w,h);pad=max(24,round(unit*.23)); W,H=w+2*pad,h+2*pad
    if W*H>12_000_000: raise ValueError('Canvas too large; lower max width')
    spec={'style':background}
    if background!='transparent':
        spec.update({'box':[.018,.05,.964,.90],'accent':accent,'secondary':secondary,'base':base,'radius':max(10,radius+6)})
    canvas=backdrop((W,H),spec)
    subject={'box':[pad/W,pad/H,w/W,h/H],'radius':radius}
    if shadow=='none':
        subject['shadow']={k:{'blur':0,'dx':0,'dy':0,'opacity':0} for k in ('ambient','contact')}
    elif shadow=='subtle':
        subject['shadow']={'ambient':{'blur':max(2,round(unit*.028)),'dx':0,'dy':max(1,round(unit*.02)),'opacity':.28},'contact':{'blur':2,'dx':0,'dy':2,'opacity':.18}}
    add_subject(canvas,img,subject)
    destination.parent.mkdir(parents=True,exist_ok=True)
    with destination.open('xb') as f: canvas.save(f,format='PNG',optimize=True)
    return destination


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('destination',type=Path)
    p.add_argument('--accent',default='#2DD4BF');p.add_argument('--secondary',default='#5677D1');p.add_argument('--base',default='#111B28')
    p.add_argument('--background',choices=[x for x in PRESETS if x!='custom'],default='studio')
    p.add_argument('--radius',type=int,default=12);p.add_argument('--max-width',type=int,default=1600)
    p.add_argument('--shadow',choices=['floating','subtle','none'],default='floating')
    a=p.parse_args()
    try: print(frame(a.source,a.destination,a.accent,a.background,a.radius,a.max_width,a.secondary,a.base,a.shadow))
    except (OSError,ValueError,TypeError,ImportError) as e: p.exit(2,f'Error: {e}\n')

if __name__=='__main__': main()
