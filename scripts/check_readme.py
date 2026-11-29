#!/usr/bin/env python3
"""Offline, read-only README heuristics. Python 3.9+. No third-party dependencies."""
import argparse
import json
import re
import sys
from collections import Counter
from html import unescape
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
        if fence or line.startswith(('    ', '\t')):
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


def check(path):
    path = Path(path).resolve()
    lines, headings, issues = scan(path.read_text(encoding='utf-8-sig'))
    own_anchors = anchors(lines, headings)
    h1 = sum(level == 1 for _, level, _ in headings)
    if h1 != 1:
        issues.append(('WARN', 1, f'Expected one H1, found {h1}; complex markup may be missed.'))
    for a, b in zip(headings, headings[1:]):
        if b[1] > a[1] + 1:
            issues.append(('WARN', b[0], 'Heading level jumps; check hierarchy.'))
    for n, original in lines:
        # Strip simple code spans. Complex nested syntax remains outside our scope.
        line = re.sub(r'(`+)(.*?)\1', '', original)
        if re.search(r'\b(?:YOUR_PROJECT|PROJECT_NAME|VERIFIED_[A-Z_]+|github_username|repo_name|ENTER YOUR API|TODO:|FIXME:)\b', line):
            issues.append(('WARN', n, 'Possible template residue.'))
        if '\u2014' in line:
            issues.append(('WARN', n, 'Em dash in prose; review project style.'))
        if re.search(r'\b(?:cutting-edge|game-changer|unlock the full potential|revolutionize your workflow|solución integral|de vanguardia)\b', line, re.I):
            issues.append(('WARN', n, 'Possible vague promotional phrase.'))
        if re.search(r'<(?:script|iframe|style|object|embed|svg|foreignObject)\b|\s(?:style|on\w+)\s*=', line, re.I):
            issues.append(('WARN', n, 'Possible unsupported/unsafe HTML; review GitHub rendering.'))
        for img in re.findall(r'<img\b[^>]*>', line, re.I):
            if not re.search(r'\balt\s*=', img, re.I):
                issues.append(('WARN', n, 'HTML image without alt attribute.'))
        targets = re.findall(r'!?\[[^\]\n]+\]\(\s*(<[^>]+>|[^\s)]+)', line)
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
