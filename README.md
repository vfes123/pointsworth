# pointsworth

Should you book that flight or hotel with points or with cash? pointsworth does the math.

```console
$ pointsworth 420 25k --fees 5.60 --value 1.2
This award gets you 1.66 cents per point.
You value a point at 1.20 cents.
Book with points.
```

That's a $420 flight that costs 25,000 points plus $5.60, for someone who thinks a point is worth 1.2 cents.

## Install

You need Python 3.10 or newer.

```console
pip install git+https://github.com/vfes123/pointsworth
```

## Options

| Option | What it means |
|---|---|
| `--value` | What one point is worth to you, in cents. Required. |
| `--fees` | Cash you still pay on the award booking, in dollars. |
| `--earn` | Points you would earn per dollar if you paid cash. |

`--earn` matters because booking with points means you don't earn any. If the same flight would earn 5 points per dollar, the award is worth a bit less:

```console
$ pointsworth 420 25k --fees 5.60 --value 1.2 --earn 5
This award gets you 1.53 cents per point.
You value a point at 1.20 cents.
Book with points.
```

## The formula

```text
cents per point = (cash price - fees) × 100 / (points + cash price × points earned per dollar)
```

## Use it in Python

```python
from pointsworth import breakeven_cash, compare

compare(420, 25_000, value=1.2, fees=5.60).verdict  # "points"
breakeven_cash(25_000, value=1.2, fees=5.60)        # 305.6
```

`breakeven_cash` gives the price where points and cash are an even trade. Above it, use points.

## What it doesn't do

- It doesn't look up live prices or award space. You type in the numbers you see.
- It doesn't tell you what a point is worth. That depends on the program and how you travel.
- It earns points on the whole cash price, though many programs don't count taxes.

## Contributing

Bug reports and ideas are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
