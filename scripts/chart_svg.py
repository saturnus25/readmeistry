#!/usr/bin/env python3
"""Render a zero-baseline horizontal bar chart from supplied CSV, not invented data."""
import argparse
import csv
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape


def chart(source, destination, title, unit, provenance, accent='#2DD4BF'):
    source,destination=Path(source),Path(destination)
    if destination.exists() or destination.is_symlink(): raise FileExistsError('Refusing to overwrite existing file')
    if destination.suffix.lower()!='.svg': raise ValueError('Output must be SVG')
    for value,limit in [(title,65),(unit,24),(provenance,100)]:
        if not value.strip() or len(value)>limit or any(ord(c)<32 for c in value): raise ValueError('Invalid title, unit or source')
    if not re.fullmatch(r'#[0-9a-fA-F]{6}',accent): raise ValueError('Invalid accent')
    rows=[]
    with source.open(encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        if reader.fieldnames != ['label','value']: raise ValueError('CSV requires label,value headers')
        for row in reader:
            label=row['label']; value=float(row['value'])
            if not label.strip() or len(label)>26 or any(ord(c)<32 for c in label) or not math.isfinite(value) or value<0: raise ValueError('Invalid label or value')
            if any(label==l for l,_ in rows): raise ValueError('Duplicate label')
            rows.append((label,value))
            if len(rows)>12: raise ValueError('Use at most 12 rows for this compact chart')
    if not rows: raise ValueError('No measurements')
    high=max(v for _,v in rows) or 1
    H=120+len(rows)*48
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{H}" viewBox="0 0 900 {H}">',f'<title>{escape(title)}</title>',f'<rect width="900" height="{H}" rx="18" fill="#101820"/>',f'<g font-family="Arial,sans-serif" fill="#f1f5f9"><text x="24" y="34" font-size="24" font-weight="bold">{escape(title)}</text><text x="24" y="57" font-size="13">{escape(unit)} · Zero baseline</text>']
    for i,(l,v) in enumerate(rows):
        y=76+i*48
        out.append(f'<text x="24" y="{y+19}" font-size="15">{escape(l)}</text><rect x="270" y="{y}" width="500" height="24" rx="4" fill="#283746"/><rect x="270" y="{y}" width="{500*(v/high):.3f}" height="24" rx="4" fill="{accent}"/><text x="785" y="{y+18}" font-size="14">{v:.6g}</text>')
    out.append(f'<text x="24" y="{H-16}" font-size="12">Source: {escape(provenance)}</text></g></svg>')
    destination.parent.mkdir(parents=True,exist_ok=True)
    with destination.open('x',encoding='utf-8') as f: f.write('\n'.join(out)+'\n')
    return destination


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('destination');p.add_argument('--title',required=True);p.add_argument('--unit',required=True);p.add_argument('--provenance',required=True);p.add_argument('--accent',default='#2DD4BF');a=p.parse_args()
    try: print(chart(a.source,a.destination,a.title,a.unit,a.provenance,a.accent))
    except (OSError,ValueError,TypeError) as e: p.exit(2,f'Error: {e}\n')

if __name__=='__main__': main()
