"""Keep each standalone plugin's license and icons in sync with the shared originals."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED_FILES = {
    "LICENSE": ("openai", "claude", "grok", "perplexity", "antigravity"),
    "assets/icon.png": ("openai", "claude", "grok", "perplexity", "antigravity"),
    "assets/icon-dark.png": ("openai",),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report missing or outdated copies without writing.")
    args = parser.parse_args()

    stale = []
    for name, plugins in SHARED_FILES.items():
        data = (ROOT / name).read_bytes()
        for plugin in plugins:
            path = ROOT / plugin / name
            if path.is_symlink():
                raise SystemExit(f"Expected a regular file at {path}")
            if path.is_file() and path.read_bytes() == data:
                continue
            if args.check:
                stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                print(f"Updated {path.relative_to(ROOT)}")

    if stale:
        raise SystemExit("Missing or outdated shared files\n" + "\n".join(stale))


if __name__ == "__main__":
    main()
