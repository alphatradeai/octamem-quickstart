"""LangChain: give an agent long-term memory with OctaMem tools.

Install:
    pip install "octamem[langchain]"
Run:
    export OCTAMEM_API_KEY="your-key-here"
    python examples/langchain_example.py

`build_langchain_tools()` returns two StructuredTools — octamem_search and
octamem_store — that work on every LangChain version (0.3.x and 1.x).
"""

from octamem.integrations.langchain import build_langchain_tools


def main() -> None:
    tools = build_langchain_tools()  # reads OCTAMEM_API_KEY
    store = next(t for t in tools if t.name == "octamem_store")
    search = next(t for t in tools if t.name == "octamem_search")

    # The agent (or you) saves a fact...
    print(store.invoke({"content": "The release manager for v2 is Aisha."}))

    # ...and recalls it on demand.
    print("\nRecalled:")
    print(search.invoke({"query": "who is the release manager for v2"}))


# ---------------------------------------------------------------------------
# To wire these tools into a full LangChain agent (requires an LLM API key):
#
#   from langchain.agents import AgentExecutor, create_tool_calling_agent
#   from langchain_core.prompts import ChatPromptTemplate
#   from langchain_openai import ChatOpenAI
#
#   prompt = ChatPromptTemplate.from_messages([
#       ("system", "You have long-term memory. Use your tools to recall and save info."),
#       ("human", "{input}"),
#       ("placeholder", "{agent_scratchpad}"),
#   ])
#   agent = create_tool_calling_agent(ChatOpenAI(model="gpt-4o"), tools, prompt)
#   executor = AgentExecutor(agent=agent, tools=tools)
#   executor.invoke({"input": "Who is the release manager for v2?"})
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    main()
