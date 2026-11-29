#!/usr/bin/env python3
"""Offline visual evidence checks. No aesthetic score, emoji quota or renderer."""
import argparse
import hashlib
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html import unescape
try:
    from .check_readme import scan, image_uses, has_native_content, fenced_blocks
    from .asset_lab import read_svg, local_name
except ImportError:
    from check_readme import scan, image_uses, has_native_content, fenced_blocks
    from asset_lab import read_svg, local_name

PROFILES = ('showcase', 'expressive', 'restrained', 'documentation-only')
RASTER = {'.png', '.jpg', '.jpeg', '.webp', '.gif'}


def auxiliary_asset(asset):
    """Filename heuristic; cannot identify every decorative asset."""
    tokens = set(re.split(r'[^a-z0-9]+', asset.stem.lower()))
    return bool(tokens & {'badge', 'badges', 'ribbon', 'divider', 'separator', 'spacer', 'rule'})


def raster_dimensions(path):
    """Read bounded common image headers without requiring Pillow."""
    with path.open('rb') as f:
        h = f.read(32)
        if h.startswith(b'\x89PNG\r\n\x1a\n') and h[12:16] == b'IHDR' and len(h) >= 24:
            return struct.unpack('>II', h[16:24])
        if h[:6] in (b'GIF87a', b'GIF89a') and len(h) >= 10:
            return struct.unpack('<HH', h[6:10])
        if h[:4] == b'RIFF' and h[8:12] == b'WEBP':
            if h[12:16] == b'VP8X' and len(h) >= 30:
                return (1 + int.from_bytes(h[24:27], 'little'), 1 + int.from_bytes(h[27:30], 'little'))
            if h[12:16] == b'VP8L' and len(h) >= 25 and h[20] == 0x2f:
                bits = int.from_bytes(h[21:25], 'little')
                return ((bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1)
            if h[12:16] == b'VP8 ' and h[23:26] == b'\x9d\x01\x2a' and len(h) >= 30:
                w, height = struct.unpack('<HH', h[26:30])
                return w & 0x3fff, height & 0x3fff
        if h.startswith(b'\xff\xd8'):
            f.seek(2)
            # Skip bounded JPEG metadata segments up to the start-of-frame marker.
            while f.tell() < min(path.stat().st_size, 8_000_000):
                if f.read(1) != b'\xff': break
                marker = f.read(1)
                while marker == b'\xff': marker = f.read(1)
                if not marker or marker in (b'\xda', b'\xd9'): break
                if marker == b'\x01' or 0xd0 <= marker[0] <= 0xd7: continue
                raw = f.read(2)
                if len(raw) != 2: break
                length = int.from_bytes(raw, 'big')
                if length < 2: break
                if marker[0] in (0xc0, 0xc1, 0xc2, 0xc3, 0xc5, 0xc6, 0xc7, 0xc9, 0xca, 0xcb, 0xcd, 0xce, 0xcf):
                    frame = f.read(5)
                    if len(frame) == 5:
                        height, width = struct.unpack('>HH', frame[1:]); return width, height
                    break
                f.seek(length - 2, 1)
    raise ValueError('Unreadable or unsupported raster header')


def art_dimensions(path):
    if path.suffix.lower() == '.svg':
        root = read_svg(path)
        # A definition-only or empty SVG is not an artwork. This does not prove
        # that a graphical node is visible; a rendered inspection is still needed.
        def visible_graphic(node):
            tag = local_name(node.tag)
            if tag in {'defs', 'clipPath', 'mask', 'symbol', 'pattern', 'filter', 'metadata', 'title', 'desc'}:
                return False
            if node.get('display') == 'none' or node.get('visibility') == 'hidden' or node.get('opacity') == '0':
                return False
            if tag in {'path', 'rect', 'circle', 'ellipse', 'line', 'polygon', 'polyline', 'text', 'image', 'use'}:
                return True
            return any(visible_graphic(c) for c in node)
        if not visible_graphic(root):
            raise ValueError('SVG contains no visible graphical elements')
        vb = root.get('viewBox')
        if vb:
            _, _, w, h = map(float, re.split(r'[\s,]+', vb.strip()))
        else:
            w, h = (float(re.sub(r'px$', '', root.get(k, '0'))) for k in ('width', 'height'))
        if not all(math.isfinite(x) and x > 0 for x in (w, h)):
            raise ValueError('SVG has invalid dimensions')
        return w, h
    size = raster_dimensions(path)
    # Optional actual decode verification, while retaining the stdlib-only floor.
    try:
        from PIL import Image
    except ImportError:
        return size
    with Image.open(path) as image:
        if image.size != size: raise ValueError('Image header disagrees with decoder')
        image.verify()
    return size


def has_diagram(raw):
    # A closed nonempty Mermaid fence is structural evidence, not proof it renders.
    return any(language == 'mermaid' and any(c.isalnum() for c in body) for language, body in fenced_blocks(raw))


def inspect(path, profile='showcase'):
    if profile not in PROFILES: raise ValueError('Unknown profile')
    path = Path(path).resolve()
    raw = path.read_text(encoding='utf-8-sig')
    lines, headings, _ = scan(raw)
    h2 = [n for n, level, _ in headings if level == 2]
    cutoff = h2[0] if h2 else 35
    errors, images = [], []
    if not has_native_content(lines, headings, raw):
        errors.append('Missing meaningful native content: headings and images alone are not documentation.')
    for n, alt, target, syntax in image_uses(lines):
        if not target:
            errors.append(f'Line {n}: empty or unresolved image source.')
            continue
        informative = bool(alt and unescape(alt).strip())
        if not informative and syntax != 'HTML decorative':
            errors.append(f'Line {n}: image has missing or empty alt text.')
        try: u = urlsplit(unescape(target.strip('<>')))
        except ValueError: continue
        if u.scheme or u.netloc or not u.path: continue
        asset = (path.parent / unquote(u.path)).resolve()
        if not asset.is_file() or asset.suffix.lower() not in RASTER | {'.svg'}:
            continue
        if auxiliary_asset(asset) or not informative:
            continue
        try:
            w, h = art_dimensions(asset)
            if min(w, h) < 16 or w*h < 1024:
                # Small legitimate pictograms remain allowed, but cannot satisfy
                # Showcase focal art.
                continue
        except (OSError, ValueError, ET.ParseError, OverflowError, SyntaxError) as e:
            errors.append(f'Line {n}: {asset.name}: {e}.')
            continue
        # Same bytes under different filenames are not distinct visual moments.
        digest = hashlib.sha256()
        with asset.open('rb') as stream:
            for block in iter(lambda: stream.read(65536), b''):
                digest.update(block)
        images.append((n, digest.hexdigest()))
    if profile == 'showcase':
        hero = {a for n, a in images if n < cutoff}
        body = {a for n, a in images if n > cutoff} - hero
        if not hero:
            errors.append('Missing opening artwork: embed a usable local hero before the first H2.')
        if not body and not has_diagram(raw):
            errors.append('Missing distinct body artwork: embed a different meaningful local image or a nonempty Mermaid diagram; decorative assets alone do not count.')
    # Expressive/restrained/documentation-only can use native visual hierarchy,
    # short content or existing assets; their acceptance requires human review.
    return list(dict.fromkeys(errors))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('readme', type=Path)
    p.add_argument('--profile', choices=PROFILES, default='showcase')
    p.add_argument('--manual-composition', action='store_true', help='Deprecated compatibility flag; icon quotas no longer exist.')
    args = p.parse_args(argv)
    try:
        errors = inspect(args.readme, args.profile)
    except (OSError, ValueError) as e:
        p.exit(2, f'Error: {e}\n')
    if args.manual_composition:
        print('Compatibility flag: icon quotas have been removed; manual review is still required.')
    for error in errors: print('FAIL:', error)
    print(f'{len(errors)} structural visual finding(s). Profile: {args.profile}. A pass does not prove beauty, contrast, content quality or actual GitHub rendering.')
    return int(bool(errors))

if __name__ == '__main__':
    sys.exit(main())
