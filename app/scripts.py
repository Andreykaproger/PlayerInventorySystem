from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def load_script(filename: str):
    path = BASE_DIR / "lua" / filename

    with open(path,encoding='utf-8') as f:
        return f.read()
