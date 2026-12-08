"""Scan estate repos for szl_router.yaml service registrations."""
from __future__ import annotations

import os
from dataclasses import dataclass, field

import yaml


@dataclass
class Registration:
    repo: str
    service: str
    kind: str
    assistant: str
    reviewer: str
    usage: str
    path: str


def parse_registration(path: str) -> Registration | None:
    """Parse one szl_router.yaml. Returns None if it is not a service registration."""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            doc = yaml.safe_load(fh) or {}
    except (OSError, yaml.YAMLError):
        return None
    if not isinstance(doc, dict) or "service" not in doc:
        return None
    routes = doc.get("provider_routes") or {}
    usage = doc.get("usage") or ""
    if isinstance(usage, list):
        usage = " ".join(str(u) for u in usage)
    return Registration(
        repo=os.path.basename(os.path.dirname(path)),
        service=str(doc.get("service", "")),
        kind=str(doc.get("kind", "")),
        assistant=str(routes.get("assistant", "")),
        reviewer=str(routes.get("reviewer", "")),
        usage=str(usage).strip(),
        path=path,
    )


def scan_tree(root: str) -> list[Registration]:
    """Walk root, parse every szl_router.yaml found, sorted by service name."""
    found: list[Registration] = []
    for dirpath, _dirnames, filenames in os.walk(root):
        if "szl_router.yaml" in filenames:
            reg = parse_registration(os.path.join(dirpath, "szl_router.yaml"))
            if reg is not None:
                found.append(reg)
    return sorted(found, key=lambda r: (r.service, r.repo))
