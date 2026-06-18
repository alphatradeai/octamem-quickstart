"""LlamaIndex: give an agent long-term memory with OctaMem tools.

Install:
    pip install "octamem[llamaindex]"
Run:
    export OCTAMEM_API_KEY="your-key-here"
    python examples/llamaindex_example.py
"""

from octamem.integrations.llamaindex import build_llamaindex_tools


def main() -> None:
    tools = build_llamaindex_tools()  # reads OCTAMEM_API_KEY
    store = next(t for t in tools if t.metadata.name == "octamem_store")
    search = next(t for t in tools if t.metadata.name == "octamem_search")

    # Save a fact...
    print(store.call(content="The data residency requirement is EU-only."))

    # ...and recall it.
    print("\nRecalled:")
    print(search.call(query="what is the data residency requirement"))


# ---------------------------------------------------------------------------
# To wire these tools into a full LlamaIndex agent (requires an LLM API key):
#
#   from llama_index.core.agent.workflow import FunctionAgent
#   from llama_index.llms.openai import OpenAI
#
#   agent = FunctionAgent(
#       tools=tools,
#       llm=OpenAI(model="gpt-4o"),
#       system_prompt="You have long-term memory. Use your tools to recall and save info.",
#   )
#   # await agent.run("What is the data residency requirement?")
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    main()
