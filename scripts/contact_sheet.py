#!/usr/bin/env python3
"""Compare local static raster assets on GitHub-like light/dark surfaces."""
import argparse
from pathlib import Path


def sheet(paths, destination, width=480):
    from PIL import Image, ImageDraw, ImageFont
    paths=list(map(Path,paths));destination=Path(destination)
    if not 1<=len(paths)<=12 or not 240<=width<=800:
        raise ValueError('Use 1-12 inputs and width 240-800')
    if destination.suffix.lower()!='.png': raise ValueError('PNG output required')
    rowh=round(width*.72)+56;gap=18;w=width*2+gap*3;h=rowh*len(paths)+gap*2
    if w*h>16_000_000: raise ValueError('Sheet exceeds 16 megapixels')
    canvas=Image.new('RGB',(w,h),'#252A32');draw=ImageDraw.Draw(canvas)
    font=ImageFont.load_default(size=13)
    for i,p in enumerate(paths):
        with Image.open(p) as raw:
            if raw.width*raw.height>32_000_000 or getattr(raw,'is_animated',False): raise ValueError('Inputs must be static, <=32 MP')
            im=raw.convert('RGBA');im.thumbnail((width-20,rowh-65),Image.Resampling.LANCZOS)
        y=gap+i*rowh;draw.text((gap,y),f'{i+1:02d}  {p.name[:90]}',fill='white',font=font)
        for j,(bg,fg,label) in enumerate([('#FFFFFF','#24292F','LIGHT'),('#0D1117','#F0F6FC','DARK')]):
            x=gap+j*(width+gap);top=y+22;bottom=y+rowh-12
            draw.rounded_rectangle((x,top,x+width,bottom),radius=8,fill=bg)
            draw.text((x+10,top+7),label,fill=fg,font=font)
            canvas.paste(im,(x+(width-im.width)//2,top+24+(bottom-top-24-im.height)//2),im)
    destination.parent.mkdir(parents=True,exist_ok=True)
    with destination.open('xb') as f: canvas.save(f,format='PNG',optimize=True)
    return destination


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('destination');p.add_argument('inputs',nargs='+');p.add_argument('--width',type=int,default=480);a=p.parse_args()
    try: print(sheet(a.inputs,a.destination,a.width))
    except (OSError,ValueError,ImportError) as e: p.exit(2,f'Error: {e}\n')

if __name__=='__main__': main()
