# Remote Workflow Reference

## Config Schema

Use TOML with nested tables.

A ready-to-edit sample config is available at [remote-test.example.toml](remote-test.example.toml).

```toml
[ssh]
host = "gpu-box"
user = "ubuntu"
port = 22
identity = "~/.ssh/id_ed25519"
options = ["StrictHostKeyChecking=accept-new"]

[remote]
project_dir = "~/projects/dien"
python = "python2.7"

[remote.environment]
kind = "conda"
name = "dien"
init_command = "source ~/miniconda3/etc/profile.d/conda.sh"

[remote.temp]
dir = "~/.codex-remote-test"
cleanup = "on-success"

[validation]
mode = "auto"
default_model = "DIEN"
exclude = [
  ".git",
  ".venv",
  "remote-test-artifacts",
  "remote-test.local.toml",
  ".codex/remote-test.local.toml",
  ".env",
  ".env.*",
  "*.pem",
  "*.key",
  ".ssh",
  ".ssh/*",
  ".aws",
  ".aws/*",
  ".pypirc",
  "data.tar.gz",
  "data1.tar.gz",
  "data2.tar.gz",
]
pullback = [".codex-remote-command.log", ".codex-exit-code", ".codex-run-dir"]
```

## Environment Options

- `remote.activate_command`: highest-priority raw activation command
- `[remote.environment] kind = "conda"`: build `<init_command> && conda activate <name>`
- `[remote.environment] kind = "venv"`: source the venv activation path
- `[remote.environment] kind = "command"`: run the provided shell command before the validation command

## Remote Temp Management

- `remote.temp.dir`: root directory for uploaded archives and run metadata
- `remote.temp.cleanup = "keep"`: retain remote temp metadata after the run
- `remote.temp.cleanup = "on-success"`: remove the per-run temp directory after successful runs
- `remote.temp.cleanup = "always"`: remove the per-run temp directory even after failures

The script-managed temp files include the uploaded archive location and the generated `.codex-remote-command.log`, `.codex-exit-code`, `.codex-run-dir`, and `.codex-remote-command.sh` files. These now live under the temp root instead of cluttering `remote.project_dir`.

## Decision Rules

- Prefer `remote.project_dir` when the server already has a prepared checkout, datasets, or checkpoints.
- Use `remote.base_dir` only when isolated timestamped runs are safer than overlaying an existing remote tree.
- Prefer `validation.mode = "auto"` when the repository has a recognizable validation path.
- Set `validation.command` only when repo heuristics are not enough or a very specific remote command is required.

## Supported Inference Today

- `smoke`: `pwd && <python> --version`
- `auto` or `test-only` with `script/train.py`: `<python> script/train.py test <model>`
- `auto` or `test-only` with pytest layout: `<python> -m pytest -q`
- `train-smoke` with `script/train.py`: `<python> script/train.py train <model> 3`

## Safe Defaults

- Prefer SSH config aliases and key-based auth.
- Keep passwords and private key paths out of tracked config.
- Pull back `.codex-remote-command.log` and `.codex-exit-code` on every run.
- Exclude large local artifacts that already exist on the server.
- Prefer `remote.temp.cleanup = "on-success"` for day-to-day work.
- Pause before touching shared production directories.

## Troubleshooting

- Alias works in a normal terminal but not in Codex: rerun the SSH command with escalation so it can read the real user SSH config.
- Upload is too large: add project-specific excludes in `remote-test.local.toml`.
- Inferred command is wrong: use `--print-only` first, then override with `validation.command` or `--remote-command`.
- Remote command fails before the repo command starts: inspect the pulled-back `.codex-remote-command.log` for activation or shell errors.
- Temp files remain unexpectedly: check `remote.temp.cleanup` and whether `--keep-remote-archive` was set.
