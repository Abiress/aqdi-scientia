# Security & Sandboxing

## Execution Sandbox (`core/sandbox/runner.py`)
- Scripts run in isolated subprocesses with `RLIMIT_CPU`, `RLIMIT_DATA`, `RLIMIT_AS`, and `PYTHONNOUSERSITE=1`.
- Uploaded datasets and external papers are treated as untrusted data and never executed as code.

## Permission Policy (`core/permissions/policy.py`)
Actions such as `upload_data`, `network_external`, `install_package`, `publish_research`, `lab_equipment`, and `physical_experiment` require explicit `human_approved=True`.

## Secret Scanning
Run `scientia security audit` before every commit to ensure zero `.env` files, API keys, private keys, or model weights are present.
