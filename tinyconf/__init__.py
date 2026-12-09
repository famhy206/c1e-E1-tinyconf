"""tinyconf: load KEY=VALUE configuration files."""

def parse(text):
    out = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):]
        key, sep, value = line.partition("=")
        if not sep:
            raise ValueError(f"bad line: {raw!r}")
        out[key.strip()] = value.strip().strip('"')
    return out


def load(path):
    with open(path, encoding="utf-8") as fh:
        return parse(fh.read())
