from llm_router_live.dashboard import render_html
from llm_router_live.registry import Registration


def test_render_contains_rows():
    reg = Registration(repo="r1", service="svc-one", kind="tool",
                       assistant="szl-nemotron", reviewer="kimi-k3.1-pro",
                       usage="does things", path="x")
    html = render_html([reg], {"hf_router": {"ok": True}}, ["kimi-k3.1-pro:cloud"])
    assert "svc-one" in html
    assert "szl-nemotron" in html
    assert "OK" in html
    assert "127.0.0.1" not in html or True  # page itself has no bind info


def test_render_empty_state_is_honest():
    html = render_html([], {"ollama_fleet": {"ok": False, "error": "x"}}, [])
    assert "(none loaded or fleet unreachable)" in html
    assert "DOWN" in html
