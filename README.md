# llm-router-live
Backing repo for HF Space SZLHOLDINGS/llm-router-live (szl-holdings estate alignment, LAP133 fire)

## Source-binding contract

The GitHub source of truth is https://github.com/szl-holdings/szl-router on the `main` branch.

This `llm-router-live` repository is a backing/provenance surface, not the source of truth. The Hugging Face Space is `SZLHOLDINGS/llm-router-live`.

The HF revision and runtime stage below are public observations. Production acceptance and readiness remain **UNVERIFIED** until an authenticated, owner-run parity receipt exists. That receipt must bind the GitHub source revision to an immutable HF revision and record the runtime SHA/stage and ready witnesses.

This file contains no keys and is not proof of production.

## Observed public baseline and parity

A direct public Space lookup during this audit returned HF SHA `d3f5e49509d3b4641d75b72cbe56cc0c80cdd41d`, `runtime.stage=RUNNING`, and the same runtime SHA. Both reported domains had `stage=READY`. The public card metadata declared `source_repo=szl-holdings/szl-router`.

The public HF tree contained the 27 files in the governed GitHub `space/` subtree. Every common file had the same reported size and matching Git blob/object ID in both APIs. The HF tree also contained one HF-only file, `SOURCE_BINDING.json`, whose public contents declare `schema=szl.source-binding/v1`, `relation=exact-deployed-subtree`, source repository `szl-holdings/szl-router`, source path `space`, and source revision `343584fb32c3b2d40d5d81ebe74c8fedabb7b2ea`.

The current public GitHub `szl-router/main` head observed during this audit was the same `343584fb32c3b2d40d5d81ebe74c8fedabb7b2ea` revision. These are public metadata/tree and object-ID observations; they are not an owner-signed receipt, a live HTTP witness for every route, or a production authorization.

## Public verification checklist

These are proposed checks only; they were not run as an authenticated parity acceptance.

- [ ] Inspect the public GitHub contents on `main`: https://api.github.com/repos/szl-holdings/szl-router/contents?ref=main. Review `README.md`, `PROVENANCE.md`, `pyproject.toml`, `tests/`, and `space/`; record the protected source revision.
- [ ] Inspect public HF Space metadata: https://huggingface.co/api/spaces/SZLHOLDINGS/llm-router-live. Record revision and runtime fields exactly as returned, without inferring production readiness.
- [ ] Inspect the public HF Space file tree: https://huggingface.co/api/spaces/SZLHOLDINGS/llm-router-live/tree/main?recursive=true. Compare the returned file set, sizes, and object IDs with the governed GitHub source; review `SOURCE_BINDING.json`.
- [ ] Obtain the authenticated, owner-run parity receipt and live readiness witnesses before changing any **UNVERIFIED** status; public metadata or file listings alone are not acceptance evidence.
