#!/usr/bin/env bash
# Local/offline installer and small GitHub bootstrap; compatible with macOS Bash 3.2.
set -euo pipefail

repo='ChrisCollinDev/fabrico-astro-collections'
ref='main'
remote_requested=0
explicit_source=''
forward=()

usage() {
  cat <<'HELP'
Fabrico Astro Collections installer

Local:  bash install.sh --target both --project /path/to/project
Remote: curl -fsSL https://raw.githubusercontent.com/ChrisCollinDev/fabrico-astro-collections/main/install.sh | bash -s -- --target both --project .

Options:
  --target codex|claude|both  Agent destination (default: both)
  --project DIR             Existing project (default: current directory)
  --global                  Current user's ~/.agents and ~/.claude directories
  --dry-run                 Check and print changes without writing
  --update                  Update a managed, unmodified installation
  --uninstall               Remove only unmodified skills owned by this collection
  --status                  Inspect without writing
  --source DIR              Use a local collection root, including when piped
  --repo OWNER/REPO          Fetch from this GitHub repository
  --ref BRANCH|TAG|SHA       Fetch this Git reference (default: main)
  --help                    Show this help

Explicit --repo or --ref forces a download. Without them, a local install.sh
uses its own collection offline. --source cannot be combined with --repo/--ref.
Requires Python 3.10+; remote installation also requires curl. No sudo or git.
Existing custom files are never overwritten. Save local edits before update/removal.
HELP
}

fail() { printf 'Installation stopped: %s\n' "$*" >&2; exit 2; }

while [ "$#" -gt 0 ]; do
  case "$1" in
    --help|-h) usage; exit 0 ;;
    --repo|--ref|--source)
      [ "$#" -ge 2 ] && [ -n "$2" ] || fail "Missing value for $1"
      case "$1" in
        --repo) repo=$2; remote_requested=1 ;;
        --ref) ref=$2; remote_requested=1 ;;
        --source) explicit_source=$2 ;;
      esac
      shift 2 ;;
    --repo=*) repo=${1#--repo=}; remote_requested=1; shift ;;
    --ref=*) ref=${1#--ref=}; remote_requested=1; shift ;;
    --source=*) explicit_source=${1#--source=}; shift ;;
    --target|--project)
      [ "$#" -ge 2 ] && [ -n "$2" ] || fail "Missing value for $1"
      forward+=("$1" "$2"); shift 2 ;;
    --target=*|--project=*|--global|--dry-run|--update|--uninstall|--status)
      forward+=("$1"); shift ;;
    *) fail "Unknown argument: $1 (use --help)" ;;
  esac
done

command -v python3 >/dev/null 2>&1 || fail 'Python 3.10+ is required. Install Python, then rerun this command.'
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' || fail 'Python 3.10+ is required.'
[ -n "$explicit_source" ] && [ "$remote_requested" -eq 1 ] && fail '--source cannot be combined with --repo or --ref'

source_root=''
if [ -n "$explicit_source" ]; then
  source_root=$explicit_source
elif [ "$remote_requested" -eq 0 ] && [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  candidate=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
  if [ -f "$candidate/collection.json" ] && [ -f "$candidate/scripts/install.py" ]; then
    source_root=$candidate
  fi
fi

if [ -n "$source_root" ]; then
  [ -f "$source_root/collection.json" ] && [ -f "$source_root/scripts/install.py" ] || fail 'The local source is not a complete collection'
  exec python3 "$source_root/scripts/install.py" --source "$source_root" ${forward[@]+"${forward[@]}"}
fi

[[ "$repo" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*$ ]] || fail 'Use --repo OWNER/REPO'
[ -n "$ref" ] || fail 'The Git reference must not be empty'
command -v curl >/dev/null 2>&1 || fail 'Remote installation requires curl'
umask 077
download_dir=$(mktemp -d "${TMPDIR:-/tmp}/fabrico-astro.XXXXXXXX") || fail 'Cannot create a temporary directory'
cleanup() { rm -rf -- "$download_dir"; }
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
encoded_ref=$(python3 -c 'import sys,urllib.parse; print(urllib.parse.quote(sys.argv[1], safe=""))' "$ref")
printf 'Downloading %s at %s...\n' "$repo" "$ref"
curl --fail --silent --show-error --location --proto '=https' --tlsv1.2 \
  --retry 2 --connect-timeout 15 --max-time 120 \
  "https://codeload.github.com/$repo/tar.gz/$encoded_ref" -o "$download_dir/source.tar.gz"

# Extract only regular files/directories into a fresh private directory. No tar
# path traversal, symlink, hardlink, device, duplicate-path or multi-root entries.
python3 - "$download_dir/source.tar.gz" "$download_dir/extracted" <<'PY'
import pathlib, shutil, sys, tarfile
archive, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
try:
    out.mkdir()
    with tarfile.open(archive, "r:gz") as tar:
        members = tar.getmembers()
        if len(members) > 5000 or sum(m.size for m in members) > 64 * 1024 * 1024:
            raise ValueError("Archive exceeds collection size limits")
        names, roots = set(), set()
        for m in members:
            value = m.name.rstrip("/")
            parts = value.split("/")
            if (not value or "\\" in value or value.startswith("/")
                    or any(p in ("", ".", "..") for p in parts)
                    or value in names or not (m.isdir() or m.isfile())):
                raise ValueError("Unsafe or duplicate archive member: " + m.name)
            names.add(value)
            roots.add(parts[0])
        if len(roots) != 1:
            raise ValueError("Expected exactly one archive root")
        for m in members:
            dest = out.joinpath(*m.name.rstrip("/").split("/"))
            if m.isdir():
                dest.mkdir(parents=True, exist_ok=True)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                with tar.extractfile(m) as src, dest.open("xb") as dst:
                    shutil.copyfileobj(src, dst)
                dest.chmod(0o755 if m.mode & 0o111 else 0o644)
        root = out / next(iter(roots))
        if not (root / "collection.json").is_file() or not (root / "scripts/install.py").is_file():
            raise ValueError("Archive is missing the collection installer")
        (out.parent / "source-root.txt").write_text(str(root), encoding="utf-8")
except (OSError, ValueError, tarfile.TarError) as exc:
    print("Installation stopped: " + str(exc), file=sys.stderr)
    sys.exit(2)
PY
source_root=$(cat "$download_dir/source-root.txt")
python3 "$source_root/scripts/install.py" --source "$source_root" ${forward[@]+"${forward[@]}"}
