# tinyconf

Tiny dependency-free loader for `.env`-style configuration files.

```python
from tinyconf import load
cfg = load("app.env")
print(cfg["PORT"])
```

Run tests: `python3 -m unittest`
