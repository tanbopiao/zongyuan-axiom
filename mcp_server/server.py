"""枢纽公理 MCP 服务器（stdio）：公理裁决内核的 MCP 工具面。

工具面十件：
  register_rule  立推导之法：法名重复即拒
  enact          立法：编号重复即现形，空言即拒
  derive         推导：前提须在册、推导之法须已立，编号重复即拒
  trace          溯源：命题回溯至公理链，断链返回 null
  verify         核验：溯源通达公理即真
  replay         重放：从空册按操作序重演，操作不合制即拒
  ledger         操作序：只读深快照（外部改动不回渗）
  digest         摘要：SHA-256(canonical 册态)，册面被改必现形
  stats          造册清点：法/公理/命题/操作计数
  describe       自述：内核角色与规模

状态：进程内持有公理册正本（单服务器持有，勿并行手改）；
册随进程累积，进程退出即散——内核无持久化契约，门面如实继承。
依赖：mcp>=1.0（仅本门面需要，内核保持纯标准库）。
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.server.fastmcp import FastMCP

from zongyuan_axiom import AxiomCodex, AxiomError

mcp = FastMCP("zongyuan-axiom")

_codex = AxiomCodex()


@mcp.tool()
def register_rule(name: str) -> str:
    """立推导之法：法名须非空且不重复。"""
    return _codex.register_rule(name)


@mcp.tool()
def enact(axiom_id: str, statement: str) -> str:
    """立法：公理编号重复即现形，空言即拒。"""
    return _codex.enact(axiom_id, statement)


@mcp.tool()
def derive(claim_id: str, premises: list, rule: str, statement: str) -> str:
    """推导：前提须为已立公理或已证命题，推导之法须在册。"""
    return _codex.derive(claim_id, premises, rule, statement)


@mcp.tool()
def trace(claim_id: str):
    """溯源：命题回溯至公理链；断链或未知返回 null。"""
    return _codex.trace(claim_id)


@mcp.tool()
def verify(claim_id: str) -> bool:
    """核验：溯源通达公理即为真，断链或未知即伪。"""
    return _codex.verify(claim_id)


@mcp.tool()
def replay(ops: list) -> dict:
    """重放：从空册按操作序重演，逐位重建公理册；操作不合制即拒。"""
    global _codex
    _codex = AxiomCodex.replay(ops)
    return _codex.stats()


@mcp.tool()
def ledger() -> list:
    """操作序：只读深快照，外部改动不回渗账目。"""
    return _codex.ledger()


@mcp.tool()
def digest() -> str:
    """摘要：SHA-256(canonical 册态)；册面一字被改必现形。"""
    return _codex.digest()


@mcp.tool()
def stats() -> dict:
    """造册清点：法、公理、命题与操作计数。"""
    return _codex.stats()


@mcp.tool()
def describe() -> dict:
    """自述：内核名称、角色与当前规模。"""
    return _codex.describe()


def main():
    mcp.run()


if __name__ == "__main__":
    main()
