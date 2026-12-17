"""Проверить и отформатировать JSON-файл."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Форматирование JSON")
    parser.add_argument("file", type=Path, metavar="ФАЙЛ")
    parser.add_argument("--compact", action="store_true", help="вывести JSON в одну строку")
    args = parser.parse_args()

    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"))
        options = {"separators": (",", ":")} if args.compact else {"indent": 2}
        result = json.dumps(data, ensure_ascii=False, allow_nan=False, **options)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Не удалось обработать JSON: {exc}\n")
    print(result)


if __name__ == "__main__":
    main()
