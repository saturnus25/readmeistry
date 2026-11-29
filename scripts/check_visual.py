#!/usr/bin/env python3
"""Fail on missing visual deliverables. Structural proxy, not an aesthetic score."""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from html import unescape
from bisect import bisect_right
try:
    from .check_readme import scan
except ImportError:
    from check_readme import scan

# Approximation: common rendered emoji and GitHub shortcode syntax, plus a small
# separate set of typographic symbols. No attempt to validate every shortcode.
EMOJI = r'(?:[\U0001f300-\U0001faff\u2600-\u26ff\u2700-\u27bf]|:[a-z0-9_+-]{2,40}:)'
SYMBOL = r'[✦✧◆◇●◉▸►→✓★☆➜]'
MARK = re.compile(r'^\s*(?:\*\*|__)?(' + SYMBOL + '|' + EMOJI + r')(?:\ufe0f|\ufe0e)?')
EMOJI_MARK = re.compile(EMOJI)
BODY_ITEM = re.compile(r'^\s*(?:\|\s*|[-*+]\s+|\d+[.)]\s+)(?:\[[ xX]\]\s+)?')

def leading_mark(text):
    m = MARK.match(text)
    return m.group(1) if m else None


def auxiliary_asset(asset):
    """Filename heuristic only: badges and separators do not fulfill focal art.
    A meaningful illustration with an ambiguous name needs manual review.
    """
    tokens = set(re.split(r'[^a-z0-9]+', asset.stem.lower()))
    return bool(tokens & {'badge', 'badges', 'ribbon', 'divider', 'separator', 'spacer', 'rule'})


def inspect(path):
    path = Path(path).resolve()
    raw = path.read_text(encoding='utf-8-sig')
    lines, headings, _ = scan(raw)
    h2 = [n for n, level, _ in headings if level == 2]
    cutoff = h2[0] if h2 else 35
    # Resolve reference definitions before looking for actual image uses. A definition
    # alone is not embedded artwork. Remove inline code before inspecting source.
    visible = [(n,re.sub(r'(`+)(.*?)\1','',line)) for n,line in lines]
    refs = {}
    for n,line in visible:
        m = re.match(r'^ {0,3}\[([^]]+)\]:\s*(<[^>]+>|\S+)',line)
        if m: refs[' '.join(m[1].casefold().split())] = m[2]
    images = []
    def add(n,target):
        try: u=urlsplit(unescape(target.strip('<>')))
        except ValueError: return
        if u.scheme or u.netloc or not u.path: return
        asset=(path.parent/unquote(u.path)).resolve()
        if asset.is_file() and asset.suffix.lower() in {'.svg','.png','.jpg','.jpeg','.webp','.gif'}:
            images.append((n,asset))
    for n,line in visible:
        for target in re.findall(r'!\[[^]]*\]\(\s*(<[^>]+>|[^\s)]+)',line): add(n,target)
        for alt,label in re.findall(r'!\[([^]]*)\]\[([^]]*)\]',line):
            target=refs.get(' '.join((label or alt).casefold().split()))
            if target: add(n,target)
    # Multi-line HTML img tags, including picture fallbacks. Treat source variants
    # as variants, not independent art. A source without img is not a fallback.
    starts=[]; parts=[]; offset=0
    for n,line in visible:
        starts.append(offset); parts.append(line+'\n'); offset+=len(line)+1
    markup=''.join(parts)
    for m in re.finditer(r'<img\b[^>]*>',markup,re.I):
        src=re.search(r"""\bsrc\s*=\s*["']([^"']+)["']""",m[0],re.I)
        if src: add(visible[bisect_right(starts,m.start())-1][0],src[1])
    hero = {a for n, a in images if n < cutoff and not auxiliary_asset(a)}
    body = {a for n, a in images if n > cutoff} - hero
    errors = []
    if not hero:
        errors.append('Missing opening artwork: embed a real local hero before the first H2.')
    if not body and not re.search(r'^ {0,3}(`{3,}|~{3,})mermaid\s*$', raw, re.M):
        errors.append('Missing distinct body artwork: embed a different real local image or a Mermaid diagram.')
    body_marks = set()
    for n, line in visible:
        if n <= cutoff:
            continue
        item = BODY_ITEM.match(line)
        if not item:
            continue
        content = line[item.end():]
        mark = leading_mark(content)
        if mark and re.search(r'[a-zA-Z0-9\u00c0-\u024f]', MARK.sub('', content, count=1)):
            body_marks.add(mark)
    # Different visual techniques may coexist; no forced emoji quota.
    pictograms = {a for n,a in images if n > cutoff and ('icon' in a.stem.lower() or 'pictogram' in a.stem.lower())}
    # Headings alone are insufficient. Inline pictograms or meaningful icons in
    # the body are alternatives. An explicit no-emoji profile is reviewed manually.
    if len(body_marks) < 2 and len(pictograms) < 2:
        errors.append('Body is too visually flat: add distinct icon-led items or custom pictograms; assess alternate visual composition manually.')
    if body and all(auxiliary_asset(a) for a in body) and not re.search(r'^ {0,3}(`{3,}|~{3,})mermaid\s*$',raw,re.M):
        errors.append('Body artwork appears decorative only: add a meaningful explanatory graphic or screenshot.')
    return errors

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('readme', type=Path)
    p.add_argument('--manual-composition', action='store_true', help='Use only for an alternate composition already reviewed; suppress icon proxy, not missing artwork.')
    args = p.parse_args()
    try:
        errors = inspect(args.readme)
    except (OSError, ValueError) as e:
        p.exit(2, f'Error: {e}\n')
    if args.manual_composition:
        errors = [e for e in errors if not e.startswith("Body is too visually flat")]
        print("Manual composition review required; icon proxy suppressed.")
    for error in errors:
        print('FAIL:', error)
    print(f'{len(errors)} structural visual finding(s). A pass does not prove beauty, color, accessibility or actual GitHub rendering.')
    return int(bool(errors))

if __name__ == '__main__':
    sys.exit(main())
