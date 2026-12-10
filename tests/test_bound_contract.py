"""Check offline integrity and, in CI, re-read the public source commit."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "szl-router"
FILES = {
    "space/README.md": "README.md.txt",
    "scripts/hf_space_bootstrap.py": "hf_space_bootstrap.py.txt",
    "scripts/hf_space_deploy.py": "hf_space_deploy.py.txt",
    ".github/workflows/hf-space-deploy.yml": "hf-space-deploy.yml.txt",
    "LICENSE": "LICENSE",
}


def verify_contract(*, online: bool = False) -> None:
    source = json.loads((ROOT / "SOURCE_BINDING.json").read_bytes())
    manifest = json.loads((FIXTURES / "manifest.json").read_bytes())
    revision = source["source_revision"]
    if (
        source["source_repository"] != "szl-holdings/szl-router"
        or source["source_path"] != "space"
        or source["public_space"] != "SZLHOLDINGS/llm-router-live"
        or not re.fullmatch("[0-9a-f]{40}", revision)
        or manifest["source_revision"] != revision
        or manifest["source_repository"] != source["source_repository"]
        or set(manifest["files"]) != set(FILES)
    ):
        raise ValueError("Router contract does not match SOURCE_BINDING.json")

    if online:
        subprocess.run(
            [
                "git", "fetch", "--no-tags", "--depth=1",
                "https://github.com/szl-holdings/szl-router.git", revision,
            ],
            cwd=ROOT, check=True, timeout=90,
        )

    for path, name in FILES.items():
        data = (FIXTURES / name).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        expected = {
            "fixture": name,
            "git_blob": blob,
            "sha256": hashlib.sha256(data).hexdigest(),
        }
        if manifest["files"][path] != expected:
            raise ValueError(f"Corrupt contract fixture for {path}")
        if online:
            original = subprocess.check_output(
                ["git", "show", f"{revision}:{path}"], cwd=ROOT, timeout=15,
            )
            if original != data:
                raise ValueError(f"Fixture differs from {revision}:{path}")


def test_bound_contract_files() -> None:
    verify_contract()


if __name__ == "__main__":
    verify_contract(online=True)
