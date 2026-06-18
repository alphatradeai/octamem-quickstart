"""Shared test helpers: .env loader, pretty output, result tracking."""

from __future__ import annotations

import os
import pathlib
import time
import traceback
from typing import Callable

GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
DIM = "\033[2m"
BOLD = "\033[1m"
RESET = "\033[0m"


def load_env() -> None:
    """Load KEY=VALUE pairs from a local .env file into os.environ (no deps).

    Looks in the current directory and a couple of parent directories, so it
    works whether you run from the repo root or from inside tests/.
    """
    here = pathlib.Path(__file__).resolve()
    candidates = [
        pathlib.Path.cwd() / ".env",
        here.parent / ".env",
        here.parent.parent / ".env",  # repo root
    ]
    env_path = next((p for p in candidates if p.exists()), None)
    if env_path is None:
        return
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())


def require_key() -> str:
    key = os.environ.get("OCTAMEM_API_KEY")
    if not key:
        raise RuntimeError(
            "OCTAMEM_API_KEY is not set. Copy .env.example to .env and add your key, "
            "or export it before running."
        )
    return key


class Results:
    """Collects PASS/SKIP/FAIL outcomes and prints a summary."""

    def __init__(self) -> None:
        self.rows: list[tuple[str, str, str]] = []  # (status, name, detail)

    def check(self, name: str, fn: Callable[[], str | None]) -> None:
        """Run a single check. fn returns an optional detail string on success."""
        start = time.time()
        try:
            detail = fn() or ""
            elapsed = f"{(time.time() - start):.2f}s"
            self.rows.append(("PASS", name, f"{detail} {DIM}({elapsed}){RESET}".strip()))
            print(f"  {GREEN}✓ PASS{RESET}  {name}  {DIM}{detail} ({elapsed}){RESET}")
        except SkipTest as exc:
            self.rows.append(("SKIP", name, str(exc)))
            print(f"  {YELLOW}• SKIP{RESET}  {name}  {DIM}{exc}{RESET}")
        except Exception as exc:  # noqa: BLE001 - we want to report any failure
            self.rows.append(("FAIL", name, str(exc)))
            print(f"  {RED}✗ FAIL{RESET}  {name}  {RED}{exc}{RESET}")
            print(DIM + traceback.format_exc() + RESET)

    def summary(self) -> int:
        passed = sum(1 for s, _, _ in self.rows if s == "PASS")
        skipped = sum(1 for s, _, _ in self.rows if s == "SKIP")
        failed = sum(1 for s, _, _ in self.rows if s == "FAIL")
        print()
        print(f"{BOLD}{'=' * 60}{RESET}")
        print(
            f"{BOLD}SUMMARY:{RESET}  "
            f"{GREEN}{passed} passed{RESET}, "
            f"{YELLOW}{skipped} skipped{RESET}, "
            f"{(RED if failed else DIM)}{failed} failed{RESET}"
        )
        print(f"{BOLD}{'=' * 60}{RESET}")
        return 1 if failed else 0


class SkipTest(Exception):
    """Raise to mark a check as skipped (e.g. a framework isn't installed)."""
