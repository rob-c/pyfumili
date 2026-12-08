# pyfumili

A pure-Python implementation of CERN's Fumili Gauss-Newton minimiser over NumPy,
with no compiled extension and no dependency on ROOT.

## Install

```bash
pip install git+https://github.com/rob-c/pyfumili@v1.0.0
```

## Example

```python
import pyfumili

result = pyfumili.minimize(lambda v: (v[0] - 2.0) ** 2 + (v[1] + 1.0) ** 2, [0.0, 0.0])
print(result.values, result.errors)
```

## Licence

GPL-3.0-or-later. See [LICENSE](LICENSE).
