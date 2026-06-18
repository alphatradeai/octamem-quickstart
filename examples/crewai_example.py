"""CrewAI: give a crew shared, persistent memory with OctaMem.

Install:
    pip install "octamem[crewai]"
Run:
    export OCTAMEM_API_KEY="your-key-here"
    python examples/crewai_example.py

`OctaMemStorage` is the backend you pass to CrewAI's ExternalMemory. Here we
exercise it directly (save/search) so it runs without an LLM key.
"""

from octamem.integrations.crewai import OctaMemStorage


def main() -> None:
    storage = OctaMemStorage()  # reads OCTAMEM_API_KEY

    # One agent records a finding...
    storage.save("The customer's renewal is due on June 30.", metadata={"agent": "researcher"})
    print("Saved a finding.")

    # ...another agent recalls it.
    hits = storage.search("when is the customer's renewal due", limit=3)
    print(f"\nSearch returned {len(hits)} result(s):")
    for h in hits:
        print(h.get("context", ""))


# ---------------------------------------------------------------------------
# To plug OctaMemStorage into a full crew (requires an LLM API key):
#
#   from crewai import Agent, Crew, Task
#   from crewai.memory.external.external_memory import ExternalMemory
#
#   crew = Crew(
#       agents=[...],
#       tasks=[...],
#       external_memory=ExternalMemory(storage=OctaMemStorage()),
#   )
#   crew.kickoff()
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    main()
