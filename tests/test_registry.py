import os

from llm_router_live.registry import parse_registration, scan_tree

SAMPLE = """service: training-ledger-explorer
kind: tool
provider_routes:
  assistant: szl-nemotron
  reviewer: kimi-k3.1-pro
usage: |
  one line of usage
"""


def test_parse_registration(tmp_path):
    d = tmp_path / "training-ledger-explorer"
    d.mkdir()
    p = d / "szl_router.yaml"
    p.write_text(SAMPLE, encoding="utf-8")
    reg = parse_registration(str(p))
    assert reg is not None
    assert reg.service == "training-ledger-explorer"
    assert reg.repo == "training-ledger-explorer"
    assert reg.assistant == "szl-nemotron"
    assert reg.reviewer == "kimi-k3.1-pro"
    assert reg.usage.startswith("one line")


def test_scan_tree_sorted(tmp_path):
    for name in ("zzz-repo", "aaa-repo"):
        d = tmp_path / name
        d.mkdir()
        (d / "szl_router.yaml").write_text(
            SAMPLE.replace("training-ledger-explorer", name), encoding="utf-8")
    regs = scan_tree(str(tmp_path))
    assert [r.repo for r in regs] == ["aaa-repo", "zzz-repo"]


def test_parse_non_registration(tmp_path):
    p = tmp_path / "szl_router.yaml"
    p.write_text("just: some yaml\n", encoding="utf-8")
    assert parse_registration(str(p)) is None
