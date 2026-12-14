# llm-router-live

Live status dashboard for the SZL Holdings model router: scans estate repos for szl_router.yaml registrations, renders one page with every service, its assistant/reviewer routes, and live health of the providers behind them.

Also the backing repo for the HF Space SZLHOLDINGS/llm-router-live (szl-holdings estate alignment, LAP133 fire) - see the source-binding contract below.

Honest by design: every status shown is a measurement taken seconds ago - never a claim. Providers that were not probed are shown as not probed.

## Scope and data boundary

The repository scans estate repos for `szl_router.yaml` registrations, renders service routes and provider health, and serves a local operator console on `127.0.0.1`. Clinical use and clinical data handling are UNKNOWN: the excerpt does not describe the repository as non-clinical and defines no patient-data, PHI, or synthetic-only policy.

## Install

## What this is NOT

- It is not a public endpoint; `serve` binds `127.0.0.1` only.
- It is not the Space application's GitHub source of truth; that source is `szl-holdings/szl-router` on `main`.
- It is not the Space publisher; only the canonical project publishes the Space.
- It is not proof of production. Production acceptance and readiness remain UNVERIFIED until the specified authenticated, owner-run parity receipt exists.
- It does not infer provider status without a probe; unprobed providers are shown as not probed.

```bash
pip install .
```

## Use

```bash
# scan a tree of repos for szl_router.yaml registrations
szl-lrl scan --dir C:/SZL

# probe providers now (ollama fleet on the device + HF router) and print JSON
szl-lrl check

# serve the dashboard (loopback only by default)
szl-lrl serve --dir C:/SZL --port 8765
```

The serve command binds 127.0.0.1 only. It is a local operator console, not a public endpoint.

## What it checks

- ollama fleet: GET /api/tags on 127.0.0.1:11434 - which estate models are loaded
- HF router: GET /v1/models on router.huggingface.co - cloud route reachability
- each registration: service name, kind, assistant route, reviewer route, usage

## Estate wiring

Registered in szl_router (see szl_router.yaml): assistant route szl-nemotron, governance review by Kimi Pro.

## Source-binding contract (estate alignment, from OPS34 LAP133 audit)

The GitHub source of truth for the Space's application is https://github.com/szl-holdings/szl-router on the `main` branch. This `llm-router-live` repository is a backing/provenance surface for the HF Space `SZLHOLDINGS/llm-router-live`, plus the Python tooling above.

The HF revision and runtime stage are public observations. Production acceptance and readiness remain **UNVERIFIED** until an authenticated, owner-run parity receipt exists. That receipt must bind the GitHub source revision to an immutable HF revision and record the runtime SHA/stage and ready witnesses. This file contains no keys and is not proof of production.

## Verify the router contract

Run `python -m pytest -q` after installing the project and pytest. The
dashboard, registry, and Space surface tests run against this checkout.
The upstream Space card, publisher, bootstrap, and workflow belong to
[szl-router](https://github.com/szl-holdings/szl-router). Their test inputs
under `tests/fixtures/szl-router/` come from the revision in
`SOURCE_BINDING.json`. The bootstrap tests inject a fake provider. Only
the canonical project publishes the Space.

CI runs `python tests/test_bound_contract.py` before pytest. It fetches
the public Git commit and compares the five original blobs byte for byte,
including the upstream Apache license. Offline tests also check the manifest
and its link to the source revision. To update the binding, export the five
paths listed in `tests/test_bound_contract.py` with `git show REV:PATH`,
preserving exact bytes. Refresh the SHA-256 and Git blob IDs in the fixture
manifest and review the updated source before running both checks.

## License

MIT - SZL Holdings
