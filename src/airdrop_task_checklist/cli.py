from __future__ import annotations

import argparse
import json

from .generator import SUPPORTED_TYPES, generate_checklist, render_markdown, to_dict


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="airdrop-checklist", description="Generate airdrop task checklists")
    sub = parser.add_subparsers(dest="command", required=True)

    generate = sub.add_parser("generate", help="Generate a project checklist")
    generate.add_argument("--project", required=True)
    generate.add_argument("--type", default="general", choices=SUPPORTED_TYPES)
    generate.add_argument("--ecosystem", default="")
    generate.add_argument("--cost", default="low", choices=["low", "medium", "high"])
    generate.add_argument("--json", action="store_true")

    sub.add_parser("types", help="List supported project types")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "types":
        for kind in SUPPORTED_TYPES:
            print(kind)
        return 0
    if args.command == "generate":
        checklist = generate_checklist(args.project, args.type, args.ecosystem, args.cost)
        print(json.dumps(to_dict(checklist), indent=2) if args.json else render_markdown(checklist), end="")
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
