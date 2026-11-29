#!/usr/bin/env python3
"""Offline screenshot composition with layered backdrops and exterior shadows (Pillow)."""
import argparse
import json
import math
import random
import re
from pathlib import Path


MAX_PIXELS = 12_000_000
DEFAULT_STAGE = [.025,.05,.95,.90]
PRESETS = ('transparent', 'studio', 'gradient', 'ribbons', 'contours', 'mesh', 'custom')


def number(value, lo, hi, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not lo <= value <= hi:
        raise ValueError(f'{name} must be a number in [{lo}, {hi}]')
    return value


def integer(value, lo, hi, name):
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f'{name} must be an integer')
    return number(value, lo, hi, name)


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', value):
        raise ValueError('Colors must be #RRGGBB')
    return tuple(int(value[i:i+2], 16) for i in (1, 3, 5))


def rect(value, name='box'):
    if not isinstance(value, list) or len(value) != 4:
        raise ValueError(f'{name} must be [x, y, width, height]')
    x, y, w, h = [number(v, 0, 1, name) for v in value]
    if w <= 0 or h <= 0 or x+w > 1.000001 or y+h > 1.000001:
        raise ValueError(f'{name} must fit inside the canvas')
    return x, y, w, h


def pixel_box(box, w, h):
    x, y, bw, bh = box
    return (round(x*w), round(y*h), round((x+bw)*w), round((y+bh)*h))


def mix(a, b, t):
    return tuple(round(x+(y-x)*t) for x, y in zip(a,b))


def shape_layer(size, shapes):
    from PIL import Image, ImageDraw
    w,h=size
    layer=Image.new('RGBA',size)
    if not isinstance(shapes,list) or len(shapes)>120:
        raise ValueError('shapes must be an array of at most 120 items')
    for item in shapes:
        if not isinstance(item,dict) or set(item)-{'type','points','box','color','opacity','width'}:
            raise ValueError('Unknown shape property')
        kind=item.get('type')
        rgba=(*color(item.get('color','#FFFFFF')),round(255*number(item.get('opacity',.15),0,1,'shape opacity')))
        one=Image.new('RGBA',size)
        d=ImageDraw.Draw(one)
        if kind in ('ellipse','rectangle'):
            coords=item.get('box')
            if not isinstance(coords,list) or len(coords)!=4:
                raise ValueError('shape box must be [x,y,width,height]')
            x,y,bw,bh=[number(v,-2,3,'shape box') for v in coords]
            if bw<=0 or bh<=0: raise ValueError('shape dimensions must be positive')
            box=(round(x*w),round(y*h),round((x+bw)*w),round((y+bh)*h))
            (d.ellipse if kind=='ellipse' else d.rectangle)(box,fill=rgba)
        elif kind in ('polygon','line'):
            pts=item.get('points')
            if not isinstance(pts,list) or not (3 if kind=='polygon' else 2)<=len(pts)<=100:
                raise ValueError('Invalid shape points')
            xy=[]
            for p in pts:
                if not isinstance(p,list) or len(p)!=2: raise ValueError('Point must be [x,y]')
                xy.append((round(number(p[0],-2,3,'point x')*w),round(number(p[1],-2,3,'point y')*h)))
            if kind=='polygon': d.polygon(xy,fill=rgba)
            else: d.line(xy,fill=rgba,width=max(1,round(number(item.get('width',.002),.0002,.05,'line width')*min(w,h))),joint='curve')
        else: raise ValueError('Unknown shape type')
        layer.alpha_composite(one)
    return layer


def preset_shapes(style, accent, secondary):
    if style=='ribbons':
        # Off-center overlapping cut-paper geometry, not a centered stock blob.
        return [
            {'type':'polygon','points':[[-.16,1.1],[.20,-.12],[.45,-.12],[.10,1.1]],'color':accent,'opacity':.50},
            {'type':'polygon','points':[[.09,1.1],[.44,-.15],[.63,-.15],[.30,1.1]],'color':accent,'opacity':.23},
            {'type':'polygon','points':[[.65,-.1],[1.08,-.1],[1.08,1.1],[.88,1.1]],'color':secondary,'opacity':.42},
            {'type':'polygon','points':[[.72,-.1],[.82,-.1],[1.13,.85],[1.13,1.14]],'color':secondary,'opacity':.26},
            {'type':'line','points':[[-.1,.97],[.43,-.1]],'color':'#FFFFFF','opacity':.18,'width':.003},
        ]
    if style=='contours':
        return [{'type':'line','points':[[.80+.42*math.cos(t/60*math.tau)*s,.10+.55*math.sin(t/60*math.tau)*s] for t in range(61)],'color':accent,'opacity':.14,'width':.002} for s in (.50,.64,.78,.92,1.06,1.20,1.34)] + [
            {'type':'polygon','points':[[-.1,.86],[.26,.48],[.54,1.1],[-.1,1.1]],'color':secondary,'opacity':.17},
        ]
    if style=='mesh':
        return [
            {'type':'ellipse','box':[-.28,-.48,.9,1.15],'color':accent,'opacity':.18},
            {'type':'ellipse','box':[.65,.45,.65,.9],'color':secondary,'opacity':.27},
            {'type':'line','points':[[0,.86],[.16,.65],[.38,.79],[.63,.32],[.92,.48],[1.1,.14]],'color':'#FFFFFF','opacity':.14,'width':.002},
        ]
    return []


def backdrop(size, spec):
    from PIL import Image, ImageDraw, ImageChops
    if not isinstance(spec,dict) or set(spec)-{'style','box','base','accent','secondary','radius','lights','shapes','grain','seed','grid'}:
        raise ValueError('Unknown backdrop property')
    style=spec.get('style','studio')
    if style not in PRESETS: raise ValueError('Unknown backdrop style')
    canvas=Image.new('RGBA',size)
    if style=='transparent':
        if set(spec)-{'style'}: raise ValueError('Transparent backdrop accepts only style')
        return canvas
    box=rect(spec.get('box',DEFAULT_STAGE),'backdrop box')
    x,y,x2,y2=pixel_box(box,*size); w,h=x2-x,y2-y
    if min(w,h)<8: raise ValueError('Backdrop too small')
    base=color(spec.get('base','#111B28')); accent=spec.get('accent','#2DD4BF'); secondary=spec.get('secondary','#5677D1')
    a,b=color(accent),color(secondary)
    lights=spec.get('lights',[
        {'x':.13,'y':.11,'radius':.83,'color':accent,'strength':.55},
        {'x':.94,'y':.88,'radius':.78,'color':secondary,'strength':.48},
    ] if style!='gradient' else [{'x':.5,'y':0,'radius':1.4,'color':accent,'strength':.22}])
    if not isinstance(lights,list) or len(lights)>8: raise ValueError('At most eight lights')
    parsed=[]
    for light in lights:
        if not isinstance(light,dict) or set(light)!={'x','y','radius','color','strength'}: raise ValueError('Invalid light properties')
        parsed.append((number(light['x'],-1,2,'light x'),number(light['y'],-1,2,'light y'),number(light['radius'],.05,3,'light radius'),color(light['color']),number(light['strength'],0,1,'light strength')))
    # Low-resolution lighting field followed by smooth resampling: compact and bounded.
    sw,sh=min(240,w),min(240,h); pixels=[]
    for iy in range(sh):
        for ix in range(sw):
            nx,ny=ix/max(1,sw-1),iy/max(1,sh-1)
            rgb=base
            for lx,ly,r,lc,strength in parsed:
                dist=math.hypot((nx-lx)*w/min(w,h),(ny-ly)*h/min(w,h))/r
                rgb=mix(rgb,lc,strength*math.exp(-2.2*dist*dist))
            pixels.append(rgb)
    small=Image.new('RGB',(sw,sh));small.putdata(pixels)
    panel=small.resize((w,h),Image.Resampling.BICUBIC).convert('RGBA')
    shapes=spec.get('shapes',preset_shapes(style,accent,secondary))
    panel.alpha_composite(shape_layer(panel.size,shapes))
    grid=number(spec.get('grid',.0),0,.30,'grid opacity')
    if grid:
        pattern=Image.new('RGBA',panel.size); d=ImageDraw.Draw(pattern); step=max(14,min(w,h)//16)
        for gx in range(step//2,w,step):
            for gy in range(step//2,h,step): d.ellipse((gx,gy,gx+1,gy+1),fill=(255,255,255,round(grid*255)))
        panel.alpha_composite(pattern)
    grain=number(spec.get('grain',0),0,.08,'grain')
    seed=integer(spec.get('seed',0),0,2**32-1,'seed')
    if grain:
        # Sparse, low-amplitude texture; optional because raster noise increases PNG size.
        rng=random.Random(seed); n=Image.new('L',(w,h)); n.putdata([rng.randrange(256) for _ in range(w*h)])
        noise=Image.merge('RGBA',(n,n,n,Image.new('L',(w,h),round(255*grain))))
        panel.alpha_composite(noise)
    radius=integer(spec.get('radius',18),0,200,'backdrop radius')
    mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=min(radius,w//2,h//2),fill=255)
    panel.putalpha(ImageChops.multiply(panel.getchannel('A'),mask)); canvas.alpha_composite(panel,(x,y))
    return canvas


def open_source(source):
    from PIL import Image, ImageOps
    with Image.open(source) as raw:
        if raw.width*raw.height>32_000_000: raise ValueError('Source exceeds 32 megapixels')
        return ImageOps.exif_transpose(raw).convert('RGBA')


def fitted_geometry(canvas_size, image_size, spec):
    if not isinstance(spec,dict) or set(spec)-{'source','box','radius','edge','shadow','upscale'}:
        raise ValueError('Unknown subject property')
    W,H=canvas_size; x0,y0,x1,y1=pixel_box(rect(spec['box'],'subject box'),W,H)
    upscale=spec.get('upscale',False)
    if not isinstance(upscale,bool): raise ValueError('upscale must be boolean')
    iw,ih=image_size
    scale=min((x1-x0)/iw,(y1-y0)/ih, float('inf') if upscale else 1)
    if scale<=0: raise ValueError('Subject too small')
    w,h=max(1,round(iw*scale)),max(1,round(ih*scale))
    return x0+(x1-x0-w)//2,y0+(y1-y0-h)//2,w,h


def shadow_layers(spec, w, h):
    shadow=spec.get('shadow',{})
    if not isinstance(shadow,dict) or set(shadow)-{'color','ambient','contact'}: raise ValueError('Unknown shadow property')
    rgb=color(shadow.get('color','#000000'))
    default={'ambient':{'blur':max(6,round(min(w,h)*.044)),'dx':0,'dy':max(2,round(min(w,h)*.045)),'opacity':.48},'contact':{'blur':max(2,round(min(w,h)*.010)),'dx':0,'dy':max(1,round(min(w,h)*.013)),'opacity':.28}}
    layers=[]
    for name in ('ambient','contact'):
        layer=shadow.get(name,default[name])
        if not isinstance(layer,dict) or set(layer)!={'blur','dx','dy','opacity'}: raise ValueError('Invalid shadow properties')
        blur=number(layer['blur'],0,160,'shadow blur'); dx=integer(layer['dx'],-400,400,'shadow dx');dy=integer(layer['dy'],-400,400,'shadow dy');opacity=number(layer['opacity'],0,1,'shadow opacity')
        layers.append((name,blur,dx,dy,opacity))
    return rgb,layers


def edge_params(spec):
    edge=spec.get('edge')
    if edge is None: return None
    if not isinstance(edge,dict) or set(edge)!={'color','opacity','width'}: raise ValueError('Invalid edge properties')
    return integer(edge['width'],1,4,'edge width'),(*color(edge['color']),round(number(edge['opacity'],0,1,'edge opacity')*255))


def clipping_problem(canvas_size, geometry, spec):
    W,H=canvas_size; x,y,w,h=geometry
    _,layers=shadow_layers(spec,w,h)
    edge=edge_params(spec)
    for name,blur,dx,dy,opacity in layers:
        if opacity and (x+dx-3*blur<0 or y+dy-3*blur<0 or x+w+dx+3*blur>W or y+h+dy+3*blur>H):
            return f'{name} shadow would be clipped; enlarge canvas, reduce blur or shrink/reposition subject'
    if edge is not None:
        ew,rgba=edge
        if rgba[3] and (x-ew<0 or y-ew<0 or x+w+ew>W or y+h+ew>H):
            return 'Outer edge would be clipped; enlarge canvas or reduce outline'
    return None


def fit_centered_effects(canvas_size, image_size, spec):
    """Shrink only the centered envelope, keeping aspect ratio, center and effects.

    Free placement remains strict. Search the largest feasible centered envelope
    using the same fitted pixel geometry and clipping predicate as the renderer.
    """
    geometry=fitted_geometry(canvas_size,image_size,spec)
    if not clipping_problem(canvas_size,geometry,spec): return spec,False
    x,y,bw,bh=rect(spec['box'],'subject box'); cx=x+bw/2;cy=y+bh/2
    def candidate(scale):
        w,h=bw*scale,bh*scale
        return dict(spec,box=[cx-w/2,cy-h/2,w,h])
    # Shrink iteratively first, because a very small or off-center stage may
    # leave no feasible space for explicit fixed-pixel effects.
    hi=1.; low=None
    for step in range(1,65):
        factor=.94**step
        item=candidate(factor)
        try: g=fitted_geometry(canvas_size,image_size,item)
        except ValueError: break
        if not clipping_problem(canvas_size,g,item):
            low=factor; break
        hi=factor
    if low is None:
        raise ValueError('Centered subject cannot fit with its requested shadow/edge; enlarge canvas or reduce the explicit effects')
    for _ in range(24):
        mid=(low+hi)/2; item=candidate(mid)
        if clipping_problem(canvas_size,fitted_geometry(canvas_size,image_size,item),item): hi=mid
        else: low=mid
    return candidate(low),True


def add_subject(canvas, img, spec):
    from PIL import Image, ImageDraw, ImageFilter, ImageChops
    W,H=canvas.size; x,y,w,h=fitted_geometry(canvas.size,img.size,spec)
    problem=clipping_problem(canvas.size,(x,y,w,h),spec)
    if problem: raise ValueError(problem)
    if img.size!=(w,h): img=img.resize((w,h),Image.Resampling.LANCZOS)
    radius=integer(spec.get('radius',10),0,200,'subject radius'); r=min(radius,w//2,h//2)
    mask=Image.new('L',(w,h));ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255)
    img.putalpha(ImageChops.multiply(img.getchannel('A'),mask))
    alpha=img.getchannel('A')
    shadow_rgb,layers=shadow_layers(spec,w,h)
    for name,blur,dx,dy,opacity in layers:
        if opacity==0: continue
        m=Image.new('L',(W,H)); m.paste(alpha,(x+dx,y+dy))
        m=m.filter(ImageFilter.GaussianBlur(blur)).point(lambda p:round(p*opacity))
        layer=Image.new('RGBA',(W,H),(*shadow_rgb,0));layer.putalpha(m);canvas.alpha_composite(layer)
    canvas.alpha_composite(img,(x,y))
    edge=edge_params(spec)
    if edge is not None:
        ew,rgba=edge
        # Outline remains outside the screenshot where possible, not over evidence-bearing pixels.
        outline=Image.new('L',(W,H));outline.paste(alpha,(x,y)); expanded=outline.filter(ImageFilter.MaxFilter(2*ew+1)); outline=ImageChops.subtract(expanded,outline).point(lambda p: p*rgba[3]//255)
        layer=Image.new('RGBA',(W,H),(*rgba[:3],0));layer.putalpha(outline);canvas.alpha_composite(layer)
    return (x,y,w,h)


def resolve_layout(scene):
    """Return subject specs without mutating input. Single subject centers on its stage.

    Explicit free layout preserves exact normalized coordinates, including overhang.
    Multi-subject scenes retain independent placement for backwards compatibility.
    """
    subjects=scene['subjects']
    mode=scene.get('layout','centered' if len(subjects)==1 else 'free')
    if mode not in ('centered','free'):
        raise ValueError('layout must be centered or free')
    if mode=='free': return subjects
    if len(subjects)!=1: raise ValueError('centered layout requires exactly one subject; use free for groups')
    stage=scene.get('backdrop',{'style':'transparent'})
    x,y,w,h=(0,0,1,1) if stage.get('style','studio')=='transparent' else rect(stage.get('box',DEFAULT_STAGE),'backdrop box')
    item=subjects[0]
    if not isinstance(item,dict) or 'box' not in item: raise ValueError('Invalid subject')
    _,_,bw,bh=rect(item['box'],'subject box')
    # The box is a size envelope; use at least 4% stage breathing room on every side.
    # Fit the envelope, retaining aspect ratio in the actual image fitting step.
    bw,bh=min(bw,.92*w),min(bh,.92*h)
    return [dict(item,box=[x+(w-bw)/2,y+(h-bh)/2,bw,bh])]


def render(scene, source_root, destination, layout_report=None):
    from PIL import Image
    if not isinstance(scene,dict) or set(scene)-{'version','canvas','backdrop','subjects','layout'} or type(scene.get('version')) is not int or scene.get('version')!=1: raise ValueError('Unknown scene property or version')
    size=scene.get('canvas')
    if not isinstance(size,list) or len(size)!=2: raise ValueError('canvas must be [width,height]')
    W,H=[integer(i,128,4096,'canvas dimension') for i in size]
    if W*H>MAX_PIXELS: raise ValueError('Canvas too large')
    subjects=scene.get('subjects')
    if not isinstance(subjects,list) or not 1<=len(subjects)<=6: raise ValueError('One to six subjects required')
    destination=Path(destination)
    if destination.exists() or destination.is_symlink(): raise FileExistsError('Refusing to overwrite an existing file')
    if destination.suffix.lower()!='.png': raise ValueError('Output must be PNG')
    root=Path(source_root).resolve()
    stage=scene.get('backdrop',{'style':'transparent'})
    canvas=backdrop((W,H),stage)
    stage_box=(0,0,W,H) if stage.get('style','studio')=='transparent' else pixel_box(rect(stage.get('box',DEFAULT_STAGE),'backdrop box'),W,H)
    if layout_report is not None:
        layout_report.update({'layout':scene.get('layout','centered' if len(subjects)==1 else 'free'),
                              'canvas':[W,H],'stage_bounds':list(stage_box),'subjects':[]})
    for item in resolve_layout(scene):
        if not isinstance(item,dict) or not isinstance(item.get('source'),str) or 'box' not in item: raise ValueError('Invalid subject')
        p=Path(item['source']); src=(root/p).resolve()
        if p.is_absolute() or not src.is_relative_to(root): raise ValueError('Source must be local to scene directory')
        image=open_source(src)
        adjusted=False
        if scene.get('layout','centered' if len(subjects)==1 else 'free')=='centered':
            item,adjusted=fit_centered_effects(canvas.size,image.size,item)
        x,y,w,h=add_subject(canvas,image,item)
        if layout_report is not None:
            l,t,r,b=stage_box
            layout_report['subjects'].append({'source':item['source'],'bounds':[x,y,x+w,y+h], 'auto_fit_for_effects':adjusted,
                'stage_margins':{'left':x-l,'top':y-t,'right':r-x-w,'bottom':b-y-h},
                'center_delta':[round(x+w/2-(l+r)/2,2),round(y+h/2-(t+b)/2,2)]})
    destination.parent.mkdir(parents=True,exist_ok=True)
    with destination.open('xb') as f: canvas.save(f,format='PNG',optimize=True)
    return destination


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('scene',type=Path);p.add_argument('destination',type=Path);p.add_argument('--report',action='store_true',help='Print fitted subject geometry and stage margins as JSON');a=p.parse_args()
    try:
        if a.scene.stat().st_size>128_000: raise ValueError('Scene JSON too large')
        report={} if a.report else None
        result=render(json.loads(a.scene.read_text(encoding='utf-8-sig')),a.scene.parent,a.destination,report)
        if report is not None:
            report['output']=str(result)
            print(json.dumps(report,indent=2))
        else: print(result)
    except (OSError,ValueError,TypeError,ImportError) as e: p.exit(2,f'Error: {e}\n')

if __name__=='__main__': main()
