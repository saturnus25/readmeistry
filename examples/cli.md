# CLI example: Palette

Synthetic fixture assumptions: a local Python file `palette.py` accepts one hexadecimal argument, emits three RGB channels, requires Python 3.9+, and never contacts the network. The code is not shipped with this example.

## Before

> Palette is a cutting-edge solution for all your color needs. Easy to install, powerful and fast.

Problem: no specific action, unsupported claims, no identity.

## After (illustrative)

<p align="center"><img src="assets/palette.svg" alt="Three overlapping color swatches in violet, coral and mint" width="640"></p>
<h3 align="center">Palette · A tiny terminal color converter</h3>
<p align="center">HEX → RGB, directly in your terminal.</p>

**⚡ Quickstart**

With Python 3.9+ installed, open the folder containing `palette.py`:

```shell
python palette.py "#A78BFA"
```

Expected output:

```text
167 139 250
```

**Scope:** accepts six-digit hexadecimal colors. No GUI, alpha channel or network service.

Why it works: an original motif tied to color, a clear minimal action, and a specific limitation. The assumed output is not a runtime test.
