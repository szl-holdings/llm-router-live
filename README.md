# llm-router-live
Backing repo for HF Space SZLHOLDINGS/llm-router-live (szl-holdings estate alignment, LAP133 fire)

## Source-binding contract

The GitHub source of truth is https://github.com/szl-holdings/szl-router on the `main` branch.

This `llm-router-live` repository is a backing/provenance surface, not the source of truth. The Hugging Face Space is `SZLHOLDINGS/llm-router-live`.

The HF revision, runtime stage, deployment parity, and readiness are **UNVERIFIED** until an authenticated, owner-run parity receipt exists. That receipt must bind the GitHub source revision to an immutable HF revision and record the runtime SHA/stage and ready witnesses.

This file contains no keys and is not proof of production.

## Previously recorded source-repo evidence

The following notes are retained from the prior README and were not rechecked for this update.

`szl-router` has `README.md`, `PROVENANCE.md`, `pyproject.toml`, tests, and a declared static status Space at `SZLHOLDINGS/llm-router-live`. Its README says the Space is governed from that repository under `space/`, and that parity acceptance requires exact source binding, an immutable HF revision, a runtime SHA, and ready witnesses. The current inventory access to Hugging Face returned `401`, so no HF baseline was established.

## Public verification checklist

These are proposed checks only; they were not run for this README update.

- [ ] Inspect the public GitHub contents on `main`: https://api.github.com/repos/szl-holdings/szl-router/contents?ref=main. Review `README.md`, `PROVENANCE.md`, `pyproject.toml`, `tests/`, and `space/`; record the documented source binding.
- [ ] Inspect public HF Space metadata: https://huggingface.co/api/spaces/SZLHOLDINGS/llm-router-live. Record revision and runtime fields exactly as returned, without inferring parity or readiness.
- [ ] Inspect the public HF Space file tree: https://huggingface.co/api/spaces/SZLHOLDINGS/llm-router-live/tree/main?recursive=true. Inventory the returned files for comparison with the GitHub source.
- [ ] Obtain the authenticated, owner-run parity receipt before changing any **UNVERIFIED** status; public metadata or file listings alone are not acceptance evidence.
