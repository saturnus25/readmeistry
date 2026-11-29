#!/usr/bin/env python3
"""Generate editable starter sketches for README artwork, not finished bespoke designs. Python 3.9+."""
import argparse
import re
from pathlib import Path
from xml.sax.saxutils import escape

STYLES = {
    'soft-editorial': ('#241D38', '#A78BFA', '#FB7185', '#FDE1A8'),
    'precision': ('#101E33', '#22D3EE', '#818CF8', '#E0F2FE'),
    'industrial': ('#24252C', '#F59E0B', '#FB7185', '#FDE68A'),
    'botanical': ('#102F29', '#34D399', '#86EFAC', '#D1FAE5'),
    'security': ('#101A27', '#2DD4BF', '#FBBF24', '#BAE6FD'),
    'studio': ('#20213B', '#818CF8', '#F472B6', '#E0E7FF'),
}

def palette(style, accent=None):
    style = 'soft-editorial' if style == 'candy' else style
    bg, a, b, c = STYLES[style]
    if accent:
        if not re.fullmatch(r'#[0-9a-fA-F]{6}', accent):
            raise ValueError('Accent must be #RRGGBB.')
        a = accent
    return bg, a, b, c

def motif(style, a, b, c):
    if style == 'soft-editorial':
        return f'<g transform="translate(756 116) rotate(-12)"><rect x="-93" y="-79" width="145" height="155" rx="25" fill="{b}"/><rect x="-61" y="-61" width="145" height="155" rx="25" fill="{a}"/><rect x="-32" y="-42" width="112" height="119" rx="18" fill="{c}"/><path d="M-10 -5H55M-10 15H39M-10 35H48" stroke="#241D38" stroke-width="6" stroke-linecap="round"/></g>'
    if style in ('precision','security'):
        return f'<g transform="translate(763 111)" fill="none"><circle r="85" stroke="{a}" stroke-width="2" opacity=".55"/><circle r="64" stroke="{b}" stroke-width="3" stroke-dasharray="5 12"/><circle r="43" stroke="{a}" stroke-width="4"/><path d="M-97 0H97M0 -97V97" stroke="{c}" opacity=".35"/><path d="M-26 0H-10L0 -22L15 22L26 0H43" stroke="{c}" stroke-width="6" stroke-linejoin="round"/></g>'
    if style == 'botanical':
        return f'<g transform="translate(766 105)"><path d="M0 94Q-109 16 -45 -75Q33 -53 0 94" fill="{a}"/><path d="M0 94Q-13 -50 72 -65Q111 31 0 94" fill="{b}"/><path d="M0 94L-45 -49M0 94L65 -42" fill="none" stroke="{c}" stroke-width="4"/></g>'
    return f'<g transform="translate(755 116) rotate(-15)"><rect x="-83" y="-80" width="166" height="160" rx="18" fill="{a}"/><path d="M-83 20L40 -80H83V-15L-35 80H-83Z" fill="{b}"/><rect x="-30" y="-30" width="60" height="60" rx="9" fill="{c}"/></g>'

def artwork(title, style, accent=None):
    # Legacy palette alias kept for compatibility; the name is not a subject.
    style = 'soft-editorial' if style == 'candy' else style
    if not title.strip() or len(title) > 40 or any(ord(x)<32 for x in title):
        raise ValueError('Title must contain 1-40 printable characters; use an abbreviated display name if needed.')
    bg,a,b,c = palette(style, accent)
    t = escape(title)
    # Conservative font size for long titles; the actual accessible H1 stays in Markdown.
    size = min(70, 1000 // max(14, len(title)))
    # Distinct geometry and hierarchy per family. These are deliberately simple
    # editable sketches, not project-specific final artwork.
    signature = motif(style,a,b,c)
    if style == 'precision':
        scene = f'<path d="M0 235H960" stroke="{a}" opacity=".55"/><path d="M40 43H200M40 55H125" stroke="{a}" stroke-width="2"/><path d="M40 198H505" stroke="{b}" stroke-dasharray="3 12" stroke-width="3"/>{signature}'
        tx,ty,anchor=42,139,'start'
    elif style == 'industrial':
        scene = f'<path d="M0 0H330L80 260H0Z" fill="{a}" opacity=".23"/><path d="M530 260L810 0H960V260Z" fill="{b}" opacity=".33"/><path d="M55 194H420" stroke="{c}" stroke-width="6" stroke-dasharray="42 12"/>{signature}'
        tx,ty,anchor=55,136,'start'
    elif style == 'botanical':
        scene = f'<path d="M0 185Q180 80 360 180T720 180T960 155V260H0Z" fill="{a}" opacity=".2"/><path d="M0 215Q200 130 450 216T960 170V260H0Z" fill="{b}" opacity=".25"/><g transform="translate(-520 0)">{signature}</g>'
        tx,ty,anchor=560,146,'middle'
    elif style == 'security':
        scene = f'<path d="M470 0H960V260H570Z" fill="{a}" opacity=".11"/><g transform="translate(-500 0)">{signature}</g><path d="M405 55V205M435 80V180" stroke="{a}" opacity=".4"/>'
        tx,ty,anchor=690,140,'middle'
    elif style == 'studio':
        scene = f'<path d="M0 0H960V45Q740 145 560 60T0 75Z" fill="{b}" opacity=".38"/><path d="M0 260H960V190Q750 115 520 230T0 190Z" fill="{a}" opacity=".26"/><path d="M345 168H615" stroke="{c}" opacity=".55" stroke-width="3"/>'
        tx,ty,anchor=480,139,'middle'
    else:
        scene = f'<path d="M0 237H960V260H0Z" fill="url(#g)"/><circle cx="610" cy="40" r="5" fill="{c}"/><circle cx="900" cy="189" r="7" fill="{b}"/>{signature}<path d="M55 60H100" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path d="M55 175H290" stroke="url(#g)" stroke-width="7" stroke-linecap="round"/>'
        tx,ty,anchor=52,144,'start'
    # Conservative title width for each layout, especially the centered side panels.
    available = {'precision': 520, 'industrial': 530, 'botanical': 480, 'security': 490, 'studio': 840, 'soft-editorial': 520}[style]
    size = min(size, max(12, available // len(title)))
    hero = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260" role="img" aria-label="{escape(title, {'"':'&quot;'})}">
<defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<rect width="960" height="260" rx="25" fill="{bg}"/>
{scene}
<text x="{tx}" y="{ty}" text-anchor="{anchor}" font-family="Arial, sans-serif" font-size="{size}" font-weight="700" fill="#FFFFFF">{t}</text>
</svg>'''
    # A separate visual moment; deliberately no factual claims or fake metrics.
    ribbon = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="76" viewBox="0 0 960 76" aria-hidden="true"><defs><linearGradient id="r"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect x="0" y="32" width="960" height="12" rx="6" fill="url(#r)"/><rect x="440" y="12" width="80" height="52" rx="17" fill="{bg}"/><path d="M480 21L486 32L499 38L486 44L480 55L474 44L461 38L474 32Z" fill="{c}"/></svg>'''
    return {'hero.svg': hero, 'ribbon.svg': ribbon}

def write_art(directory, title, style, accent=None):
    directory = Path(directory)
    art = artwork(title, style, accent)
    if any((directory / name).exists() or (directory / name).is_symlink() for name in art):
        raise FileExistsError('Refusing to overwrite an existing asset; choose a fresh directory.')
    directory.mkdir(parents=True, exist_ok=True)
    for name, value in art.items():
        with (directory / name).open('x', encoding='utf-8') as file:
            file.write(value + '\n')
    return list(art)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--title', required=True)
    p.add_argument('--style', choices=(*STYLES, 'candy'), required=True, help='Starting sketch; candy is a deprecated alias of soft-editorial.')
    p.add_argument('--accent')
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    try:
        for name in write_art(args.out, args.title, args.style, args.accent):
            print(args.out / name)
    except (OSError, ValueError) as e:
        p.exit(2, f'Error: {e}\n')

if __name__ == '__main__':
    main()
