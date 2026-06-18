"""Live tests for the CrewAI integration.

Tests the OctaMemStorage backend (save/search/reset) directly against the live
API — no full crew run or LLM needed. Skips if crewai is not installed.
"""

from __future__ import annotations

from _helpers import Results, SkipTest, require_key


def run(results: Results) -> None:
    require_key()

    try:
        from octamem.integrations.crewai import OctaMemStorage
    except ImportError as exc:
        results.check(
            "crewai: import",
            lambda: (_ for _ in ()).throw(SkipTest(f"not installed ({exc})")),
        )
        return

    results.check("crewai: import OctaMemStorage", lambda: "imported")

    storage = OctaMemStorage()

    def check_save() -> str:
        storage.save("The deployment region is us-east-1.", metadata={"agent": "ops"})
        return "save() stored an entry (live add)"

    results.check("crewai: OctaMemStorage.save() live", check_save)

    def check_search() -> str:
        out = storage.search("deployment region", limit=3)
        assert isinstance(out, list), "search must return a list"
        if out:
            entry = out[0]
            assert "context" in entry and "score" in entry, entry.keys()
        return f"search() returned {len(out)} result(s) in CrewAI shape"

    results.check("crewai: OctaMemStorage.search() live", check_search)

    def check_reset() -> str:
        storage.reset()  # no-op by design, must not raise
        return "reset() is a safe no-op"

    results.check("crewai: OctaMemStorage.reset()", check_reset)
