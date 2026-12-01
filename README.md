# AGENTICAI

A hands-on workspace for learning agentic AI — from LangChain basics through LangGraph graphs, MCP servers, and multimodal RAG. All notebooks use Gemini (via `langchain-google-genai`) with an automatic fallback chain across model versions.

## Setup

```bash
# Create and activate the virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your-google-api-key
TAVILY_API_KEY=your-tavily-api-key
```

## Project structure

```
AGENTICAI/
├── langchain/      # LangChain fundamentals
├── langgraph/      # LangGraph stateful agent graphs
├── mcp/            # Model Context Protocol server + client
├── rag/            # RAG examples (coming soon)
├── requirements.txt
└── README.md
```

---

## `langchain/` — LangChain Fundamentals

Six notebooks covering the core LangChain building blocks, each runnable independently.

| Notebook | What you'll learn |
|---|---|
| [messages.ipynb](langchain/messages.ipynb) | The four LangChain message types (`SystemMessage`, `HumanMessage`, `AIMessage`, `ToolMessage`) and how to build multi-turn conversations |
| [modelintegration.ipynb](langchain/modelintegration.ipynb) | Gemini model setup with a fallback chain; `invoke`, `stream`, and `batch` operations |
| [tools.ipynb](langchain/tools.ipynb) | Defining tools with `@tool`, binding them to a model with `bind_tools`, and running the manual tool-call → result → response loop |
| [structuredoutput.ipynb](langchain/structuredoutput.ipynb) | Forcing the model to return typed objects via `with_structured_output` using Pydantic `BaseModel` and `TypedDict` |
| [middleware.ipynb](langchain/middleware.ipynb) | `SummarizationMiddleware` (auto-compress long histories) and `HumanInTheLoopMiddleware` (pause to approve/reject/edit tool calls) |
| [guardrails.ipynb](langchain/guardrails.ipynb) | Input/output safety guardrails: deterministic rules, model-based checks, PII detection, human-in-the-loop hooks, and layered production stacks |

---

## `langgraph/` — LangGraph Stateful Graphs

Seven notebooks building up from a one-node chatbot to multi-agent systems with memory and human-in-the-loop.

| Notebook | What you'll learn |
|---|---|
| [basicbot.ipynb](langgraph/basicbot.ipynb) | `StateGraph` fundamentals: simple chatbot → add Tavily + custom tools → `MemorySaver` for persistent memory → streaming with `stream_mode="updates"/"values"` |
| [debugging.ipynb](langgraph/debugging.ipynb) | Compile and test a `ToolNode` graph step by step; inspect the message trace after each invocation |
| [humanintheLoop.ipynb](langgraph/humanintheLoop.ipynb) | Pause a running graph mid-execution with `interrupt()` and resume it with `Command(resume=...)` to inject a human response |
| [multiagent.ipynb](langgraph/multiagent.ipynb) | Two multi-agent patterns: (1) sequential pipeline `Researcher → Writer`; (2) supervisor hub-and-spoke where a Supervisor routes between Researcher, Analyst, and Writer |
| [multimodal.ipynb](langgraph/multimodal.ipynb) | Multimodal RAG pipeline: extract text + images from a PDF, embed both with CLIP, store in FAISS, retrieve by text query, and answer with Gemini using text + base64 images |
| [agent.py](langgraph/agent.py) | Standalone agent script (runnable outside Jupyter) |
| [multimodal_sample.pdf](langgraph/multimodal_sample.pdf) | Sample PDF used by `multimodal.ipynb` |

---

## `mcp/` — Model Context Protocol

An introduction to MCP — Anthropic's open standard for connecting LLMs to external tools and data.

| File | What it covers |
|---|---|
| [mcp.ipynb](mcp/mcp.ipynb) | What MCP is; building a server with tools, resources, and prompts; local unit testing without a running server; connecting a client via stdio transport; Claude Desktop config |
| [mcp_server.py](mcp/mcp_server.py) | The actual MCP server (written by the notebook via `%%writefile`). Tools: `add`, `get_current_time`, `calculate`, `reverse_text`. Resources: `notes://all`, `info://server`. Prompts: `summarize`, `explain_to_beginner`. Run with `python mcp_server.py` |

> The notebook targets **mcp 2.x** (`MCPServer` from `mcp.server.mcpserver`, `Client` from `mcp`).

---

## `rag/` — RAG Examples

Reserved for retrieval-augmented generation notebooks. Coming soon.

---

## License

MIT — see [LICENSE](LICENSE).
