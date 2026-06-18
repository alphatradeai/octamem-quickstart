# OctaMem Python — Examples & Reference Project

Runnable examples showing how to add **persistent, long-term memory** to your AI apps and agents with [OctaMem](https://octamem.com) — for the plain Python SDK and for **LangChain**, **LlamaIndex**, and **CrewAI**.

Use this repo as a starting point: copy an example, drop in your API key, and build from there.

> Powered by the official [`octamem`](https://pypi.org/project/octamem/) package.

---

## What's inside

```
.
├── examples/                 # ← start here: copy-paste, runnable scripts
│   ├── quickstart.py         # store & recall a memory with the SDK
│   ├── langchain_example.py  # OctaMem tools for a LangChain agent
│   ├── llamaindex_example.py # OctaMem tools for a LlamaIndex agent
│   └── crewai_example.py     # shared memory for a CrewAI crew
├── tests/                    # live integration test suite
│   └── run_all.py            # runs every check against the API
├── .env.example              # copy to .env and add your key
├── requirements.txt
└── LICENSE
```

---

## Quickstart

### 1. Get an API key

Sign up at **[platform.octamem.com](https://platform.octamem.com)** and copy your API key.

### 2. Install

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

pip install -r requirements.txt    # SDK + all integrations
```

> Installing only what you need also works:
> `pip install "octamem"` · `pip install "octamem[langchain]"` · `[llamaindex]` · `[crewai]`

### 3. Configure your key

```bash
cp .env.example .env
# edit .env and set OCTAMEM_API_KEY=...
```

Or export it directly:

```bash
export OCTAMEM_API_KEY="your-key-here"
```

### 4. Run an example

```bash
python examples/quickstart.py
```

You should see a memory get stored and then recalled by a natural-language query. 🎉

---

## The two core operations

Everything builds on just two calls:

```python
from octamem import OctaMem

client = OctaMem()  # reads OCTAMEM_API_KEY from the environment

client.add(content="Launch is April 15.")          # store
result = client.get(query="When is launch?")        # recall
```

OctaMem ranks and merges three memory types **server-side** — episodic (events),
semantic (a knowledge graph of facts & relationships), and procedural
(how-to) — so you never manage embeddings or databases yourself.

---

## Framework examples

Each example reads `OCTAMEM_API_KEY` from your environment and runs without an
LLM key (it drives the OctaMem tools directly). Each file also includes a
commented snippet showing how to wire the tools into a full agent.

| Framework | Install | Run |
|-----------|---------|-----|
| **SDK** | `pip install octamem` | `python examples/quickstart.py` |
| **LangChain** | `pip install "octamem[langchain]"` | `python examples/langchain_example.py` |
| **LlamaIndex** | `pip install "octamem[llamaindex]"` | `python examples/llamaindex_example.py` |
| **CrewAI** | `pip install "octamem[crewai]"` | `python examples/crewai_example.py` |

```python
# LangChain — give an agent memory in one line
from octamem.integrations.langchain import build_langchain_tools
tools = build_langchain_tools()   # [octamem_search, octamem_store]
```

---

## Running the test suite

The `tests/` folder verifies every integration against the live API.

```bash
export OCTAMEM_API_KEY="your-key-here"   # or use .env
python tests/run_all.py
```

Each check prints `✓ PASS`, `• SKIP`, or `✗ FAIL` with a summary at the end
(exit code is non-zero on failure, so it's CI-friendly). Integrations whose
framework isn't installed are skipped, not failed.

---

## Configuration

| Variable | Required | Description |
|----------|----------|-------------|
| `OCTAMEM_API_KEY` | ✅ | Your OctaMem API key. |

You can also pass settings in code:

```python
OctaMem(api_key="...", base_url="https://platform.octamem.com")
```

---

## Security

- **Never commit secrets.** `.env` is git-ignored — keep your key there or in
  environment variables.
- Only `.env.example` (with a placeholder) is committed.

## License

MIT — see [LICENSE](LICENSE). Use it as a starting point for your own projects.
