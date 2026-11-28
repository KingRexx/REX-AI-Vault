"""Inspect the curated registry or locally installed Ollama models."""
import argparse
import json
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ollama', action='store_true')
    args = parser.parse_args()
    try:
        if args.ollama:
            with urlopen('http://127.0.0.1:11434/api/tags', timeout=5) as response:
                data = json.load(response)
        else:
            data = json.loads((Path(__file__).resolve().parents[1] / 'registry/models.json').read_text(encoding='utf-8'))
        print(json.dumps(data, indent=2))
    except (OSError, URLError, ValueError) as exc:
        parser.exit(1, f'Inventory error: {exc}\n')


if __name__ == '__main__':
    main()
