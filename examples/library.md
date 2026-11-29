# Library example: Tiny Units

Synthetic fixture assumptions: module `tiny_units.py` provides `seconds_to_minutes(value)` and returns a float. Python 3.9+. No published package.

## Before

> Install with pip and unlock unlimited possibilities. Supports everything.

Problem: fake package distribution and unspecified functionality.

## After (illustrative)

### Tiny Units · seconds → minutes

A small Python module for converting seconds to fractional minutes.

**📦 Use from source**

Put `tiny_units.py` alongside your script (Python 3.9+), then import the function:

```python
from tiny_units import seconds_to_minutes

print(seconds_to_minutes(90))  # 1.5
```

Only this conversion is implemented in the assumed fixture. No package registry release is claimed.

Why it works: code-first structure, concise symbol system and exact scope. A banner would not add much for this tiny module.
