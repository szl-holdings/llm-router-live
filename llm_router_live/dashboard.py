"""llm-router-live: scan registrations, probe providers, serve one dashboard page.

The serve command binds 127.0.0.1 ONLY: it is a local operator console,
never a public endpoint.
"""
from __future__ import annotations

import argparse
import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

from .health import check_probes, loaded_models
from .registry import scan_tree


def render_html(regs, probes, models) -> str:
    """Render the dashboard page. Every row shows what was measured, not claimed."""
    rows = []
    for r in regs:
        usage = (r.usage[:140] + "...") if len(r.usage) > 140 else r.usage
        rows.append(
            "<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                r.service, r.repo, r.kind or "-", r.assistant or "-", r.reviewer or "-")
            + ("<tr><td colspan=5 class=u>{}</td></tr>".format(usage) if usage else "")
        )
    model_rows = "".join("<li>{}</li>".format(m) for m in models) or "<li>(none loaded or fleet unreachable)</li>"
    probe_rows = "".join(
        "<li>{}: {}</li>".format(k, "OK" if v.get("ok") else "DOWN (" + str(v.get("error", ""))[:80] + ")")
        for k, v in probes.items())
    return (
        "<!doctype html><html><head><meta charset=utf-8><title>szl router live</title>"
        "<style>body{font-family:monospace;margin:2em}td{padding:4px 12px;border-bottom:1px solid #ccc}"
        ".u{color:#666;font-size:small}</style></head><body>"
        "<h1>szl router live</h1><h2>providers (measured now)</h2><ul>" + probe_rows +
        "</ul><h2>ollama fleet models</h2><ul>" + model_rows +
        "</ul><h2>registrations (" + str(len(regs)) + ")</h2>"
        "<table><tr><th>service</th><th>repo</th><th>kind</th><th>assistant</th><th>reviewer</th></tr>"
        + "".join(rows) + "</table></body></html>"
    )


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="szl-lrl", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    ps = sub.add_parser("scan", help="scan a directory tree for szl_router.yaml registrations")
    ps.add_argument("--dir", default=".")
    pc = sub.add_parser("check", help="probe providers now, print JSON")
    pc.add_argument("--timeout", type=float, default=5.0)
    pv = sub.add_parser("serve", help="serve dashboard on 127.0.0.1 (loopback only)")
    pv.add_argument("--dir", default=".")
    pv.add_argument("--port", type=int, default=8765)
    args = p.parse_args(argv)
    if args.cmd == "scan":
        for r in scan_tree(args.dir):
            print(r.service, r.repo, r.assistant, r.reviewer, sep="\t")
        return 0
    if args.cmd == "check":
        snap = check_probes(timeout=args.timeout)
        snap["ollama_models"] = loaded_models(timeout=args.timeout)
        print(json.dumps(snap, indent=1))
        return 0 if all(v.get("ok") for v in snap.values() if isinstance(v, dict)) else 1
    if args.cmd == "serve":
        regs = scan_tree(args.dir)
        probes = check_probes()
        models = loaded_models()
        page = render_html(regs, probes, models).encode("utf-8")

        class H(BaseHTTPRequestHandler):
            def do_GET(self):  # noqa: N802
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(page)))
                self.end_headers()
                self.wfile.write(page)
            def log_message(self, *a):
                pass

        srv = HTTPServer(("127.0.0.1", args.port), H)
        print("serving on 127.0.0.1:{} (loopback only), {} registrations".format(args.port, len(regs)))
        srv.serve_forever()
    return 0


if __name__ == "__main__":
    sys.exit(main())
