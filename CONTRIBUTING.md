# Contributing

Thanks for helping out. For anything bigger than a small fix, please open an issue first so we can agree on the idea.

## Set up

```console
git clone https://github.com/vfes123/pointsworth
cd pointsworth
python3 -m venv .venv
source .venv/bin/activate    # on Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

## Make a change

1. Create a branch.
2. Make the change, and add a test that fails without it.
3. Run `pytest`.
4. Open a pull request that says what changed and why.

The math is in `src/pointsworth/core.py` and the command line tool is in `src/pointsworth/cli.py`.
