#!/usr/bin/env python3
import argparse
import datetime
import fnmatch
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
import tomllib


DEFAULT_EXCLUDES = [
    ".git",
    ".git/*",
    ".hg",
    ".hg/*",
    ".svn",
    ".svn/*",
    ".venv",
    ".venv/*",
    "venv",
    "venv/*",
    "__pycache__",
    "__pycache__/*",
    ".pytest_cache",
    ".pytest_cache/*",
    ".mypy_cache",
    ".mypy_cache/*",
    ".ruff_cache",
    ".ruff_cache/*",
    ".codex",
    ".codex/*",
    "remote-test-artifacts",
    "remote-test-artifacts/*",
    "node_modules",
    "node_modules/*",
    "dist",
    "dist/*",
    "build",
    "build/*",
]

MACHINE_FILES = [
    ".codex-remote-command.log",
    ".codex-exit-code",
    ".codex-run-dir",
]

CONFIG_CANDIDATES = [
    "remote-test.toml",
    ".codex/remote-test.toml",
    "remote-test.local.toml",
    ".codex/remote-test.local.toml",
]

VALIDATION_MODES = ["auto", "smoke", "test-only", "train-smoke", "custom"]
CLEANUP_MODES = ["keep", "on-success", "always"]
DEFAULT_REMOTE_TEMP_DIR = "~/.codex-remote-test"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Upload local code to a remote host over SSH, optionally infer a safe validation command, and collect remote logs or artifacts."
    )
    parser.add_argument("--source", default=".", help="Local directory to upload.")
    parser.add_argument("--config", help="Optional config file. Defaults to remote-test.toml search under the source directory.")
    parser.add_argument("--host", help="SSH host, hostname, or SSH config alias.")
    parser.add_argument("--user", help="Optional SSH username override.")
    parser.add_argument("--port", type=int, help="Optional SSH port override.")
    parser.add_argument("--identity", help="Optional identity file passed to ssh/scp with -i.")
    parser.add_argument("--remote-project-dir", help="Existing remote project directory to overlay and use as the working directory.")
    parser.add_argument("--remote-base-dir", help="Optional remote base directory for isolated timestamped runs.")
    parser.add_argument("--remote-temp-dir", help="Remote temp root for uploaded archives and run metadata. Defaults to ~/.codex-remote-test or config.")
    parser.add_argument("--remote-temp-cleanup", choices=CLEANUP_MODES, help="Cleanup policy for the remote temp run directory.")
    parser.add_argument("--remote-command", help="Explicit remote command. When omitted, the script uses config or repo heuristics.")
    parser.add_argument(
        "--validation-mode",
        choices=VALIDATION_MODES,
        help="Validation strategy when --remote-command is omitted.",
    )
    parser.add_argument("--model-name", help="Model name used by repo-specific command inference, for example DIEN.")
    parser.add_argument("--python-bin", help="Remote Python executable used by inferred commands.")
    parser.add_argument("--activate-command", help="Remote environment activation command prepended to the inferred or explicit command.")
    parser.add_argument("--run-name", help="Optional run label. Defaults to <source-name>-YYYYmmdd-HHMMSS.")
    parser.add_argument("--exclude", action="append", default=[], help="Glob pattern to exclude from upload. Repeat as needed.")
    parser.add_argument("--no-default-excludes", action="store_true", help="Disable built-in exclude patterns.")
    parser.add_argument("--pullback", action="append", default=[], help="Remote file or directory to copy back after the run.")
    parser.add_argument("--pullback-dir", help="Local directory for pulled-back files and logs.")
    parser.add_argument("--local-log", help="Optional local session log path.")
    parser.add_argument("--ssh-option", action="append", default=[], help="Extra ssh/scp option passed as -o <value>. Repeat as needed.")
    parser.add_argument("--allow-password", action="store_true", help="Allow interactive password prompts. By default the script adds BatchMode=yes.")
    parser.add_argument("--keep-local-archive", action="store_true", help="Keep the local .tar.gz archive after the run.")
    parser.add_argument("--keep-remote-archive", action="store_true", help="Keep the uploaded remote archive after extraction.")
    parser.add_argument("--print-only", action="store_true", help="Resolve config and print the effective command without contacting the remote host.")
    parser.add_argument("--dry-run", action="store_true", help="Create the archive and print commands, but do not contact the remote host.")
    return parser.parse_args()


def read_text(path):
    if not os.path.isfile(path):
        return ""
    with open(path, "r", encoding="utf-8", errors="ignore") as handle:
        return handle.read()


def ensure_command(name):
    if shutil.which(name):
        return
    raise SystemExit("Required command not found on PATH: {0}".format(name))


def sanitize_name(value):
    sanitized = re.sub(r"[^A-Za-z0-9._-]+", "-", value.strip())
    sanitized = sanitized.strip("-._")
    return sanitized or "upload"


def posix_relpath(path):
    if path in ("", "."):
        return ""
    return path.replace("\\", "/")


def should_exclude(rel_path, patterns):
    rel_path = posix_relpath(rel_path)
    name = posixpath.basename(rel_path.rstrip("/"))
    for pattern in patterns:
        if fnmatch.fnmatch(rel_path, pattern):
            return True
        if fnmatch.fnmatch(name, pattern):
            return True
        if rel_path and fnmatch.fnmatch("./" + rel_path, pattern):
            return True
    return False


def create_archive(source_dir, archive_path, patterns):
    added = 0
    with tarfile.open(archive_path, "w:gz") as archive:
        for current_root, dirs, files in os.walk(source_dir):
            dirs.sort()
            files.sort()
            rel_root = os.path.relpath(current_root, source_dir)
            rel_root = "" if rel_root == "." else posix_relpath(rel_root)

            kept_dirs = []
            for directory in dirs:
                rel_path = posixpath.join(rel_root, directory) if rel_root else directory
                if should_exclude(rel_path, patterns):
                    continue
                kept_dirs.append(directory)
                archive.add(
                    os.path.join(current_root, directory),
                    arcname=rel_path,
                    recursive=False,
                )
                added += 1
            dirs[:] = kept_dirs

            for filename in files:
                rel_path = posixpath.join(rel_root, filename) if rel_root else filename
                if should_exclude(rel_path, patterns):
                    continue
                archive.add(
                    os.path.join(current_root, filename),
                    arcname=rel_path,
                    recursive=False,
                )
                added += 1
    return added


def discover_config_paths(source_dir, explicit_path=None):
    if explicit_path:
        path = explicit_path if os.path.isabs(explicit_path) else os.path.join(source_dir, explicit_path)
        return [os.path.abspath(path)]

    found = []
    for relative_path in CONFIG_CANDIDATES:
        candidate = os.path.join(source_dir, relative_path)
        if os.path.isfile(candidate):
            found.append(os.path.abspath(candidate))
    return found


def merge_dicts(base, override):
    result = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = merge_dicts(result[key], value)
        else:
            result[key] = value
    return result


def load_config(source_dir, explicit_path=None):
    config = {}
    loaded_paths = []
    for path in discover_config_paths(source_dir, explicit_path):
        with open(path, "rb") as handle:
            loaded = tomllib.load(handle)
        config = merge_dicts(config, loaded)
        loaded_paths.append(path)
    return config, loaded_paths


def nested_get(mapping, *keys):
    current = mapping
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def first_value(*values):
    for value in values:
        if value is None:
            continue
        if isinstance(value, str) and value == "":
            continue
        return value
    return None


def ensure_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def normalize_port(value):
    if value is None or value == "":
        return None
    return int(value)


def normalize_cleanup_mode(value):
    normalized = (value or "on-success").lower()
    if normalized not in CLEANUP_MODES:
        raise SystemExit("Unsupported remote temp cleanup mode: {0}".format(value))
    return normalized


def infer_model_name(source_dir, preferred=None):
    if preferred:
        return preferred

    pattern = re.compile(r"script/train\.py\s+(?:train|test)\s+([A-Za-z0-9_-]+)")
    for relative_path in ["AGENTS.md", "README.md", "run.sh"]:
        match = pattern.search(read_text(os.path.join(source_dir, relative_path)))
        if match:
            return match.group(1)
    return "DIEN"


def has_pytest_layout(source_dir):
    for relative_path in ["pytest.ini", "pyproject.toml", "tox.ini"]:
        if os.path.exists(os.path.join(source_dir, relative_path)):
            return True
    return os.path.isdir(os.path.join(source_dir, "tests"))


def detect_remote_command(source_dir, validation_mode, model_name, python_bin):
    validation_mode = validation_mode or "auto"
    python_bin = python_bin or "python"

    if validation_mode == "smoke":
        return "pwd && {0} --version".format(python_bin), "smoke"

    if os.path.exists(os.path.join(source_dir, "script", "train.py")):
        model_name = infer_model_name(source_dir, model_name)
        if validation_mode in ("auto", "test-only"):
            return "{0} script/train.py test {1}".format(python_bin, model_name), "script/train.py"
        if validation_mode == "train-smoke":
            return "{0} script/train.py train {1} 3".format(python_bin, model_name), "script/train.py"

    if has_pytest_layout(source_dir) and validation_mode in ("auto", "test-only"):
        return "{0} -m pytest -q".format(python_bin), "pytest"

    if validation_mode == "auto":
        return "pwd && {0} --version".format(python_bin), "fallback"

    raise SystemExit("Could not infer a remote command. Pass --remote-command or add [validation].command to the config.")


def resolve_activate_command(cli_activate_command, config):
    if cli_activate_command:
        return cli_activate_command

    explicit_command = nested_get(config, "remote", "activate_command")
    if explicit_command:
        return explicit_command

    env_kind = first_value(
        nested_get(config, "remote", "environment", "kind"),
        nested_get(config, "remote", "environment_type"),
    )
    if not env_kind:
        return None

    env_kind = env_kind.lower()
    if env_kind == "conda":
        env_name = first_value(
            nested_get(config, "remote", "environment", "name"),
            nested_get(config, "remote", "conda_env"),
        )
        if not env_name:
            raise SystemExit("Conda environment config requires [remote.environment].name or [remote].conda_env.")
        init_command = first_value(
            nested_get(config, "remote", "environment", "init_command"),
            nested_get(config, "remote", "conda_init_command"),
            "source ~/.bashrc",
        )
        return "{0} && conda activate {1}".format(init_command, env_name)

    if env_kind == "venv":
        activate_value = first_value(
            nested_get(config, "remote", "environment", "activate_command"),
            nested_get(config, "remote", "environment", "path"),
            nested_get(config, "remote", "venv_activate"),
        )
        if not activate_value:
            raise SystemExit("Venv config requires [remote.environment].activate_command, [remote.environment].path, or [remote].venv_activate.")
        if "activate" in activate_value:
            return "source {0}".format(activate_value)
        return "source {0}/bin/activate".format(activate_value.rstrip("/"))

    if env_kind == "command":
        env_command = nested_get(config, "remote", "environment", "command")
        if env_command:
            return env_command
        raise SystemExit("Command environment config requires [remote.environment].command.")

    raise SystemExit("Unsupported remote environment kind: {0}".format(env_kind))


def combine_commands(activate_command, base_command):
    if activate_command:
        return "{0} && {1}".format(activate_command, base_command)
    return base_command


def should_cleanup(cleanup_mode, return_code):
    if cleanup_mode == "always":
        return True
    if cleanup_mode == "on-success" and return_code == 0:
        return True
    return False


def build_target(host, user):
    if user:
        return "{0}@{1}".format(user, host)
    return host


def build_ssh_args(port, identity, allow_password, options):
    command = ["ssh"]
    if port:
        command.extend(["-p", str(port)])
    if identity:
        command.extend(["-i", os.path.expanduser(identity)])
    if not allow_password:
        command.extend(["-o", "BatchMode=yes"])
    for option in options:
        command.extend(["-o", option])
    return command


def build_scp_args(port, identity, allow_password, options):
    command = ["scp"]
    if port:
        command.extend(["-P", str(port)])
    if identity:
        command.extend(["-i", os.path.expanduser(identity)])
    if not allow_password:
        command.extend(["-o", "BatchMode=yes"])
    for option in options:
        command.extend(["-o", option])
    return command


def render_command(parts):
    return " ".join(subprocess.list2cmdline([part]) for part in parts)


def run_command(command, log_handle, stdin_text=None, allow_failure=False, dry_run=False):
    print("$ {0}".format(render_command(command)))
    if log_handle:
        log_handle.write("$ {0}\n".format(render_command(command)))
        log_handle.flush()
    if dry_run:
        return 0

    process = subprocess.Popen(
        command,
        stdin=subprocess.PIPE if stdin_text is not None else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        bufsize=0,
    )

    if stdin_text is not None:
        process.stdin.write(stdin_text.encode("utf-8"))
        process.stdin.close()

    while True:
        raw_line = process.stdout.readline()
        if not raw_line:
            break
        line = raw_line.decode("utf-8", errors="replace")
        sys.stdout.write(line)
        if log_handle:
            log_handle.write(line)
    process.stdout.close()
    return_code = process.wait()

    if log_handle:
        log_handle.write("[exit-code] {0}\n".format(return_code))
        log_handle.flush()

    if return_code != 0 and not allow_failure:
        raise subprocess.CalledProcessError(return_code, command)
    return return_code


def remote_setup_script():
    return """set -euo pipefail
expand_remote_home() {
  case "$1" in
    "~") printf '%s\\n' "$HOME" ;;
    "~/"*) printf '%s/%s\\n' "$HOME" "${1#~/}" ;;
    *) printf '%s\\n' "$1" ;;
  esac
}
work_dir="$(expand_remote_home "$1")"
archive_dir="$(expand_remote_home "$2")"
run_temp_dir="$(expand_remote_home "$3")"
mkdir -p "$work_dir" "$archive_dir" "$run_temp_dir"
"""


def remote_run_script(remote_command):
    template = """set -euo pipefail
expand_remote_home() {
  case "$1" in
    "~") printf '%s\\n' "$HOME" ;;
    "~/"*) printf '%s/%s\\n' "$HOME" "${1#~/}" ;;
    *) printf '%s\\n' "$1" ;;
  esac
}
work_dir="$(expand_remote_home "$1")"
archive_path="$(expand_remote_home "$2")"
keep_remote_archive="$3"
run_temp_dir="$(expand_remote_home "$4")"

if ! command -v tar >/dev/null 2>&1; then
  echo "Remote tar is required but was not found." >&2
  exit 127
fi

mkdir -p "$work_dir" "$run_temp_dir"
tar -xzf "$archive_path" -C "$work_dir"
if [ "$keep_remote_archive" != "1" ]; then
  rm -f "$archive_path"
fi

cd "$work_dir"
cat > "$run_temp_dir/.codex-remote-command.sh" <<'__CODEX_REMOTE_COMMAND__'
#!/usr/bin/env bash
set -euo pipefail
__REMOTE_COMMAND__
__CODEX_REMOTE_COMMAND__
chmod +x "$run_temp_dir/.codex-remote-command.sh"

status=0
bash "$run_temp_dir/.codex-remote-command.sh" 2>&1 | tee "$run_temp_dir/.codex-remote-command.log" || status=${PIPESTATUS[0]}
printf '%s\\n' "$status" > "$run_temp_dir/.codex-exit-code"
printf '%s\\n' "$work_dir" > "$run_temp_dir/.codex-run-dir"
exit "$status"
"""
    return template.replace("__REMOTE_COMMAND__", remote_command)


def remote_cleanup_script():
    return """set -euo pipefail
expand_remote_home() {
  case "$1" in
    "~") printf '%s\\n' "$HOME" ;;
    "~/"*) printf '%s/%s\\n' "$HOME" "${1#~/}" ;;
    *) printf '%s\\n' "$1" ;;
  esac
}
run_temp_dir="$(expand_remote_home "$1")"
archive_dir="$(expand_remote_home "$2")"
runs_dir="$(expand_remote_home "$3")"
temp_root="$(expand_remote_home "$4")"

prune_if_empty() {
  if [ -d "$1" ] && [ -z "$(ls -A "$1" 2>/dev/null)" ]; then
    rmdir "$1" || true
  fi
}

if [ -d "$run_temp_dir" ]; then
  rm -rf "$run_temp_dir"
fi

prune_if_empty "$archive_dir"
prune_if_empty "$runs_dir"
prune_if_empty "$temp_root"
"""


def remote_path_for_scp(path):
    return path.replace("\\", "/")


def pullback_label(item):
    cleaned = item.replace("\\", "/").rstrip("/")
    if cleaned.startswith("~/"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("/"):
        cleaned = cleaned[1:]
    cleaned = cleaned.replace("/", "__")
    return cleaned or "artifact"


def resolve_remote_item(work_dir, item):
    item = item.replace("\\", "/")
    if item.startswith("/") or item.startswith("~/"):
        return item
    return "{0}/{1}".format(work_dir.rstrip("/"), item.lstrip("/"))


def resolve_settings(args, config, source_dir):
    host = first_value(args.host, nested_get(config, "ssh", "host"))
    if not host:
        raise SystemExit("Remote host is required. Pass --host or define [ssh].host in the config.")

    user = first_value(args.user, nested_get(config, "ssh", "user"))
    port = normalize_port(first_value(args.port, nested_get(config, "ssh", "port")))
    identity = first_value(args.identity, nested_get(config, "ssh", "identity"))
    ssh_options = ensure_list(nested_get(config, "ssh", "options")) + list(args.ssh_option)

    remote_project_dir = first_value(args.remote_project_dir, nested_get(config, "remote", "project_dir"))
    remote_base_dir = first_value(args.remote_base_dir, nested_get(config, "remote", "base_dir"))
    if remote_project_dir:
        work_dir = remote_project_dir
        mode = "overlay"
    elif remote_base_dir:
        source_name = os.path.basename(source_dir.rstrip("\\/")) or "workspace"
        timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        run_name = args.run_name or "{0}-{1}".format(sanitize_name(source_name), timestamp)
        work_dir = posixpath.join(remote_base_dir.rstrip("/"), run_name)
        mode = "isolated"
    else:
        raise SystemExit("Remote working directory is required. Define [remote].project_dir, [remote].base_dir, or pass the CLI equivalent.")

    remote_temp_dir = first_value(
        args.remote_temp_dir,
        nested_get(config, "remote", "temp", "dir"),
        nested_get(config, "remote", "temp_dir"),
        DEFAULT_REMOTE_TEMP_DIR,
    )
    remote_temp_cleanup = normalize_cleanup_mode(
        first_value(
            args.remote_temp_cleanup,
            nested_get(config, "remote", "temp", "cleanup"),
            nested_get(config, "remote", "temp_cleanup"),
            "on-success",
        )
    )

    python_bin = first_value(args.python_bin, nested_get(config, "remote", "python"), "python")
    activate_command = resolve_activate_command(args.activate_command, config)
    validation_mode = first_value(args.validation_mode, nested_get(config, "validation", "mode"), "auto")
    model_name = first_value(args.model_name, nested_get(config, "validation", "default_model"))
    explicit_command = first_value(args.remote_command, nested_get(config, "validation", "command"))

    if explicit_command:
        base_command = explicit_command
        command_source = "explicit"
    else:
        base_command, command_source = detect_remote_command(source_dir, validation_mode, model_name, python_bin)

    remote_command = combine_commands(activate_command, base_command)
    excludes = list(args.exclude) + ensure_list(nested_get(config, "validation", "exclude"))
    pullback = ensure_list(nested_get(config, "validation", "pullback")) + list(args.pullback)

    return {
        "host": host,
        "user": user,
        "port": port,
        "identity": identity,
        "ssh_options": ssh_options,
        "work_dir": work_dir,
        "mode": mode,
        "remote_temp_dir": remote_temp_dir,
        "remote_temp_cleanup": remote_temp_cleanup,
        "python_bin": python_bin,
        "validation_mode": validation_mode,
        "model_name": model_name,
        "base_command": base_command,
        "remote_command": remote_command,
        "command_source": command_source,
        "exclude": excludes,
        "pullback": pullback,
    }


def main():
    args = parse_args()
    source_dir = os.path.abspath(args.source)
    if not os.path.isdir(source_dir):
        raise SystemExit("Source directory does not exist: {0}".format(source_dir))

    config, loaded_paths = load_config(source_dir, args.config)
    settings = resolve_settings(args, config, source_dir)

    ensure_command("ssh")
    ensure_command("scp")

    source_name = os.path.basename(source_dir.rstrip("\\/")) or "workspace"
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    run_name = args.run_name or "{0}-{1}".format(sanitize_name(source_name), timestamp)
    target = build_target(settings["host"], settings["user"])

    pullback_dir = os.path.abspath(args.pullback_dir or os.path.join("remote-test-artifacts", run_name))
    if not os.path.isdir(pullback_dir):
        os.makedirs(pullback_dir)
    local_log_path = os.path.abspath(args.local_log or os.path.join(pullback_dir, "session.log"))

    patterns = list(settings["exclude"])
    if not args.no_default_excludes:
        patterns = DEFAULT_EXCLUDES + patterns

    remote_temp_root = settings["remote_temp_dir"].rstrip("/")
    remote_archive_dir = posixpath.join(remote_temp_root, "archives")
    remote_runs_dir = posixpath.join(remote_temp_root, "runs")
    remote_run_temp_dir = posixpath.join(remote_runs_dir, run_name)
    remote_archive_name = "{0}.tar.gz".format(run_name)
    remote_archive_path = posixpath.join(remote_archive_dir, remote_archive_name)
    archive_path = os.path.join(pullback_dir, "{0}.upload.tar.gz".format(run_name))
    if os.path.exists(archive_path):
        os.remove(archive_path)

    print("Loaded config files: {0}".format(", ".join(loaded_paths) if loaded_paths else "none"))
    print("Remote host: {0}".format(target))
    print("Remote work dir: {0}".format(settings["work_dir"]))
    print("Remote temp root: {0}".format(settings["remote_temp_dir"]))
    print("Remote temp run dir: {0}".format(remote_run_temp_dir))
    print("Remote temp cleanup: {0}".format(settings["remote_temp_cleanup"]))
    print("Validation mode: {0}".format(settings["validation_mode"]))
    print("Base remote command ({0}): {1}".format(settings["command_source"], settings["base_command"]))
    print("Effective remote command: {0}".format(settings["remote_command"]))

    if args.print_only:
        return

    try:
        file_count = create_archive(source_dir, archive_path, patterns)
        with open(local_log_path, "w", encoding="utf-8") as log_handle:
            log_handle.write("source_dir={0}\n".format(source_dir))
            log_handle.write("run_name={0}\n".format(run_name))
            log_handle.write("target={0}\n".format(target))
            log_handle.write("work_dir={0}\n".format(settings["work_dir"]))
            log_handle.write("remote_temp_root={0}\n".format(settings["remote_temp_dir"]))
            log_handle.write("remote_temp_run_dir={0}\n".format(remote_run_temp_dir))
            log_handle.write("remote_temp_cleanup={0}\n".format(settings["remote_temp_cleanup"]))
            log_handle.write("validation_mode={0}\n".format(settings["validation_mode"]))
            log_handle.write("command_source={0}\n".format(settings["command_source"]))
            log_handle.write("remote_command={0}\n".format(settings["remote_command"]))
            log_handle.write("pullback_dir={0}\n".format(pullback_dir))
            log_handle.write("archived_entries={0}\n".format(file_count))
            log_handle.flush()

            print("Created archive with {0} entries: {1}".format(file_count, archive_path))
            print("Local session log: {0}".format(local_log_path))

            ssh_base = build_ssh_args(settings["port"], settings["identity"], args.allow_password, settings["ssh_options"])
            scp_base = build_scp_args(settings["port"], settings["identity"], args.allow_password, settings["ssh_options"])

            setup_command = ssh_base + [
                target,
                "bash",
                "-s",
                "--",
                settings["work_dir"],
                remote_archive_dir,
                remote_run_temp_dir,
            ]
            run_command(setup_command, log_handle, stdin_text=remote_setup_script(), dry_run=args.dry_run)

            upload_command = scp_base + [archive_path, "{0}:{1}".format(target, remote_path_for_scp(remote_archive_path))]
            run_command(upload_command, log_handle, dry_run=args.dry_run)

            keep_remote_archive = "1" if args.keep_remote_archive else "0"
            remote_command = ssh_base + [
                target,
                "bash",
                "-s",
                "--",
                settings["work_dir"],
                remote_archive_path,
                keep_remote_archive,
                remote_run_temp_dir,
            ]
            remote_return_code = run_command(
                remote_command,
                log_handle,
                stdin_text=remote_run_script(settings["remote_command"]),
                allow_failure=True,
                dry_run=args.dry_run,
            )

            pullback_pairs = []
            seen_remote_items = set()

            for item in MACHINE_FILES:
                remote_item = posixpath.join(remote_run_temp_dir.rstrip("/"), item)
                key = (item, remote_item)
                if key not in seen_remote_items:
                    pullback_pairs.append((item, remote_item))
                    seen_remote_items.add(key)

            for item in settings["pullback"]:
                remote_item = resolve_remote_item(settings["work_dir"], item)
                key = (item, remote_item)
                if key not in seen_remote_items:
                    pullback_pairs.append((item, remote_item))
                    seen_remote_items.add(key)

            for item, remote_item in pullback_pairs:
                local_target = os.path.join(pullback_dir, pullback_label(item))
                local_parent = os.path.dirname(local_target)
                if local_parent and not os.path.isdir(local_parent):
                    os.makedirs(local_parent)
                pull_command = scp_base + ["-r", "{0}:{1}".format(target, remote_path_for_scp(remote_item)), local_target]
                pull_code = run_command(pull_command, log_handle, allow_failure=True, dry_run=args.dry_run)
                if pull_code != 0:
                    print("Warning: could not pull back {0}".format(item))

            cleanup_needed = should_cleanup(settings["remote_temp_cleanup"], remote_return_code)
            if cleanup_needed:
                cleanup_command = ssh_base + [
                    target,
                    "bash",
                    "-s",
                    "--",
                    remote_run_temp_dir,
                    remote_archive_dir,
                    remote_runs_dir,
                    settings["remote_temp_dir"],
                ]
                cleanup_return_code = run_command(
                    cleanup_command,
                    log_handle,
                    stdin_text=remote_cleanup_script(),
                    allow_failure=True,
                    dry_run=args.dry_run,
                )
                if cleanup_return_code != 0:
                    print("Warning: remote temp cleanup failed")

            print("Artifacts directory: {0}".format(pullback_dir))
            print("Remote command exit code: {0}".format(remote_return_code))

            if remote_return_code != 0:
                raise SystemExit(remote_return_code)
    finally:
        if args.keep_local_archive:
            print("Kept local archive: {0}".format(archive_path))
        elif os.path.exists(archive_path):
            os.remove(archive_path)


if __name__ == "__main__":
    main()