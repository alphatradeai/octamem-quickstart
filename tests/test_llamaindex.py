"""Live tests for the LlamaIndex integration.

Tests tools + retriever directly against the live API. Skips if llama-index-core
is not installed.
"""

from __future__ import annotations

from _helpers import Results, SkipTest, require_key


def run(results: Results) -> None:
    require_key()

    try:
        from octamem.integrations.llamaindex import (
            OctaMemRetriever,
            build_llamaindex_tools,
        )
    except ImportError as exc:
        results.check(
            "llamaindex: import",
            lambda: (_ for _ in ()).throw(SkipTest(f"not installed ({exc})")),
        )
        return

    results.check("llamaindex: import tools + retriever", lambda: "imported")

    def check_tools() -> str:
        tools = build_llamaindex_tools()
        names = sorted(t.metadata.name for t in tools)
        assert names == ["octamem_search", "octamem_store"], names
        return f"built tools: {names}"

    results.check("llamaindex: build_llamaindex_tools() shape", check_tools)

    def check_tool_call() -> str:
        tools = build_llamaindex_tools()
        store = next(t for t in tools if t.metadata.name == "octamem_store")
        search = next(t for t in tools if t.metadata.name == "octamem_search")
        store.call(content="The staging URL is staging.example.com.")
        out = search.call(query="staging url")
        text = str(out)
        assert text, "search returned empty"
        return f"live tool call returned {len(text)} chars"

    results.check("llamaindex: tool .call() live", check_tool_call)

    def check_retriever() -> str:
        retriever = OctaMemRetriever()
        nodes = retriever.retrieve("staging url")
        # nodes may be empty if nothing matched; assert the type contract holds
        assert isinstance(nodes, list), "retrieve must return a list"
        if nodes:
            _ = nodes[0].node.get_content()
        return f"retriever returned {len(nodes)} node(s)"

    results.check("llamaindex: OctaMemRetriever.retrieve() live", check_retriever)
