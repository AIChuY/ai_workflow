---
name: ssh-upload-test
description: Upload a local code workspace to a remote server over SSH or SCP, read project-level remote-test.toml settings, infer a safe remote validation command when one is not explicitly provided, activate the configured remote environment, run that command on the remote host, and pull logs or artifacts back. Use when Codex needs to validate local changes on another machine, reuse a server-side environment or dataset, or test code in an environment that is not available locally.
---

# SSH Upload Test

Use [scripts/remote_sync_and_test.py](scripts/remote_sync_and_test.py) as the default workflow. It can read project config, choose a remote command automatically, activate the configured environment, upload local changes, run the command over SSH, and pull back logs or artifacts.

## Prefer Project Config Over Free-Form Notes

Keep stable remote facts in `remote-test.toml` or `remote-test.local.toml` under the project root. Put human rules in `AGENTS.md`, but do not use `AGENTS.md` as the only machine-readable source for SSH host, remote paths, environment activation, or temp-file policy.

The script searches for config files in this order:

- `remote-test.toml`
- `.codex/remote-test.toml`
- `remote-test.local.toml`
- `.codex/remote-test.local.toml`

Later files override earlier ones.

## Put These Facts In Config

Declare only the stable facts that Codex should not guess each time:

- SSH alias or host, plus optional user, port, identity file, and SSH options
- remote project directory or remote base directory
- remote environment activation details
- preferred Python executable on the remote host
- default validation mode, pullback files, and upload excludes
- remote temp root and cleanup policy

Use `remote-test.local.toml` for machine-specific or sensitive values. Keep it out of version control.

## Configure The Remote Environment

Prefer structured environment config when possible:

```toml
[remote.environment]
kind = "conda"
name = "base"
init_command = "source ~/.bashrc"
```

`kind = "venv"` and `kind = "command"` are also supported. `remote.activate_command` still works and takes precedence when present.

## Manage Remote Temp Files

The script keeps its own archives and run metadata out of `remote.project_dir` by default.

```toml
[remote.temp]
dir = "~/.codex-remote-test"
cleanup = "on-success"
```

Cleanup modes:

- `keep`: retain the per-run temp directory on the remote host
- `on-success`: delete the per-run temp directory after a successful run
- `always`: delete the per-run temp directory even when the remote command fails

The cleanup policy only applies to the script-managed temp directory. It does not delete your remote project directory or user-generated artifacts in that project directory.

## Let Codex Infer The Test Command

Prefer omitting `validation.command` when the repository has a clear validation path. The helper script can infer commands like these:

- `pwd && python --version` for `smoke`
- `python script/train.py test DIEN` for repos shaped like this DIEN project
- `python -m pytest -q` for pytest-style repositories

Use `validation.mode = "auto"` when Codex should choose the smallest meaningful repo-aware command.

## Run The Workflow

1. Read `AGENTS.md`, repository entrypoints, and data assumptions first.
2. Load `remote-test.toml` or `remote-test.local.toml` when present.
3. Prefer the lightest validation command that answers the user request.
4. Run `python skills/ssh-upload-test/scripts/remote_sync_and_test.py ...`.
5. Review local pullbacks, especially `.codex-remote-command.log` and `.codex-exit-code`.
6. Let the configured cleanup policy manage remote temp files.

## Example

```powershell
python skills/ssh-upload-test/scripts/remote_sync_and_test.py `
  --source E:\code\dien `
  --config remote-test.local.toml
```

Use `--print-only` to inspect the resolved host, temp directory, environment activation, work directory, and inferred command without uploading.

## Reuse The Reference

Load [references/remote-workflow.md](references/remote-workflow.md) for the config schema, decision rules, and troubleshooting notes.