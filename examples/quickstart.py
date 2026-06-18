"""Quickstart: store and recall a memory with the OctaMem SDK.

Run:
    export OCTAMEM_API_KEY="your-key-here"
    python examples/quickstart.py
"""

from octamem import OctaMem


def main() -> None:
    # The client reads OCTAMEM_API_KEY from the environment automatically.
    # You can also pass it explicitly: OctaMem(api_key="...").
    client = OctaMem()

    # 1. Store a memory. `previous_context` scopes it to a conversation/topic.
    client.add(
        content="Launch date set for April 15. Beta opens March 20.",
        previous_context="Q1 product planning",
    )
    print("Stored a memory.")

    # 2. Recall it later with a natural-language query.
    result = client.get(
        query="When does the product launch?",
        previous_context="Q1 product planning",
    )
    print("\nRecalled memory:")
    print(result)

    # 3. Inspect account usage and limits.
    print("\nAccount details:")
    print(client.details())


if __name__ == "__main__":
    main()
