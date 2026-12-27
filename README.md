# linear-regression-fit

Fit a straight line to paired samples with ordinary least squares.

## Python API

```python
from linear_regression_fit import solve
slope, intercept = solve(x, y)
```

`x` and `y` are equal-length sequences with at least two observations. The function returns `(slope, intercept)` for `y = slope * x + intercept`. It raises `ValueError` when the x values have zero variance.

```python
from linear_regression_fit import solve
slope, intercept = solve([1, 2, 3], [2, 4, 6])
print(slope, intercept)  # 2.0 0.0
```

This fit is unweighted and does not include confidence intervals or outlier handling.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
