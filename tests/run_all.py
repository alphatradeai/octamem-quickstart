"""Run the full OctaMem live test suite.

    cd octamem-python-tests
    python run_all.py

Reads OCTAMEM_API_KEY from .env (or the environment). Tests the SDK core and
every framework integration against the live OctaMem API. Frameworks that
aren't installed are SKIPPED, not failed.
"""

from __future__ import annotations

import sys

from _helpers import BOLD, DIM, RESET, Results, load_env

import test_core
import test_crewai
import test_langchain
import test_llamaindex


def main() -> int:
    load_env()
    results = Results()

    print(f"\n{BOLD}OctaMem live integration test suite{RESET}")
    print(f"{DIM}Tests the published `octamem` package against the live API.{RESET}\n")

    print(f"{BOLD}[1/4] SDK core + integration helpers{RESET}")
    test_core.run(results)

    print(f"\n{BOLD}[2/4] LangChain integration{RESET}")
    test_langchain.run(results)

    print(f"\n{BOLD}[3/4] LlamaIndex integration{RESET}")
    test_llamaindex.run(results)

    print(f"\n{BOLD}[4/4] CrewAI integration{RESET}")
    test_crewai.run(results)

    return results.summary()


if __name__ == "__main__":
    sys.exit(main())
