#!/usr/bin/env python3
"""Generate original, self-contained decorative README artwork. Python 3.9+."""
import argparse
import re
from pathlib import Path
from xml.sax.saxutils import escape

STYLES = {
    'candy': ('#241D38', '#A78BFA', '#FB7185', '#FDE1A8'),
    'precision': ('#101E33', '#22D3EE', '#818CF8', '#E0F2FE'),
    'industrial': ('#24252C', '#F59E0B', '#FB7185', '#FDE68A'),
    'botanical': ('#102F29', '#34D399', '#86EFAC', '#D1FAE5'),
    'security': ('#101A27', '#2DD4BF', '#FBBF24', '#BAE6FD'),
    'studio': ('#20213B', '#818CF8', '#F472B6', '#E0E7FF'),
}

def palette(style, accent=None):
    bg, a, b, c = STYLES[style]
    if accent:
        if not re.fullmatch(r'#[0-9a-fA-F]{6}', accent):
            raise ValueError('Accent must be #RRGGBB.')
        a = accent
    return bg, a, b, c

def motif(style, a, b, c):
    if style == 'candy':
        return f'<g transform="translate(756 116) rotate(-12)"><rect x="-93" y="-79" width="145" height="155" rx="25" fill="{b}"/><rect x="-61" y="-61" width="145" height="155" rx="25" fill="{a}"/><rect x="-32" y="-42" width="112" height="119" rx="18" fill="{c}"/><path d="M-10 -5H55M-10 15H39M-10 35H48" stroke="#241D38" stroke-width="6" stroke-linecap="round"/></g>'
    if style in ('precision','security'):
        return f'<g transform="translate(763 111)" fill="none"><circle r="85" stroke="{a}" stroke-width="2" opacity=".55"/><circle r="64" stroke="{b}" stroke-width="3" stroke-dasharray="5 12"/><circle r="43" stroke="{a}" stroke-width="4"/><path d="M-97 0H97M0 -97V97" stroke="{c}" opacity=".35"/><path d="M-26 0H-10L0 -22L15 22L26 0H43" stroke="{c}" stroke-width="6" stroke-linejoin="round"/></g>'
    if style == 'botanical':
        return f'<g transform="translate(766 105)"><path d="M0 94Q-109 16 -45 -75Q33 -53 0 94" fill="{a}"/><path d="M0 94Q-13 -50 72 -65Q111 31 0 94" fill="{b}"/><path d="M0 94L-45 -49M0 94L65 -42" fill="none" stroke="{c}" stroke-width="4"/></g>'
    return f'<g transform="translate(755 116) rotate(-15)"><rect x="-83" y="-80" width="166" height="160" rx="18" fill="{a}"/><path d="M-83 20L40 -80H83V-15L-35 80H-83Z" fill="{b}"/><rect x="-30" y="-30" width="60" height="60" rx="9" fill="{c}"/></g>'

def artwork(title, style, accent=None):
    if not title.strip() or len(title) > 40 or any(ord(x)<32 for x in title):
        raise ValueError('Title must contain 1-40 printable characters; use an abbreviated display name if needed.')
    bg,a,b,c = palette(style, accent)
    t = escape(title)
    # Conservative font size for long titles; the actual accessible H1 stays in Markdown.
    size = min(70, 1000 // max(14, len(title)))
    hero = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="260" viewBox="0 0 960 260" role="img" aria-label="{escape(title, {'"':'&quot;'})}">
<defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<rect width="960" height="260" rx="25" fill="{bg}"/><rect x="12" y="12" width="936" height="236" rx="18" fill="none" stroke="{a}" opacity=".35"/>
<path d="M0 237H960V260H0Z" fill="url(#g)"/><circle cx="610" cy="40" r="5" fill="{c}"/><circle cx="900" cy="189" r="7" fill="{b}"/>
{motif(style,a,b,c)}
<path d="M55 60H100" stroke="{c}" stroke-width="5" stroke-linecap="round"/><text x="52" y="144" font-family="Arial, sans-serif" font-size="{size}" font-weight="700" fill="#FFFFFF">{t}</text><path d="M55 175H290" stroke="url(#g)" stroke-width="7" stroke-linecap="round"/>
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
    p.add_argument('--style', choices=STYLES, required=True)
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
