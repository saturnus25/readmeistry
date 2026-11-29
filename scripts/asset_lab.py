#!/usr/bin/env python3
"""Local SVG packaging and asset inspection. Heuristics, not a sanitizer or renderer."""
import argparse
import base64
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

SVG = 'http://www.w3.org/2000/svg'
XLINK = 'http://www.w3.org/1999/xlink'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XLINK)
MAX_SVG = 12_000_000
MAX_RASTER = 8_000_000
RASTER = {'.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp'}
BLOCKED = {'script','foreignobject','iframe','object','embed','style','a','animate','animatemotion','animatetransform','set','discard','audio','video'}
URL = re.compile(r'url\s*\(\s*[\'\"]?([^\)\'\"]+)[\'\"]?\s*\)', re.I)

def local_name(s):
    return s.rsplit('}',1)[-1]

def read_svg(path):
    path = Path(path)
    if path.stat().st_size > MAX_SVG:
        raise ValueError('SVG exceeds local tool size limit')
    raw = path.read_bytes()
    # UTF-8 only; forbid entity definitions, external stylesheet PIs and DTDs.
    raw.decode('utf-8-sig')
    if re.search(rb'<!\s*(?:DOCTYPE|ENTITY)|<\?xml-stylesheet',raw,re.I):
        raise ValueError('DTD, entity declarations and external stylesheets are not supported')
    root = ET.fromstring(raw)
    if root.tag != f'{{{SVG}}}svg':
        raise ValueError('Expected an SVG document with the SVG namespace')
    return root

def raster_uri(path):
    from PIL import Image
    path = Path(path)
    if path.suffix.lower() not in RASTER or path.stat().st_size > MAX_RASTER:
        raise ValueError('Use a bounded local PNG, JPEG or WebP')
    raw = path.read_bytes()
    from io import BytesIO
    with Image.open(BytesIO(raw)) as im:
        if im.width * im.height > 32_000_000 or getattr(im,'is_animated',False):
            raise ValueError('Raster must be static and at most 32 megapixels')
        if Image.MIME.get(im.format) != RASTER[path.suffix.lower()]:
            raise ValueError('Raster file extension and format disagree')
        im.verify()
    return 'data:'+RASTER[path.suffix.lower()]+';base64,'+base64.b64encode(raw).decode('ascii')

def inspect_svg(root, source_root=None):
    """Return issues; optionally embed image hrefs local to the source directory."""
    problems = []
    ids = set()
    refs = []
    for node in root.iter():
        tag = local_name(node.tag).lower()
        if tag in BLOCKED or not node.tag.startswith('{'+SVG+'}'):
            problems.append(f'Unsupported active or foreign element: {tag}')
        ident = node.get('id')
        if ident:
            if ident in ids: problems.append(f'Duplicate SVG id: {ident}')
            ids.add(ident)
        for k,v in list(node.attrib.items()):
            key = local_name(k).lower()
            if key.startswith('on') or key == 'style' or k == '{http://www.w3.org/XML/1998/namespace}base':
                problems.append(f'Unsupported attribute: {key}')
            if key in {'href','src'}:
                if v.startswith('#'):
                    refs.append(v[1:]); continue
                if tag == 'image' and re.fullmatch(r'data:image/(?:png|jpeg|webp);base64,[A-Za-z0-9+/=]+',v):
                    # Passive raster URI only. Check format and decode in pack/audit.
                    from io import BytesIO
                    from PIL import Image
                    try:
                        mime, data = v.split(';base64,',1)
                        raw = base64.b64decode(data,validate=True)
                        if len(raw)>MAX_RASTER: raise ValueError('embedded image too large')
                        with Image.open(BytesIO(raw)) as im:
                            if (Image.MIME.get(im.format) != mime[5:] or im.width*im.height>32_000_000 or getattr(im,'is_animated',False)):
                                raise ValueError('invalid embedded raster format or size')
                            im.verify()
                    except Exception as e: problems.append(f'Invalid raster URI: {type(e).__name__}')
                    continue
                if tag == 'image' and source_root is not None:
                    try:
                        u=urlsplit(v)
                        root_dir=Path(source_root).resolve()
                        if u.scheme or u.netloc or u.query or u.fragment or not u.path:
                            raise ValueError('Not a simple local image path')
                        p=Path(unquote(u.path)); src=(root_dir/p).resolve()
                        if p.is_absolute() or not src.is_relative_to(root_dir): raise ValueError('Image path escapes source directory')
                        node.set(k,raster_uri(src)); continue
                    except (OSError,ValueError,ImportError) as e:
                        problems.append(f'Cannot embed image: {e}'); continue
                problems.append('External or unresolved href; use local fragment or embedded raster')
            for match in URL.finditer(v):
                target=match.group(1).strip()
                if target.startswith('#'): refs.append(target[1:])
                else: problems.append('External url() reference')
    for ref in sorted(set(refs)-ids): problems.append(f'Missing SVG fragment: #{ref}')
    if 'viewBox' not in root.attrib: problems.append('Missing viewBox; review responsive scaling')
    return problems

def pack(source,dest):
    source,dest=Path(source),Path(dest)
    if dest.suffix.lower()!='.svg': raise ValueError('Destination must be SVG')
    root=read_svg(source)
    errors=inspect_svg(root,source.parent)
    if errors: raise ValueError('; '.join(errors))
    content=ET.tostring(root,encoding='utf-8',xml_declaration=True)
    if len(content)>MAX_SVG: raise ValueError('Packed SVG is too large')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with dest.open('xb') as f: f.write(content)
    return dest

def audit(path):
    path=Path(path)
    out={'file':str(path),'bytes':path.stat().st_size,'issues':[],'notes':[]}
    if path.suffix.lower()=='.svg':
        root=read_svg(path);out['viewBox']=root.get('viewBox');out['issues']=inspect_svg(root)
    else:
        from PIL import Image
        with Image.open(path) as im:
            out.update(width=im.width,height=im.height,format=im.format,frames=getattr(im,'n_frames',1))
            if im.width*im.height>32_000_000: out['issues'].append('Large raster; check bounds');return out
            if path.suffix.lower() in RASTER and Image.MIME.get(im.format)!=RASTER[path.suffix.lower()]: out['issues'].append('File extension differs from image format')
            if out['frames']>1: out['notes'].append('Animated: inspect timing, flash risk, fallback and final frame manually')
            if 'A' in im.getbands() or 'transparency' in im.info:
                alpha=im.convert('RGBA').getchannel('A');out['alpha_bounds']=alpha.getbbox()
                if alpha.getextrema()[0]<255 and any(x==y for x,y in zip(alpha.getbbox() or (0,0,0,0),(0,0,im.width,im.height))):
                    out['notes'].append('Transparency touches canvas bounds; inspect exterior shadow clipping if applicable')
            im.verify() if 'alpha_bounds' not in out else im.load()
    if out['bytes']>1_000_000: out['notes'].append('Over 1 MB; evaluate image budget and mobile download')
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True)
    q=sub.add_parser('pack');q.add_argument('source');q.add_argument('destination')
    q=sub.add_parser('audit');q.add_argument('files',nargs='+')
    a=p.parse_args()
    try:
        if a.cmd=='pack': print(pack(a.source,a.destination));return
        results=[audit(x) for x in a.files];print(json.dumps(results,indent=2,ensure_ascii=False))
        if any(x['issues'] for x in results): sys.exit(1)
    except (OSError,ValueError,ET.ParseError,ImportError) as e: p.exit(2,f'Error: {e}\n')

if __name__=='__main__': main()
