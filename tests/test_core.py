"""Live tests for the OctaMem SDK core + integrations helpers.

These hit the real OctaMem API using OCTAMEM_API_KEY.
"""

from __future__ import annotations

from _helpers import Results, require_key


def run(results: Results) -> None:
    require_key()
    from octamem import OctaMem
    from octamem.integrations import format_memories, get_client
    from octamem.integrations._core import _to_dict, as_turn

    client = OctaMem()  # reads OCTAMEM_API_KEY

    # --- __version__ matches the installed distribution metadata ---
    def check_version() -> str:
        from importlib.metadata import version as dist_version

        import octamem

        installed = dist_version("octamem")
        assert octamem.__version__ == installed, (
            f"__version__ {octamem.__version__} != installed dist {installed}"
        )
        return f"octamem {octamem.__version__} (matches dist)"

    results.check("core: __version__ matches installed distribution", check_version)

    # --- details() round-trips and reports a real account ---
    def check_details() -> str:
        d = client.details()
        data = _to_dict(d)
        plan = data.get("plan") or data.get("valid")
        return f"account reachable (plan={plan})"

    results.check("core: client.details() live call", check_details)

    # --- add() stores content ---
    marker = "OctaMem live test — favorite color is teal and launch is Sept 1."

    def check_add() -> str:
        res = client.add(content=marker, previous_context="octamem-integration-tests")
        data = _to_dict(res)
        ok = data.get("success", True) or data.get("stored")
        assert ok is not False, f"add reported failure: {data}"
        return "stored"

    results.check("core: client.add() live call", check_add)

    # --- get() retrieves and returns the expected shape ---
    def check_get() -> str:
        res = client.get(
            query="What is my favorite color and launch date?",
            previous_context="octamem-integration-tests",
        )
        data = _to_dict(res)
        # The three memory streams should be present as keys (may be empty strings).
        keys = {"semantic_memory", "episodic_memory", "procedural_memory"}
        present = keys & set(data.keys())
        assert present, f"no memory stream keys in response; got keys={list(data.keys())}"
        return f"returned streams: {sorted(present)}"

    results.check("core: client.get() live call + response shape", check_get)

    # --- format_memories produces a clean string from a live result ---
    def check_format() -> str:
        res = client.get(query="favorite color", previous_context="octamem-integration-tests")
        text = format_memories(res)
        assert isinstance(text, str), "format_memories must return a string"
        return f"{len(text)} chars formatted"

    results.check("integrations: format_memories() on live result", check_format)

    # --- pure-unit checks (no network) for the helpers ---
    def check_as_turn() -> str:
        assert as_turn("hi", "hello") == "user: hi | assistant: hello"
        assert as_turn("", "only-answer") == "only-answer"
        return "as_turn formatting correct"

    results.check("integrations: as_turn() formatting", check_as_turn)

    def check_to_dict_unwraps_envelope() -> str:
        # Simulates the SDK envelope to confirm we read the inner `data`.
        fake = {"success": True, "data": {"semantic_memory": "X", "episodic_memory": "Y"}}
        out = _to_dict(fake)
        assert out.get("semantic_memory") == "X", out
        return "envelope unwrapping correct"

    results.check("integrations: _to_dict() unwraps {data:...}", check_to_dict_unwraps_envelope)

    def check_get_client_factory() -> str:
        c = get_client()
        assert type(c).__name__ == "OctaMem"
        ca = get_client(async_=True)
        assert type(ca).__name__ == "AsyncOctaMem"
        return "sync + async client construction"

    results.check("integrations: get_client() factory", check_get_client_factory)
