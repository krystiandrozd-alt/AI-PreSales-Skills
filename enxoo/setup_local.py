#!/usr/bin/env python3
"""Local setup helper for the Enxoo fork of the `presales` plugin.

Standard library only. No network. Never writes inside the repository: it writes only the
deals-library setting in the user's home folder and the deal folders the user asks for.
Existing files are never overwritten.

    python3 enxoo/setup_local.py check
    python3 enxoo/setup_local.py config --deals-root "C:/Users/me/OneDrive/Deals"
    python3 enxoo/setup_local.py new-deal --account "Acme Telecom" --deal "Wholesale CPQ"
    python3 enxoo/setup_local.py --self-test

Exit codes: 0 ok · 1 a check or an action failed · 2 usage error.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
CONFIG_NAME = "discovery-transformer.json"

# Sub-folders of a deal, as documented in
# skills/discovery-transformer/references/folder-naming.md
DEAL_SUBFOLDERS = (
    "20_sales_discovery",
    "30_functional_discovery",
    "40_meetings_and_demos",
    "50_commercial",
    "opportunity_artifacts",
    "rfx",
)

# Characters Windows does not allow in a file or folder name.
_FORBIDDEN = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


def config_path(home: Path | None = None) -> Path:
    return (home or Path.home()) / ".claude" / CONFIG_NAME


def safe_name(text: str) -> str:
    """Return a folder-safe version of a name, or raise ValueError."""
    cleaned = _FORBIDDEN.sub(" ", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    if not cleaned:
        raise ValueError(f"name is empty after removing unsupported characters: {text!r}")
    if cleaned[0] == "_" or cleaned[0].isdigit():
        # The folder matcher ignores names that start with "_" or a digit.
        raise ValueError(
            f"name must not start with '_' or a digit (the folder matcher skips it): {text!r}"
        )
    return cleaned


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------

def find_soffice() -> str | None:
    for exe in ("soffice", "libreoffice"):
        hit = shutil.which(exe)
        if hit:
            return hit
    candidates = [
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "LibreOffice" / "program" / "soffice.exe",
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "LibreOffice" / "program" / "soffice.exe",
        Path("/Applications/LibreOffice.app/Contents/MacOS/soffice"),
    ]
    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return None


def run_check(home: Path | None = None) -> list[tuple[str, str, str]]:
    """Return rows of (item, state, note). state is OK, MISSING or INFO."""
    rows: list[tuple[str, str, str]] = []

    def tool(name: str, found: str | None, needed_for: str) -> None:
        rows.append((name, "OK" if found else "MISSING", found or f"needed for: {needed_for}"))

    tool("git", shutil.which("git"), "installing the plugin from GitHub")
    tool("claude (Claude Code)", shutil.which("claude"), "terminal use; not needed in the desktop app")
    tool("uv", shutil.which("uv"), "Word, PowerPoint, Excel, diagrams, file conversion")
    tool("LibreOffice", find_soffice(), "finishing the Opportunity Scoping Document Word file")

    cfg = config_path(home)
    if cfg.is_file():
        try:
            data = json.loads(cfg.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            rows.append(("deals library setting", "MISSING", f"{cfg} cannot be read: {exc}"))
        else:
            root = data.get("deals_root") or data.get("accounts_root")
            if root and Path(root).expanduser().is_dir():
                rows.append(("deals library setting", "OK", str(root)))
            elif root:
                rows.append(("deals library setting", "MISSING", f"folder does not exist: {root}"))
            else:
                rows.append(("deals library setting", "MISSING", f"no deals_root in {cfg}"))
    else:
        rows.append(("deals library setting", "MISSING", "run: config --deals-root <folder>"))

    about = TEMPLATES / "about-us.md"
    todo = about.read_text(encoding="utf-8").count("TODO") if about.is_file() else -1
    if todo == 0:
        rows.append(("About us block", "OK", str(about)))
    elif todo > 0:
        rows.append(("About us block", "MISSING", f"{todo} TODO entries left in {about}"))
    else:
        rows.append(("About us block", "MISSING", f"file not found: {about}"))

    rows.append(("Chromium for diagrams", "INFO", "not checked here; first diagram run: playwright install chromium"))
    return rows


# ---------------------------------------------------------------------------
# config
# ---------------------------------------------------------------------------

def write_config(deals_root: Path, home: Path | None = None) -> Path:
    """Create the deals root and store it. Other keys in the file are kept."""
    deals_root = deals_root.expanduser().resolve()
    deals_root.mkdir(parents=True, exist_ok=True)
    cfg = config_path(home)
    data: dict = {}
    if cfg.is_file():
        try:
            loaded = json.loads(cfg.read_text(encoding="utf-8"))
        except ValueError as exc:
            raise ValueError(f"{cfg} is not valid JSON; fix or remove it first ({exc})") from exc
        if not isinstance(loaded, dict):
            raise ValueError(f"{cfg} does not hold a JSON object; fix or remove it first")
        data = loaded
    data["deals_root"] = deals_root.as_posix()
    cfg.parent.mkdir(parents=True, exist_ok=True)
    cfg.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cfg


def read_deals_root(home: Path | None = None) -> Path | None:
    cfg = config_path(home)
    if not cfg.is_file():
        return None
    try:
        data = json.loads(cfg.read_text(encoding="utf-8"))
    except ValueError:
        return None
    root = data.get("deals_root") or data.get("accounts_root") if isinstance(data, dict) else None
    return Path(root).expanduser() if root else None


# ---------------------------------------------------------------------------
# new-deal
# ---------------------------------------------------------------------------

def about_us_block(templates: Path = TEMPLATES) -> str:
    """Return the text inside the first code block of about-us.md."""
    text = (templates / "about-us.md").read_text(encoding="utf-8")
    match = re.search(r"```\n(.*?)\n```", text, flags=re.S)
    if not match:
        raise ValueError("about-us.md has no code block with the About us text")
    return match.group(1).strip()


def render(template: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def create_deal(deals_root: Path, account: str, deal: str, templates: Path = TEMPLATES,
                today: str | None = None) -> tuple[Path, list[str], list[str]]:
    """Create <root>/<Account>/<Account> - <Deal>/. Returns (folder, created, skipped)."""
    account_s, deal_s = safe_name(account), safe_name(deal)
    folder = deals_root.expanduser() / account_s / f"{account_s} - {deal_s}"
    created: list[str] = []
    skipped: list[str] = []

    for sub in DEAL_SUBFOLDERS:
        path = folder / sub
        if path.is_dir():
            skipped.append(sub + "/")
        else:
            path.mkdir(parents=True, exist_ok=True)
            created.append(sub + "/")

    values = {
        "ACCOUNT": account_s,
        "DEAL": deal_s,
        "DATE": today or datetime.date.today().isoformat(),
        "ABOUT_US": about_us_block(templates),
    }
    files = {
        "README.md": templates / "deal-folder" / "README.md",
        "project-instructions.md": templates / "project-instructions.md",
    }
    for name, source in files.items():
        target = folder / name
        if target.exists():
            skipped.append(name)
            continue
        target.write_text(render(source.read_text(encoding="utf-8"), values),
                          encoding="utf-8", newline="\n")
        created.append(name)
    return folder, created, skipped


# ---------------------------------------------------------------------------
# self-test
# ---------------------------------------------------------------------------

def self_test() -> int:
    failures: list[str] = []

    def expect(cond: bool, label: str) -> None:
        if not cond:
            failures.append(label)

    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp) / "home"
        root = Path(tmp) / "Deals"

        # config: creates folder and file, keeps unrelated keys, replaces deals_root
        cfg = config_path(home)
        cfg.parent.mkdir(parents=True)
        cfg.write_text('{"other": 1, "deals_root": "old"}', encoding="utf-8")
        write_config(root, home)
        data = json.loads(cfg.read_text(encoding="utf-8"))
        expect(root.is_dir(), "config creates the deals root")
        expect(data.get("other") == 1, "config keeps unrelated keys")
        expect(Path(data["deals_root"]) == root.resolve(), "config stores the new root")
        expect(read_deals_root(home) == Path(data["deals_root"]), "read_deals_root returns the stored root")

        # config: refuses a broken file instead of overwriting it
        cfg.write_text("{broken", encoding="utf-8")
        try:
            write_config(root, home)
            expect(False, "config rejects invalid JSON")
        except ValueError:
            expect(cfg.read_text(encoding="utf-8") == "{broken", "config leaves a broken file untouched")
        cfg.unlink()
        write_config(root, home)

        # new-deal: layout, placeholders, no overwrite
        folder, created, skipped = create_deal(root, "Acme: Telecom", "Wholesale/CPQ", today="2026-01-01")
        expect(folder == root / "Acme Telecom" / "Acme Telecom - Wholesale CPQ", "deal folder path and name cleaning")
        expect(all((folder / sub).is_dir() for sub in DEAL_SUBFOLDERS), "all sub-folders created")
        expect(not skipped and len(created) == len(DEAL_SUBFOLDERS) + 2, "first run creates everything")
        for name in ("README.md", "project-instructions.md"):
            body = (folder / name).read_text(encoding="utf-8")
            expect("{{" not in body, f"{name} has no unfilled placeholder")
            expect("\r" not in body, f"{name} uses LF line endings")
        instructions = (folder / "project-instructions.md").read_text(encoding="utf-8")
        expect("Acme Telecom" in instructions and "About us:" in instructions,
               "project instructions carry the account and the About us block")

        (folder / "README.md").write_text("mine", encoding="utf-8")
        _, created2, skipped2 = create_deal(root, "Acme: Telecom", "Wholesale/CPQ")
        expect(not created2 and "README.md" in skipped2, "second run creates nothing")
        expect((folder / "README.md").read_text(encoding="utf-8") == "mine", "existing file is not overwritten")

        # names the folder matcher would skip, or that are empty
        for bad in ("_Template", "00 Reports", "///", "  "):
            try:
                safe_name(bad)
                expect(False, f"safe_name rejects {bad!r}")
            except ValueError:
                pass

        # check: reports the setting and never raises
        rows = run_check(home)
        states = {item: state for item, state, _ in rows}
        expect(states.get("deals library setting") == "OK", "check finds the deals library setting")
        expect(all(state in ("OK", "MISSING", "INFO") for state in states.values()), "check uses known states")

    if failures:
        print("SELF-TEST FAILED")
        for label in failures:
            print(f"  - {label}")
        return 1
    print("Self-test passed")
    return 0


# ---------------------------------------------------------------------------
# entry point
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Local setup helper for the Enxoo presales fork.")
    parser.add_argument("--self-test", action="store_true", help="run the built-in tests and exit")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("check", help="report which local tools and settings are in place")

    p_cfg = sub.add_parser("config", help="store where the deals library lives")
    p_cfg.add_argument("--deals-root", required=True, help="folder that holds one sub-folder per account")

    p_new = sub.add_parser("new-deal", help="create a deal folder from the templates")
    p_new.add_argument("--account", required=True, help="customer name")
    p_new.add_argument("--deal", required=True, help="product, module or opportunity name")
    p_new.add_argument("--deals-root", help="overrides the stored deals library folder")

    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    if args.command == "check":
        rows = run_check()
        width = max(len(item) for item, _, _ in rows)
        for item, state, note in rows:
            print(f"{state:<8}{item:<{width}}  {note}")
        return 1 if any(state == "MISSING" for _, state, _ in rows) else 0

    if args.command == "config":
        try:
            cfg = write_config(Path(args.deals_root))
        except (OSError, ValueError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        print(f"Deals library: {read_deals_root()}")
        print(f"Stored in:     {cfg}")
        return 0

    if args.command == "new-deal":
        root = Path(args.deals_root) if args.deals_root else read_deals_root()
        if root is None:
            print("ERROR: no deals library set. Run: config --deals-root <folder>", file=sys.stderr)
            return 1
        try:
            folder, created, skipped = create_deal(root, args.account, args.deal)
        except (OSError, ValueError) as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        print(f"Deal folder: {folder}")
        print(f"Created:     {', '.join(created) if created else 'nothing'}")
        if skipped:
            print(f"Kept as is:  {', '.join(skipped)}")
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
