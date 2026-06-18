"""Live tests for the LangChain integration.

`build_langchain_tools` works on every LangChain version. `OctaMemMemory` is
the legacy chain-memory class (langchain < 1.0); on LangChain 1.x it's gated,
so those checks are skipped automatically.
"""

from __future__ import annotations

from _helpers import Results, SkipTest, require_key


def run(results: Results) -> None:
    require_key()

    try:
        from octamem.integrations.langchain import (
            OctaMemMemory,
            build_langchain_tools,
        )
        from octamem.integrations.langchain import _HAS_BASE_MEMORY
    except ImportError as exc:
        results.check(
            "langchain: import",
            lambda: (_ for _ in ()).throw(SkipTest(f"langchain not installed ({exc})")),
        )
        return

    results.check("langchain: import OctaMemMemory + build_langchain_tools", lambda: "imported")

    # --- tools work on all LangChain versions ---
    def check_tools() -> str:
        tools = build_langchain_tools()
        names = sorted(t.name for t in tools)
        assert names == ["octamem_search", "octamem_store"], names
        store = next(t for t in tools if t.name == "octamem_store")
        search = next(t for t in tools if t.name == "octamem_search")
        store.invoke({"content": "The QA owner is Priya."})
        result = search.invoke({"query": "who is the QA owner"})
        assert isinstance(result, str) and result, "search returned empty"
        return f"tools work; search returned {len(result)} chars"

    results.check("langchain: build_langchain_tools() live invoke", check_tools)

    # --- OctaMemMemory: only on LangChain < 1.0 ---
    def memory_vars() -> str:
        if not _HAS_BASE_MEMORY:
            raise SkipTest("OctaMemMemory needs langchain<1.0 (legacy memory API)")
        memory = OctaMemMemory(previous_context="octamem-integration-tests")
        assert memory.memory_variables == ["history"], memory.memory_variables
        return "memory_variables == ['history']"

    results.check("langchain: OctaMemMemory.memory_variables", memory_vars)

    def memory_save() -> str:
        if not _HAS_BASE_MEMORY:
            raise SkipTest("OctaMemMemory needs langchain<1.0 (legacy memory API)")
        memory = OctaMemMemory(previous_context="octamem-integration-tests")
        memory.save_context(
            {"input": "What is the project codename?"},
            {"output": "The project codename is Orion."},
        )
        out = memory.load_memory_variables({"input": "project codename"})
        assert isinstance(out.get("history"), str), out
        return f"save+recall ok ({len(out['history'])} chars)"

    results.check("langchain: OctaMemMemory save+recall live", memory_save)
