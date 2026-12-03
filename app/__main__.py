"""Запуск калькулятора через python -m app."""

import argparse
from typing import Optional, Sequence

from app.calculator import add, divide


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Сложение и деление целых чисел")
    parser.add_argument("operation", choices=("add", "divide"))
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    args = parser.parse_args(argv)
    operation = add if args.operation == "add" else divide
    try:
        result = operation(args.a, args.b)
    except ValueError as error:
        parser.error(str(error))
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
