# AGENTICAI

A hands-on workspace for learning agentic AI — from LangChain basics through LangGraph graphs, MCP servers, RAG pipelines, deep agents, guardrails, and LLM gateways. All notebooks use Gemini (via `langchain-google-genai`) with an automatic fallback chain across model versions.

> **Currently at SAP Labs India**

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
LANGSMITH_API_KEY=your-langsmith-api-key     # optional — for RAG evaluation
PAGEINDEX_API_KEY=your-pageindex-api-key     # optional — for vectorless RAG
```

## Project Structure

```
AGENTICAI/
├── langchain/              # LangChain fundamentals
├── langgraph/              # LangGraph stateful agent graphs
├── mcp/                    # Model Context Protocol server + client
├── rag/                    # RAG pipelines, loaders, vector store, evaluation
│   ├── notebooks/          # Jupyter notebooks for RAG concepts
│   ├── data/               # Sample PDFs, text files, persisted ChromaDB
│   └── src/                # Reusable RAG modules
├── deepagents/             # Deep agents with planning + subagents
├── guardrails.ipynb        # Input/output safety guardrails
├── rag_evaluations.ipynb   # RAG evaluation with LangSmith + RAGAS
├── llm_gateway_tutorial.ipynb  # LLM gateway with LiteLLM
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

---

## `mcp/` — Model Context Protocol

An introduction to MCP — Anthropic's open standard for connecting LLMs to external tools and data.

| File | What it covers |
|---|---|
| [mcp.ipynb](mcp/mcp.ipynb) | What MCP is; building a server with tools, resources, and prompts; local unit testing without a running server; connecting a client via stdio transport; Claude Desktop config |
| [mcp_server.py](mcp/mcp_server.py) | The actual MCP server. Tools: `add`, `get_current_time`, `calculate`, `reverse_text`. Resources: `notes://all`, `info://server`. Prompts: `summarize`, `explain_to_beginner`. Run with `python mcp_server.py` |

> Targets **mcp 2.x** (`MCPServer` from `mcp.server.mcpserver`, `Client` from `mcp`).

---

## `rag/` — Retrieval-Augmented Generation

End-to-end RAG pipelines from document ingestion through vector storage, retrieval, and generation. Includes both vector-based and vectorless approaches.

### Notebooks

| Notebook | What you'll learn |
|---|---|
| [notebooks/document.ipynb](rag/notebooks/document.ipynb) | LangChain `Document` objects, `TextLoader`, `DirectoryLoader`, `PyMuPDFLoader`; loading text and PDF files into document collections |
| [notebooks/pdf_loader.ipynb](rag/notebooks/pdf_loader.ipynb) | Full RAG pipeline: load PDFs → `RecursiveCharacterTextSplitter` → `SentenceTransformer` embeddings → persist in ChromaDB → retrieve by cosine similarity → generate answers with Gemini |
| [vectorlessRag.ipynb](rag/vectorlessRag.ipynb) | PageIndex RAG: upload a PDF → LLM builds a hierarchical tree index (like a smart Table of Contents) → query the tree instead of vectors — solves the "similarity ≠ relevance" problem |

### Sample data

| File | Description |
|---|---|
| `data/pdf/attention_is_all_you_need.pdf` | *Attention Is All You Need* — Transformer architecture paper |
| `data/pdf/bert.pdf` | *BERT* — Bidirectional pre-trained transformer paper |
| `data/pdf/dense_passage_retrieval.pdf` | *DPR* — Dense vector retrieval for open-domain QA |
| `data/pdf/rag_original_paper.pdf` | *RAG* — Original retrieval-augmented generation paper |
| `data/pdf/sample_document.pdf` | *A Survey of Large Language Models* (~100 pages, good for multi-hop queries) |
| `data/sample_knowledge.txt` | AI/ML knowledge base covering RAG, LangChain, LangGraph, embeddings, MCP |
| `data/vector_store/` | Persisted ChromaDB collection (300 chunks from the 4 foundational papers) |

### Reusable modules (`src/`)

| Module | Purpose |
|---|---|
| `src/data_loader.py` | Document loading utilities |
| `src/embedding.py` | `EmbeddingManager` — wraps `SentenceTransformer` for batch embedding generation |
| `src/vectorstore.py` | `VectorStore` — ChromaDB CRUD: add, query, persist |
| `src/search.py` | `RAGRetriever` — query embedding → cosine similarity search → ranked results |

---

## `deepagents/` — Deep Agents

Agents that can plan, use a file system, and delegate to specialised subagents — inspired by Claude Code, Deep Research, and Manus.

| Notebook | What you'll learn |
|---|---|
| [basic.ipynb](deepagents/basic.ipynb) | `create_deep_agent` from the `deepagents` library; built-in file tools (`ls`, `read_file`, `write_file`, `edit_file`, `glob`, `grep`, `execute`); the `task` tool for spawning subagents; wiring Tavily web search as a custom tool |

**How the tool injection works:**

```
create_deep_agent(tools=[web_search])
    ├── FilesystemMiddleware  →  ls, read_file, write_file, edit_file, glob, grep, execute
    ├── SubAgentMiddleware   →  task  (spawns the general-purpose subagent)
    └── your tools           →  web_search  (merged alongside built-ins)
```

---

## `guardrails.ipynb` — Guardrails

Safety and control layers for LLM applications.

| Section | What you'll learn |
|---|---|
| Deterministic guardrails | Keyword/regex blocking — fast, zero LLM cost |
| Model-based guardrails | LLM-as-safety-judge: classify inputs as `SAFE`/`UNSAFE` before processing |
| PII detection middleware | `PIIMiddleware` — redact emails, mask credit cards, block API keys |
| Human-in-the-loop | `HumanInTheLoopMiddleware` — pause before `send_email`/`delete_records`, resume with approve/edit/reject |
| `before_agent` hook | `ContentFilterMiddleware` — block banned keywords before any LLM call |
| `after_agent` hook | `SafetyGuardrailMiddleware` — evaluate the model's output before it reaches the user |

---

## `rag_evaluations.ipynb` — RAG Evaluation

How to measure RAG pipeline quality systematically.

| Topic | What it covers |
|---|---|
| Test datasets | Create question/answer pairs as evaluation benchmarks |
| LangSmith evaluation | Run the RAG app on datasets and score with LangSmith evaluators |
| RAGAS metrics | Local evaluation with `ragas`: faithfulness, answer relevancy, context precision, context recall |

> **Note:** LangSmith requires a valid API key with write access. If you encounter a 403 error, use RAGAS as a fully local alternative.

---

## `llm_gateway_tutorial.ipynb` — LLM Gateway

How to build a production-grade LLM gateway with **LiteLLM**.

| Topic | What it covers |
|---|---|
| What is an LLM Gateway | Smart middleware that sits between your app and multiple LLM providers |
| Core capabilities | Routing, fallbacks, caching, rate limiting, cost tracking, observability |
| LiteLLM implementation | Unified interface across OpenAI, Anthropic, Gemini, Groq |
| LangChain integration | Plug the gateway into LangChain agents and chains |
| Production patterns | Retry logic, multi-provider fallbacks, logging |

---

## Key concepts covered

| Concept | Where |
|---|---|
| LangChain messages, tools, structured output | `langchain/` |
| LangGraph state graphs, memory, streaming | `langgraph/` |
| Multi-agent supervisor + pipeline patterns | `langgraph/multiagent.ipynb` |
| Multimodal RAG (text + images) | `langgraph/multimodal.ipynb` |
| MCP server + client (tools, resources, prompts) | `mcp/` |
| Document loaders, text splitters, embeddings | `rag/notebooks/` |
| ChromaDB vector store + semantic search | `rag/notebooks/pdf_loader.ipynb` |
| Vectorless / tree-based RAG (PageIndex) | `rag/vectorlessRag.ipynb` |
| Deep agents with planning + subagents | `deepagents/` |
| Input/output guardrails + PII + HITL | `guardrails.ipynb` |
| RAG evaluation (LangSmith + RAGAS) | `rag_evaluations.ipynb` |
| LLM gateway with LiteLLM | `llm_gateway_tutorial.ipynb` |

---

## License

MIT — see [LICENSE](LICENSE).
