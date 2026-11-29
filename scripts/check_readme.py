#!/usr/bin/env python3
"""Offline, read-only README heuristics. Python 3.9+. No third-party dependencies."""
import argparse
import json
import re
import sys
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


def slug(text):
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'!?(?:\[([^]]+)\])\([^)]*\)', r'\1', text)
    text = unescape(text).lower().strip()
    return ''.join(c for c in text if c.isalnum() or c in '-_ ').replace(' ', '-')


def scan(text):
    """Return visible source lines, headings, and fence problems (not a GFM parser)."""
    lines, headings, errors = [], [], []
    fence = None
    comment = False
    image_tag = False
    html_depth = 0
    for n, line in enumerate(text.splitlines(), 1):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if match and not comment:
            marks, tail = match.groups()
            if fence is None and (marks[0] != '`' or '`' not in tail):
                fence = (marks[0], len(marks), n)
                continue
            if fence and marks[0] == fence[0] and len(marks) >= fence[1] and not tail.strip():
                fence = None
                continue
        if fence:
            continue
        # Preserve indented HTML image/source tags in common <picture> blocks.
        if line.startswith(('    ', '\t')) and not image_tag and html_depth == 0:
            continue
        visible = ''
        rest = line
        while rest:
            if comment:
                before, sep, rest = rest.partition('-->')
                if not sep:
                    break
                comment = False
            else:
                before, sep, rest = rest.partition('<!--')
                visible += before
                if not sep:
                    break
                comment = True
        for tag in re.finditer(r'<(/?)(?:picture|p|div|table|details|figure|a|h[1-6])\b[^>]*>', visible, re.I):
            html_depth = max(0, html_depth + (-1 if tag[1] else 1))
        if image_tag and '>' in visible:
            image_tag = False
        if re.search(r'<(?:img|source)\b[^>]*$', visible, re.I):
            image_tag = True
        h = re.match(r'^ {0,3}(#{1,6})[ \t]+(.+?)\s*#*\s*$', visible)
        if h:
            headings.append((n, len(h[1]), h[2]))
        else:
            for m in re.finditer(r'<h([1-6])(?:\s[^>]*)?>(.*?)</h\1>', visible, re.I):
                headings.append((n, int(m[1]), m[2]))
            if re.fullmatch(r' {0,3}(=+|-+)\s*', visible) and lines:
                prev_n, prev = lines[-1]
                if prev_n == n - 1 and prev.strip() and not re.match(r'\s*(#|[-*+]>?\s|>|<|\|)', prev):
                    headings.append((prev_n, 1 if '=' in visible else 2, prev.strip()))
        lines.append((n, visible))
    if fence:
        errors.append(('ERROR', fence[2], 'Unclosed fenced code block.'))
    return lines, headings, errors


def anchors(lines, headings):
    result, counts = set(), Counter()
    for _, _, title in headings:
        base = slug(title)
        if not base:
            continue
        candidate = base
        while candidate in result:
            counts[base] += 1
            candidate = f'{base}-{counts[base]}'
        result.add(candidate)
    for _, line in lines:
        result.update(re.findall(r'''<(?:a|h[1-6])\b[^>]*\b(?:name|id)\s*=\s*["']([^"']+)["']''', line, re.I))
    return result



def visible_source(lines):
    """Remove simple inline code and retain original source line numbers."""
    return [(n, re.sub(r'(`+)(.*?)\1', '', line)) for n, line in lines]


def image_uses(lines):
    """Yield (line, alt or None, target or None, syntax) for common GFM images.

    This is deliberately not a full Markdown parser. Reference definitions alone
    are not image uses; inline code and fenced blocks have already been excluded.
    """
    visible = visible_source(lines)
    refs = {}
    def key(label):
        return ' '.join(label.casefold().split())
    for n, line in visible:
        m = re.match(r'^ {0,3}\[([^]]+)\]:\s*(<[^>]+>|\S+)', line)
        if m:
            refs.setdefault(key(m[1]), m[2])
    for n, line in visible:
        for m in re.finditer(r'(?<!\\)!\[([^]\n]*)\](?:\(\s*(<[^>]*>|[^\s)]*)[^)]*\)|\[([^]\n]*)\])?', line):
            alt, target, label = m.groups()
            if target is not None:
                yield n, alt, target, 'Markdown'
            elif label is not None:
                yield n, alt, refs.get(key(label or alt)), 'Markdown reference'
            elif key(alt) in refs:
                yield n, alt, refs[key(alt)], 'Markdown reference'
    markup = '\n'.join(line for _, line in visible)
    class Images(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.items = []
        def handle_starttag(self, tag, attrs):
            if tag.lower() != 'img':
                return
            row = self.getpos()[0] - 1
            if row < len(visible):
                values = dict(attrs)
                decorative = values.get('role') in ('presentation', 'none') or values.get('aria-hidden') == 'true'
                self.items.append((visible[row][0], values.get('alt'), values.get('src'), 'HTML decorative' if decorative else 'HTML'))
    parser = Images()
    parser.feed(markup)
    yield from parser.items


def fenced_blocks(raw):
    """Yield closed fenced blocks; ignore HTML comments and nested fences."""
    fence = None
    body = []
    comment = False
    for line in raw.splitlines():
        if fence is not None:
            m = re.match(r'^ {0,3}(`{3,}|~{3,})\s*$', line)
            if m and m[1][0] == fence[0] and len(m[1]) >= fence[1]:
                yield fence[2], '\n'.join(body)
                fence, body = None, []
            else:
                body.append(line)
            continue
        # A comment can contain illustrative Markdown; do not count it.
        if comment:
            if '-->' not in line: continue
            line = line.split('-->', 1)[1]
            comment = False
        if '<!--' in line:
            line, rest = line.split('<!--', 1)
            comment = '-->' not in rest
        m = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if m and (m[1][0] != '`' or '`' not in m[2]):
            info = m[2].strip().split()
            fence = (m[1][0], len(m[1]), info[0].lower() if info else '')


def has_native_content(lines, headings, raw=''):
    """Reject image-only/heading-only stubs, not short but useful READMEs.

    A native action link or prose is sufficient; a heading or image alt alone
    is not. Fenced commands are handled separately by the caller if relevant.
    """
    heading_lines = {n for n, _, _ in headings}
    # Strip multiline HTML tags before testing content; attributes are not prose.
    source = '\n'.join(line if n not in heading_lines and not re.match(r'^ {0,3}\[[^]]+\]:', line) else '' for n, line in lines)
    source = re.sub(r'<[^>]+>', '', source)
    source = re.sub(r'!\[[^]]*\](?:\([^)]*\)|\[[^]]*\])?', '', source)
    source = re.sub(r'\[([^]]*)\]\([^)]*\)', r'\1', source)
    if any(c.isalnum() for c in unescape(source)):
        return True
    # A useful native code example may be the entire README of a tiny project.
    # Do not count Mermaid or HTML comments as prose/commands.
    for language, body in fenced_blocks(raw):
        if language != 'mermaid' and any(c.isalnum() for c in body):
            return True
    return False


def check(path):
    path = Path(path).resolve()
    raw = path.read_text(encoding='utf-8-sig')
    lines, headings, issues = scan(raw)
    own_anchors = anchors(lines, headings)
    h1 = sum(level == 1 for _, level, _ in headings)
    if h1 != 1:
        issues.append(('WARN', 1, f'Expected one H1, found {h1}; complex markup may be missed.'))
    for a, b in zip(headings, headings[1:]):
        if b[1] > a[1] + 1:
            issues.append(('WARN', b[0], 'Heading level jumps; check hierarchy.'))
    uses = list(image_uses(lines))
    if uses and not has_native_content(lines, headings, raw):
        issues.append(('ERROR', 1, 'Image-only README: add meaningful native text or actionable instructions.'))
    for n, alt, target, syntax in uses:
        if alt is None:
            issues.append(('WARN', n, f'{syntax} image without alt attribute.'))
        elif not unescape(alt).strip() and syntax != 'HTML decorative':
            issues.append(('WARN', n, f'{syntax} image has empty alt text; use descriptive alt for informative images, or confirm it is purely decorative.'))
        if not target or not unescape(target.strip('<> ')).strip():
            issues.append(('ERROR', n, f'{syntax} image has an empty or unresolved source.'))
    for n, original in lines:
        # Strip simple code spans. Complex nested syntax remains outside our scope.
        line = re.sub(r'(`+)(.*?)\1', '', original)
        if re.search(r'\b(?:YOUR_PROJECT|PROJECT_NAME|VERIFIED_[A-Z_]+|github_username|repo_name|ENTER YOUR API)\b|\b(?i:TODO|FIXME)\s*:', line):
            issues.append(('WARN', n, 'Possible template residue.'))
        if '\u2014' in line:
            issues.append(('WARN', n, 'Em dash in prose; review project style.'))
        if re.search(r'\b(?:cutting-edge|game-changer|unlock the full potential|revolutionize your workflow|solución integral|de vanguardia)\b', line, re.I):
            issues.append(('WARN', n, 'Possible vague promotional phrase.'))
        if re.search(r'<(?:script|iframe|style|object|embed|svg|foreignObject)\b|\s(?:style|on\w+)\s*=', line, re.I):
            issues.append(('WARN', n, 'Possible unsupported/unsafe HTML; review GitHub rendering.'))
        targets = re.findall(r'!?\[[^\]\n]*\]\(\s*(<[^>]+>|[^\s)]+)', line)
        targets += [t for row, _, t, _ in uses if row == n and t]
        targets += re.findall(r'''(?:src|href)\s*=\s*["']([^"']+)["']''', line, re.I)
        targets += [v.split()[0] for v in re.findall(r'''srcset\s*=\s*["']([^"']+)["']''', line, re.I) if v.strip() and ',' not in v]
        ref = re.match(r'^ {0,3}\[[^]]+\]:\s*(<[^>]+>|\S+)', line)
        if ref:
            targets.append(ref[1])
        for target in dict.fromkeys(targets):
            target = unescape(target.strip('<>'))
            try:
                u = urlsplit(target)
            except ValueError:
                issues.append(('WARN', n, 'Possibly invalid URL syntax.'))
                continue
            if u.scheme.lower() in ('javascript', 'vbscript', 'data', 'file'):
                issues.append(('ERROR', n, 'Unsafe or nonportable link scheme.'))
                continue
            if u.scheme or u.netloc:
                continue
            if u.path.startswith('/'):
                issues.append(('WARN', n, 'Root-relative path: verify GitHub rendering.'))
                continue
            local = path.parent / unquote(u.path) if u.path else path
            try:
                exists = local.exists()
            except (OSError, ValueError):
                exists = False
            if not exists:
                issues.append(('ERROR', n, f'Local link/image not found: {target}'))
                continue
            base = path.parent
            for part in Path(unquote(u.path)).parts:
                if part in ('.', '..'):
                    base = base / part
                    continue
                try:
                    names = {p.name for p in base.iterdir()}
                except OSError:
                    break
                if part not in names:
                    issues.append(('WARN', n, f'Path spelling/case needs review: {target}'))
                    break
                base = base / part
            if u.fragment and not u.path and unquote(u.fragment) not in own_anchors:
                issues.append(('WARN', n, f'Anchor not recognized by approximate GitHub slugger: {target}'))
    return issues


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('readme', type=Path, nargs='+')
    p.add_argument('--json', action='store_true', help='Machine-readable findings')
    p.add_argument('--strict', action='store_true', help='Fail on warnings as well as errors')
    args = p.parse_args(argv)
    results = []
    failed = False
    for path in args.readme:
        try:
            issues = check(path)
        except (OSError, UnicodeError, ValueError) as err:
            print(f'ERROR: {path}: {err}', file=sys.stderr)
            return 2
        for level, line, msg in issues:
            results.append({'file': str(path), 'level': level, 'line': line, 'message': msg})
            failed |= level == 'ERROR' or args.strict
    if args.json:
        print(json.dumps(results, ensure_ascii=True, indent=2))
    else:
        for item in results:
            print('{file}:{line}: {level}: {message}'.format(**item))
        print(f'{len(results)} finding(s). Offline heuristic only; no external URLs, exact GFM rendering or command correctness verified.')
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
