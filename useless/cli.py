"""CLI: парсер аргументов и диспетчер команд."""

import argparse

from . import __version__
from .dice import roll, total as dice_total
from .messages import box, farewell, greeting


def build_parser():
    parser = argparse.ArgumentParser(
        prog="useless",
        description="useless-cli — набор бесполезных команд.",
    )
    parser.add_argument(
        "--version", action="version", version=f"useless {__version__}"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_hello = sub.add_parser("hello", help="поприветствовать")
    p_hello.add_argument("name", nargs="?")

    p_dice = sub.add_parser("dice", help="бросить кубики")
    p_dice.add_argument("--count", type=int, default=2)
    p_dice.add_argument("--sides", type=int, default=6)
    p_dice.add_argument("--seed", type=int)

    p_box = sub.add_parser("box", help="нарисовать ASCII-коробку")
    p_box.add_argument("text")

    sub.add_parser("bye", help="попрощаться")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "hello":
        name = args.name or "мир"
        print(f"{greeting()}, {name}!")
    elif args.command == "dice":
        rolls = roll(args.count, args.sides, args.seed)
        print(box(f"d{args.sides}: {rolls} = {dice_total(args.count, args.sides, args.seed)}"))
    elif args.command == "box":
        print(box(args.text))
    elif args.command == "bye":
        print(f"{farewell()}!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
