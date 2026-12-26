"""Gera uma demonstração sem sobrescrever tentativas anteriores."""

import argparse
import json
from pathlib import Path

from .generator import generate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8"))
        record = generate(config)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(record, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Erro: {exc}\n")
    print(f"Instância factível salva em {args.output}; SHA-256: {record['sha256']}")


if __name__ == "__main__":
    main()
