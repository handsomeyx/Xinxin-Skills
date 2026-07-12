#!/usr/bin/env python3
"""
Push content to a GitHub repository.

Clones (or pulls) the target repo to a temp working dir, syncs the specified
content into the repo root (preserving the source folder/file name), commits,
and pushes back to origin.

Usage:
    python push_to_github.py --content <path> --repo <url> [--message <msg>] [--work-dir <dir>]

The script is deterministic and prints clear status at each step. Exit code
is non-zero on any failure.
"""

import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd, cwd=None, check=True):
    """Run a command, returning CompletedProcess. Exits on failure when check=True."""
    result = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and result.returncode != 0:
        print(f"[FAIL] Command: {' '.join(cmd)}", file=sys.stderr)
        if result.stdout.strip():
            print(f"  stdout: {result.stdout.strip()}", file=sys.stderr)
        if result.stderr.strip():
            print(f"  stderr: {result.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    return result


def clone_or_pull(repo_url, work_dir):
    """Clone the repo if work_dir has no .git, otherwise pull."""
    git_dir = work_dir / ".git"
    if git_dir.exists():
        print(f"[INFO] Repo already cloned at {work_dir}, pulling latest...")
        run(["git", "pull", "--rebase", "--autostash"], cwd=work_dir)
    else:
        work_dir.mkdir(parents=True, exist_ok=True)
        print(f"[INFO] Cloning {repo_url}...")
        run(["git", "clone", repo_url, str(work_dir)])
    return work_dir


def sync_content(content_path, repo_dir):
    """Copy content (file or folder) into repo root, preserving the source name.

    Excludes nested .git directories and common junk to avoid repo-in-repo
    and accidental commits of caches.
    """
    content_path = Path(content_path).resolve()
    if not content_path.exists():
        print(f"[FAIL] Content path does not exist: {content_path}", file=sys.stderr)
        sys.exit(1)

    target = repo_dir / content_path.name

    JUNK_DIRS = {".git", "__pycache__", "node_modules", ".DS_Store", ".idea", ".vscode"}

    def ignore_pattern(directory, names):
        return [n for n in names if n in JUNK_DIRS]

    if content_path.is_dir():
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(content_path, target, ignore=ignore_pattern)
    else:
        shutil.copy2(content_path, target)

    print(f"[OK] Synced {content_path.name} -> {target.relative_to(repo_dir)}")
    return target


def detect_change_type(repo_dir):
    """Return ('add', n) or ('update', n) or ('none', 0) based on git status."""
    result = run(["git", "status", "--porcelain"], cwd=repo_dir)
    lines = [l for l in result.stdout.strip().splitlines() if l.strip()]
    untracked = [l for l in lines if l.startswith("??")]
    modified = [l for l in lines if not l.startswith("??")]
    if not lines:
        return ("none", 0)
    if untracked and not modified:
        return ("add", len(untracked))
    if modified and not untracked:
        return ("update", len(modified))
    return ("update", len(lines))


def commit_and_push(repo_dir, message):
    """Stage all, commit with message, push to origin <current-branch>."""
    run(["git", "add", "-A"], cwd=repo_dir)

    change_type, count = detect_change_type(repo_dir)
    if change_type == "none":
        print("[INFO] No changes to commit (content identical to repo).")
        return False

    branch_res = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=repo_dir)
    branch = branch_res.stdout.strip()

    run(["git", "commit", "-m", message], cwd=repo_dir)
    print(f"[OK] Committed ({change_type}, {count} file(s)): {message}")

    run(["git", "push", "origin", branch], cwd=repo_dir)
    print(f"[OK] Pushed to origin/{branch}")
    return True


def get_default_work_dir(repo_url):
    """Persistent temp dir keyed by repo URL hash, so repeated pushes reuse the clone."""
    repo_hash = hashlib.md5(repo_url.encode("utf-8")).hexdigest()[:8]
    return Path(tempfile.gettempdir()) / f"github-push-{repo_hash}"


def main():
    parser = argparse.ArgumentParser(
        description="Push content to a GitHub repository."
    )
    parser.add_argument("--content", required=True, help="Path to file or folder to push")
    parser.add_argument("--repo", required=True, help="GitHub repository URL")
    parser.add_argument("--message", help="Commit message (required for commit mode)")
    parser.add_argument(
        "--work-dir",
        help="Working directory for clone (default: persistent temp dir)",
    )
    parser.add_argument(
        "--prepare",
        action="store_true",
        help="Only clone/pull and sync, then print change summary. No commit/push.",
    )
    args = parser.parse_args()

    work_dir = Path(args.work_dir) if args.work_dir else get_default_work_dir(args.repo)

    # Phase 1: clone/pull + sync
    clone_or_pull(args.repo, work_dir)
    sync_content(args.content, work_dir)

    change_type, count = detect_change_type(work_dir)
    if change_type == "none":
        print("[INFO] No changes detected after sync. Nothing to push.")
        return

    print(f"[INFO] Change type: {change_type} ({count} file(s))")

    if args.prepare:
        # Just report; let caller decide on the message
        return

    if not args.message:
        print("[FAIL] --message is required when not using --prepare.", file=sys.stderr)
        sys.exit(1)

    commit_and_push(work_dir, args.message)


if __name__ == "__main__":
    main()
