#!/usr/bin/env python3
"""Create, seal, and list mock tests. Standard library only.

  python3 tools/mock.py new <format> <slug> [--minutes N] [--title T] [--assistant weak|on|off]
      Copy formats/<format>/template/ into mocks/<today>-<format>-<slug>/ and fill placeholders.
  python3 tools/mock.py seal <mock_dir>
      git init the mock, commit the starting state, tag it `starter`, and make
      the format's read-only files read-only.
  python3 tools/mock.py list
      Show every mock, its format, and whether it is sealed.
  python3 tools/mock.py encode <notes.json> <out.b64>
  python3 tools/mock.py decode <file.b64>
      gzip+base64 examiner notes (level plans, planted-bug lists). This guards
      against accidental peeking only; it is not security.
"""

import argparse
import base64
import datetime
import gzip
import json
import shutil
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMATS = ROOT / "formats"
MOCKS = ROOT / "mocks"

DEFAULT_MINUTES = {"progressive": 90, "codebase-repo": 60, "lld": 45, "debugging": 45}

# Files each format marks read-only after sealing (relative globs).
READ_ONLY = {
    "codebase-repo": ["README.md", "server/tests/**/*", "client/src/__tests__/**/*"],
}

COMMIT_TRAILER = "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def formats():
    return sorted(p.name for p in FORMATS.iterdir() if (p / "template").is_dir())


def fill_placeholders(dest: Path, values: dict) -> None:
    for path in dest.rglob("*"):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        new = text
        for key, value in values.items():
            new = new.replace("{{" + key + "}}", value)
        if new != text:
            path.write_text(new, encoding="utf-8")


def cmd_new(args) -> int:
    if args.format not in formats():
        print(f"unknown format {args.format!r}; choose one of: {', '.join(formats())}")
        return 1
    slug = args.slug.strip().lower().replace(" ", "-")
    today = datetime.date.today().isoformat()
    dest = MOCKS / f"{today}-{args.format}-{slug}"
    if dest.exists():
        print(f"{dest.relative_to(ROOT)} already exists; pick another slug (never reuse a mock folder)")
        return 1
    shutil.copytree(FORMATS / args.format / "template", dest)
    fill_placeholders(dest, {
        "SLUG": slug,
        "TITLE": args.title or slug.replace("-", " ").title(),
        "DATE": today,
        "FORMAT": args.format,
        "MINUTES": str(args.minutes or DEFAULT_MINUTES.get(args.format, 60)),
        "ASSISTANT": args.assistant,
    })
    print(dest.relative_to(ROOT))
    return 0


def git(mock: Path, *argv: str) -> None:
    subprocess.run(["git", *argv], cwd=mock, check=True)


def cmd_seal(args) -> int:
    mock = Path(args.mock).resolve()
    if not mock.is_dir() or mock.parent != MOCKS:
        print(f"{args.mock} is not a folder under mocks/")
        return 1
    if (mock / ".git").exists():
        tags = subprocess.run(["git", "tag", "--list", "starter"], cwd=mock,
                              capture_output=True, text=True).stdout.strip()
        if tags:
            print(f"{mock.name} is already sealed (tag `starter` exists)")
            return 1
    else:
        git(mock, "init", "-q")
    ident = []
    probe = subprocess.run(["git", "config", "user.email"], cwd=mock, capture_output=True, text=True)
    if not probe.stdout.strip():
        ident = ["-c", "user.name=codebasePrac", "-c", "user.email=mock@codebaseprac.local"]
    git(mock, "add", "-A")
    git(mock, *ident, "commit", "-q", "-m", f"Starting state: {mock.name}\n\n{COMMIT_TRAILER}")
    git(mock, "tag", "starter")

    fmt = next((f for f in formats() if mock.name[11:].startswith(f + "-")), None)
    locked = []
    for pattern in READ_ONLY.get(fmt, []):
        for path in mock.glob(pattern):
            if path.is_file():
                path.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
                locked.append(str(path.relative_to(mock)))
    print(f"sealed {mock.name}: committed and tagged `starter`")
    if locked:
        print(f"read-only: {', '.join(sorted(locked))}")
    return 0


def cmd_list(args) -> int:
    if not MOCKS.exists() or not any(MOCKS.iterdir()):
        print("no mocks yet")
        return 0
    for mock in sorted(p for p in MOCKS.iterdir() if p.is_dir()):
        fmt = next((f for f in formats() if mock.name[11:].startswith(f + "-")), "?")
        sealed = (mock / ".git").exists()
        reviewed = (mock / "REVIEW.md").exists()
        state = "reviewed" if reviewed else ("sealed" if sealed else "not sealed")
        print(f"{mock.name:60} {fmt:15} {state}")
    return 0


def cmd_encode(args) -> int:
    data = json.loads(Path(args.src).read_text(encoding="utf-8"))
    raw = json.dumps(data).encode("utf-8")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(base64.b64encode(gzip.compress(raw)).decode("ascii") + "\n", encoding="ascii")
    print(f"wrote {out}")
    return 0


def cmd_decode(args) -> int:
    raw = gzip.decompress(base64.b64decode(Path(args.src).read_text(encoding="ascii").strip()))
    print(json.dumps(json.loads(raw), indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("new")
    p.add_argument("format")
    p.add_argument("slug")
    p.add_argument("--minutes", type=int)
    p.add_argument("--title")
    p.add_argument("--assistant", choices=["weak", "on", "off"], default="weak")
    p.set_defaults(func=cmd_new)

    p = sub.add_parser("seal")
    p.add_argument("mock")
    p.set_defaults(func=cmd_seal)

    sub.add_parser("list").set_defaults(func=cmd_list)

    p = sub.add_parser("encode")
    p.add_argument("src")
    p.add_argument("out")
    p.set_defaults(func=cmd_encode)

    p = sub.add_parser("decode")
    p.add_argument("src")
    p.set_defaults(func=cmd_decode)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
