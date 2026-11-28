#!/usr/bin/env python3
"""枢纽公理内核 · 命令行工具

用法：
  python tools/zongyuan_axiom.py stats   <ledger.json>   造册：册面清点
  python tools/zongyuan_axiom.py digest  <ledger.json>   摘要：册态 SHA-256
  python tools/zongyuan_axiom.py verify  <ledger.json> <编号>  溯源：命题核验

账本文件为操作数组，每条 {"op":"enact"/"derive"/"register_rule", ...}，按序追加。
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from zongyuan_axiom import AxiomCodex, AxiomError  # noqa: E402


def load_codex(path):
    with open(path, encoding="utf-8") as fh:
        ops = json.load(fh)
    return AxiomCodex.replay(ops)  # 未知操作或重复立法在此现形


def cmd_stats(args):
    print(json.dumps(load_codex(args.ledger).stats(), ensure_ascii=False, indent=2))


def cmd_digest(args):
    print(load_codex(args.ledger).digest())


def cmd_verify(args):
    codex = load_codex(args.ledger)
    print("真" if codex.verify(args.claim_id) else "伪（断链或未知编号）")


def main():
    parser = argparse.ArgumentParser(description="枢纽公理内核 · 公理裁决")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("stats", help="造册：册面清点")
    p.add_argument("ledger")
    p.set_defaults(func=cmd_stats)

    p = sub.add_parser("digest", help="摘要：册态 SHA-256")
    p.add_argument("ledger")
    p.set_defaults(func=cmd_digest)

    p = sub.add_parser("verify", help="溯源：命题核验")
    p.add_argument("ledger")
    p.add_argument("claim_id")
    p.set_defaults(func=cmd_verify)

    args = parser.parse_args()
    try:
        args.func(args)
    except AxiomError as exc:
        print(f"册不合制：{exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
