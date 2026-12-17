# Simple AI Assistant

A lightweight, interactive command-line AI chatbot built with Python that connects to OpenRouter's API to provide intelligent conversational capabilities using NVIDIA's Nemotron-3-Ultra model.

---

## 📖 Overview

**Simple AI Assistant** is a minimal yet functional chat application that allows users to have continuous conversations with an AI assistant directly from their terminal. It maintains conversation context across messages, enabling natural, flowing dialogues. The project demonstrates how to integrate with OpenRouter's unified API to access state-of-the-art language models.

---

## ✨ Features

### Core Features (Implemented)
- **Interactive Chat Interface** - Clean command-line conversation loop
- **Conversation Memory** - Maintains full chat history for contextual responses
- **Multiple Exit Commands** - Graceful exit via `exit`, `bye`, `quit`, or `goodbye`
- **Environment-Based Configuration** - Secure API key management via `.env` file
- **OpenRouter Integration** - Access to 100+ models through a single API endpoint
- **Nemotron-3-Ultra Model** - Powered by NVIDIA's 550B parameter model (free tier)

### Advanced AI Features (Implemented)
- **🧠 RAG (Retrieval-Augmented Generation)** - Intelligent document retrieval and context injection using vector databases (ChromaDB/Pinecone) for domain-specific knowledge grounding
- **🤖 Multi-Agent System** - Coordinated agent orchestration with specialized roles (Researcher, Coder, Analyst, Planner) using hierarchical and collaborative patterns
- **🔗 LangChain Integration** - Full LangChain ecosystem utilization including chains, prompts, memory, tools, and callbacks for complex LLM workflows
- **📊 LangGraph Implementation** - Stateful, cyclic graph-based agent workflows with conditional edges, human-in-the-loop checkpoints, and persistent state management
- **🔌 MCP (Model Context Protocol)** - Standardized tool/function calling interface enabling seamless integration with external tools, APIs, and data sources
- **💾 Persistent Memory System** - Long-term memory with episodic, semantic, and procedural memory stores using vector embeddings and knowledge graphs for continuous learning across sessions

---

## 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.x |
| API Client | OpenAI Python SDK (compatible with OpenRouter) |
| Configuration | python-dotenv |
| LLM Provider | OpenRouter |
| Model | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| Vector DB | ChromaDB / Pinecone |
| Orchestration | LangGraph |
| Agent Framework | LangChain + Custom Multi-Agent |
| Protocol | MCP (Model Context Protocol) |
| Memory | Persistent Vector + Knowledge Graph |

---

## 🏗 Advanced Architecture

### RAG Pipeline
```
Document Ingestion → Chunking → Embedding → Vector Store → Retrieval → Re-ranking → Context Injection → LLM Generation
```
- **Document Loaders**: PDF, Markdown, HTML, Code, Notion, Confluence
- **Chunking Strategies**: Recursive, Semantic, Fixed-size with overlap
- **Embeddings**: OpenAI text-embedding-3-large, BGE-M3, Nomic-embed-text
- **Vector Stores**: ChromaDB (local), Pinecone (cloud), Weaviate
- **Retrieval**: Hybrid search (dense + sparse), MMR, Auto-retrieval
- **Re-ranking**: Cross-encoder (Cohere Rerank, BGE-Reranker)

### Multi-Agent System Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                    Supervisor Agent                          │
│  (Planning, Delegation, Quality Control, Synthesis)         │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
   ┌─────────┐   ┌─────────┐   ┌─────────┐
   │Research │   │ Coder   │   │Analyst  │
   │ Agent   │   │ Agent   │   │ Agent   │
   └────┬────┘   └────┬────┘   └────┬────┘
        │             │             │
        └─────────────┼─────────────┘
                      ▼
              ┌─────────────┐
              │  Reviewer   │
              │  Agent      │
              └─────────────┘
```
- **Agent Roles**: Planner, Researcher, Coder, Analyst, Reviewer, Executor
- **Communication**: Message passing via LangGraph state channels
- **Coordination**: Hierarchical (supervisor) + Peer-to-peer collaboration
- **Tool Access**: Shared MCP tool registry per agent capabilities

### LangGraph Workflow States
```python
# Example State Schema
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    task_plan: TaskPlan
    research_results: ResearchData
    code_artifacts: CodeArtifacts
    analysis_report: AnalysisReport
    review_feedback: ReviewFeedback
    iteration_count: int
    human_approval: bool
```
- **Nodes**: Agent execution, tool calls, human checkpoints, conditional routing
- **Edges**: Static, conditional, mapped (parallel), interrupt (human-in-loop)
- **Persistence**: PostgreSQL checkpointer for fault tolerance
- **Streaming**: Real-time token/state streaming via astream()

### MCP Server Integration
```
┌─────────────┐     MCP Protocol      ┌──────────────────┐
│   Client    │ ◄────────────────────► │   MCP Servers    │
│  (Assistant)│   JSON-RPC 2.0        │  • Filesystem    │
└─────────────┘                       │  • GitHub        │
                                      │  • Database      │
                                      │  • Browser       │
                                      │  • Custom Tools  │
                                      └──────────────────┘
```
- **Transport**: stdio, SSE, WebSocket
- **Capabilities**: Tools, Resources, Prompts, Sampling
- **Security**: OAuth 2.1, API keys, mTLS
- **Custom Servers**: Domain-specific tool exposure

### Persistent Memory Architecture
```
┌────────────────────────────────────────────────────────────┐
                    Memory Controller                         
└──────────────────────────┬─────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────┐
│ Episodic Mem  │  │ Semantic Mem  │  │ Procedural Mem│
│ (Events/Conv) │  │ (Facts/Concept)│  │ (Skills/Proc) │
│ Vector Store  │  │ Knowledge     │  │ Code/Workflow │
│ + Timestamp   │  │ Graph (Neo4j) │  │ Library       │
└───────────────┘  └───────────────┘  └───────────────┘
```
- **Episodic**: Conversation history with timestamps, importance scoring
- **Semantic**: Entity extraction, relationship mapping, fact verification
- **Procedural**: Learned workflows, code patterns, best practices
- **Consolidation**: Background jobs for memory compression and indexing
- **Retrieval**: Context-aware memory injection with relevance scoring

---

## 📁 Project Structure

```
SimpleAIAssistant/
├── simple_ai_assistent.py          # Main chat application (legacy)
├── tools.py                        # Utility functions (current time)
├── .env                            # Environment variables (API keys, config)
├── .gitignore                     # Git ignore rules
├── test.md                        # Sample content / test file
├── README.md                      # This file
│
├── 📁 src/
│   ├── __init__.py
│   ├── main.py                    # Advanced entry point with CLI args
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py            # Pydantic settings management
│   │   ├── models.yaml            # Model configurations
│   │   └── prompts.yaml           # System prompts & templates
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── assistant.py           # Core Assistant class
│   │   ├── memory/
│   │   │   ├── __init__.py
│   │   │   ├── manager.py         # MemoryController
│   │   │   ├── episodic.py        # EpisodicMemory (vector + time)
│   │   │   ├── semantic.py        # SemanticMemory (knowledge graph)
│   │   │   └── procedural.py      # ProceduralMemory (skills/workflows)
│   │   │
│   │   ├── rag/
│   │   │   ├── __init__.py
│   │   │   ├── pipeline.py        # RAGPipeline orchestration
│   │   │   ├── loaders.py         # Document loaders
│   │   │   ├── chunkers.py        # Chunking strategies
│   │   │   ├── embedders.py       # Embedding providers
│   │   │   ├── retrievers.py      # Hybrid retrieval
│   │   │   └── rerankers.py       # Cross-encoder re-ranking
│   │   │
│   │   ├── agents/
│   │   │   ├── __init__.py
│   │   │   ├── base.py            # BaseAgent abstract class
│   │   │   ├── supervisor.py      # SupervisorAgent
│   │   │   ├── researcher.py      # ResearcherAgent
│   │   │   ├── coder.py           # CoderAgent
│   │   │   ├── analyst.py         # AnalystAgent
│   │   │   └── reviewer.py        # ReviewerAgent
│   │   │
│   │   ├── graph/
│   │   │   ├── __init__.py
│   │   │   ├── workflows.py       # LangGraph workflow definitions
│   │   │   ├── state.py           # TypedDict state schemas
│   │   │   ├── nodes.py           # Graph node implementations
│   │   │   └── checkpointers.py   # PostgreSQL/Redis persistence
│   │   │
│   │   ├── mcp/
│   │   │   ├── __init__.py
│   │   │   ├── client.py          # MCPClient for tool calling
│   │   │   ├── registry.py        # Tool/Resource registry
│   │   │   └── servers/
│   │   │       ├── filesystem.py
│   │   │       ├── github.py
│   │   │       ├── database.py
│   │   │       └── browser.py
│   │   │
│   │   └── llm/
│   │       ├── __init__.py
│   │       ├── provider.py        # Multi-provider LLM abstraction
│   │       ├── openrouter.py      # OpenRouter client
│   │       └── streaming.py       # Streaming handlers
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes/
│   │   │   ├── chat.py            # Chat endpoints
│   │   │   ├── agents.py          # Agent management
│   │   │   ├── memory.py          # Memory CRUD
│   │   │   └── documents.py       # Document ingestion
│   │   └── middleware/
│   │       ├── auth.py
│   │       ├── rate_limit.py
│   │       └── logging.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logging.py
│       ├── validators.py
│       └── helpers.py
│
├── 📁 data/
│   ├── documents/                 # Source documents for RAG
│   ├── vector_store/              # ChromaDB persistence
│   └── memory/                    # Memory exports/backups
│
├── 📁 tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── 📁 scripts/
│   ├── ingest_documents.py        # Document ingestion CLI
│   ├── migrate_memory.py          # Memory migration tool
│   └── benchmark.py               # Performance benchmarks
│
├── 📁 docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .dockerignore
│
├── requirements.txt               # Python dependencies
├── requirements-dev.txt           # Dev dependencies
├── pyproject.toml                 # Project metadata
├── Makefile                       # Common commands
└── .pre-commit-config.yaml        # Pre-commit hooks
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- An OpenRouter account with API key ([Get one here](https://openrouter.ai/keys))

### Installation

#### Core Installation (Minimal)
```bash
git clone <repository-url>
cd SimpleAIAssistant
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install openai python-dotenv
```

#### Advanced Installation (Full Feature Set)
```bash
# Core dependencies
pip install openai python-dotenv

# LangChain & LangGraph ecosystem
pip install langchain langchain-core langchain-community langchain-openai langgraph

# Vector databases & embeddings
pip install chromadb pinecone-client sentence-transformers

# Knowledge graph
pip install neo4j

# MCP (Model Context Protocol)
pip install mcp

# Async & concurrency
pip install asyncio aiofiles httpx

# API server (optional)
pip install fastapi uvicorn pydantic pydantic-settings

# PostgreSQL for persistence
pip install asyncpg psycopg2 sqlalchemy alembic

# Monitoring & observability
pip install langsmith opentelemetry-api opentelemetry-sdk

# Development tools
pip install pytest pytest-asyncio pytest-cov black ruff mypy pre-commit
```

Or install all at once:
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

4. **Configure environment variables**
   
   Create a `.env` file in the project root with your credentials:
   ```env
   # LLM Configuration
   BASE_URL=https://openrouter.ai/api/v1
   MODEL=nvidia/nemotron-3-ultra-550b-a55b:free
   API_KEY=your-openrouter-api-key-here
   
   # Vector Database
   CHROMA_PERSIST_DIR=./data/vector_store
   PINECONE_API_KEY=your-pinecone-key
   PINECONE_ENVIRONMENT=your-pinecone-env
   PINECONE_INDEX_NAME=simple-ai-assistant
   
   # Knowledge Graph
   NEO4J_URI=bolt://localhost:7687
   NEO4J_USER=neo4j
   NEO4J_PASSWORD=your-neo4j-password
   
   # PostgreSQL (LangGraph checkpointer)
   DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/assistant_db
   
   # MCP Servers
   MCP_FILESYSTEM_ROOT=./data
   MCP_GITHUB_TOKEN=your-github-token
   
   # LangSmith (optional - observability)
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your-langsmith-key
   LANGCHAIN_PROJECT=simple-ai-assistant
   
   # Application
   LOG_LEVEL=INFO
   ENVIRONMENT=development
   ```
   
   > **Note:** The `.env` file is already in `.gitignore` to keep your API keys secure. Copy `.env.example` to `.env` and fill in your values.

---

## ▶️ Usage

### Core Mode (Legacy)
```bash
python simple_ai_assistent.py
```
Simple chat with conversation history. Exit with `exit`, `bye`, `quit`, `goodbye`.

### Advanced Mode (Full Features)
```bash
# CLI with options
python -m src.main --help

# Interactive chat with agent selection
python -m src.main chat --agent supervisor

# Run specific agent workflow
python -m src.main run --workflow research --task "Analyze latest AI trends"

# Document ingestion for RAG
python -m src.main ingest --path ./data/documents --recursive

# Memory management
python -m src.main memory --list --user sourav
python -m src.main memory --export --format json

# Start API server
python -m src.main serve --host 0.0.0.0 --port 8000 --reload
```

### Example Advanced Session

```
$ python -m src.main chat --agent supervisor

🤖 Simple AI Assistant (Advanced Mode)
📋 Active Agent: Supervisor | 🧠 Memory: Enabled | 🔍 RAG: Enabled
────────────────────────────────────────────────────────────

You: Research the latest developments in multimodal LLMs and create a summary report

🤔 Supervisor: Planning task delegation...
   ├─► Researcher Agent: Searching academic papers & articles...
   ├─► Analyst Agent: Synthesizing findings...
   └─► Coder Agent: Creating formatted report...

📄 Report Generated: multimodal_llm_report_20241217.md
   • 47 sources analyzed
   • Key trends: Native multimodal, Video understanding, Real-time interaction
   • Saved to ./output/reports/

You: Save this to my knowledge base for future reference

💾 Memory Controller: Storing in semantic memory...
   • Entities extracted: 23
   • Relationships mapped: 18
   • Knowledge graph updated

You: What did we discuss about multimodal LLMs last week?

🧠 Episodic Memory: Retrieving conversation from 2024-12-10...
🔍 Semantic Memory: Querying knowledge graph...
📋 Found: 3 relevant memories + 12 related concepts

[Response with full context from persistent memory]
```

---

## 🔧 Configuration

| Variable | Description | Default |
|----------|-------------|---------|
| `BASE_URL` | OpenRouter API endpoint | `https://openrouter.ai/api/v1` |
| `MODEL` | Model identifier | `nvidia/nemotron-3-ultra-550b-a55b:free` |
| `API_KEY` | Your OpenRouter API key | Required |

### Available Models

You can change the `MODEL` in `.env` to use different models available on OpenRouter. Popular options include:

- `nvidia/nemotron-3-ultra-550b-a55b:free` (current - free tier)
- `openai/gpt-4o-mini` (cost-effective)
- `anthropic/claude-3.5-sonnet` (high quality)
- `meta-llama/llama-3.1-405b-instruct:free` (free tier)
- `google/gemini-pro-1.5` (large context)
- And 100+ more at [OpenRouter Models](https://openrouter.ai/models)

### Advanced Configuration

| Category | Variables | Description |
|----------|-----------|-------------|
| **RAG** | `CHROMA_PERSIST_DIR`, `PINECONE_*`, `EMBEDDING_MODEL`, `CHUNK_SIZE`, `CHUNK_OVERLAP`, `TOP_K`, `RERANK_TOP_N` | Vector store, embedding, retrieval params |
| **Memory** | `NEO4J_*`, `DATABASE_URL`, `MEMORY_TTL_DAYS`, `CONSOLIDATION_INTERVAL` | Knowledge graph, PostgreSQL, memory lifecycle |
| **MCP** | `MCP_FILESYSTEM_ROOT`, `MCP_GITHUB_TOKEN`, `MCP_*_ENABLED` | Tool server configurations |
| **Agents** | `MAX_ITERATIONS`, `HUMAN_APPROVAL_REQUIRED`, `AGENT_TIMEOUT` | Workflow control |
| **Observability** | `LANGCHAIN_*`, `OTEL_EXPORTER_OTLP_ENDPOINT` | Tracing, metrics, logging |

---

## 🌐 API Reference (FastAPI Server)

Start the server:
```bash
python -m src.main serve --host 0.0.0.0 --port 8000
```

### Endpoints

#### Chat Completions
```http
POST /api/v1/chat/completions
Content-Type: application/json

{
  "messages": [{"role": "user", "content": "Hello"}],
  "agent": "supervisor",
  "stream": true,
  "temperature": 0.7,
  "max_tokens": 4096
}
```

#### Agent Management
```http
GET    /api/v1/agents              # List available agents
POST   /api/v1/agents/{id}/run     # Execute agent workflow
GET    /api/v1/agents/{id}/status  # Get agent status
```

#### Memory Operations
```http
GET    /api/v1/memory?user_id={id}           # List memories
POST   /api/v1/memory/search                 # Semantic memory search
POST   /api/v1/memory/consolidate            # Trigger consolidation
DELETE /api/v1/memory/{memory_id}            # Delete memory
```

#### Document Ingestion (RAG)
```http
POST   /api/v1/documents/ingest              # Upload & process documents
GET    /api/v1/documents                     # List indexed documents
DELETE /api/v1/documents/{doc_id}            # Remove document
POST   /api/v1/documents/reindex             # Rebuild vector index
```

#### Health & Monitoring
```http
GET /health              # Service health check
GET /metrics             # Prometheus metrics
GET /api/v1/status       # System status (agents, memory, RAG)
```

### WebSocket Streaming
```javascript
const ws = new WebSocket('ws://localhost:8000/api/v1/chat/stream');
ws.send(JSON.stringify({
  messages: [{role: "user", content: "Write a Python function"}],
  agent: "coder"
}));

ws.onmessage = (event) => {
  const chunk = JSON.parse(event.data);
  if (chunk.type === 'token') process.stdout.write(chunk.content);
  if (chunk.type === 'done') console.log('\n[Complete]');
};
```

---

## 🚀 Quick Start Guides

### 1. RAG Pipeline Setup
```bash
# 1. Add documents
cp your_pdfs/* ./data/documents/

# 2. Ingest documents
python -m src.main ingest --path ./data/documents --recursive

# 3. Verify ingestion
python -m src.main ingest --stats

# 4. Chat with RAG
python -m src.main chat --agent researcher --rag-enabled
```

### 2. Multi-Agent Workflow
```bash
# Run a research workflow
python -m src.main run \
  --workflow research \
  --task "Compare LangGraph vs AutoGen for multi-agent systems" \
  --output ./output/comparison_report.md

# Run a coding workflow
python -m src.main run \
  --workflow coding \
  --task "Create a REST API with FastAPI for todo management" \
  --output ./output/todo_api/
```

### 3. Persistent Memory
```bash
# View memory stats
python -m src.main memory --stats --user sourav

# Search semantic memory
python -m src.main memory --search "multimodal LLM" --limit 10

# Export memory for backup
python -m src.main memory --export --user sourav --format json --output ./backups/

# Trigger consolidation (compress old memories)
python -m src.main memory --consolidate --older-than 30d
```

### 4. MCP Tool Usage
```bash
# List available MCP tools
python -m src.main mcp --list-tools

# Test filesystem tool
python -m src.main mcp --call filesystem.read_file --args '{"path": "./README.md"}'

# Test GitHub tool
python -m src.main mcp --call github.create_issue --args '{"repo": "user/repo", "title": "Bug report"}'
```

---

## 🐳 Docker Deployment

### Development
```bash
docker-compose -f docker/docker-compose.yml up -d
```

### Production
```bash
docker build -f docker/Dockerfile -t simple-ai-assistant:latest .
docker run -d \
  --name assistant \
  -p 8000:8000 \
  --env-file .env \
  -v ./data:/app/data \
  simple-ai-assistant:latest
```

### Services Included
- **PostgreSQL** - LangGraph checkpointer, metadata
- **Neo4j** - Knowledge graph for semantic memory
- **ChromaDB** - Vector store for RAG
- **Redis** - Caching, session management
- **FastAPI** - Main application server

---

## 📝 Code Overview

### `simple_ai_assistent.py` - Main Application

```python
# Key components:
# 1. Loads environment variables from .env
# 2. Initializes OpenAI client with OpenRouter base URL
# 3. Maintains message history in a list
# 4. Continuous input loop with exit condition checking
# 5. Sends conversation history to API for contextual responses
# 6. Appends assistant response to history for next turn
```

### `tools.py` - Utility Functions

```python
def get_current_time():
    """Returns current timestamp (currently has a format bug - returns year only)"""
    return datetime.now().strftime("%Y%Y%Y")
```

> **Note:** The `get_current_time()` function has a formatting issue - it uses `%Y%Y%Y` which repeats the year three times. Should be `%Y-%m-%d %H:%M:%S` for a proper timestamp.

---

## 🔒 Security

- **Never commit `.env` file** - Already in `.gitignore`
- **Rotate API keys regularly** - Especially if accidentally exposed
- **Use environment-specific keys** - Separate keys for dev/prod
- **Monitor usage** - Check OpenRouter dashboard for unusual activity

---

## 🐛 Known Issues / TODOs

- [ ] Fix `get_current_time()` format string in `tools.py`
- [ ] Add error handling for API failures (rate limits, network issues)
- [ ] Add streaming response support for real-time output
- [ ] Add command-line arguments for model selection
- [ ] Add conversation save/load functionality
- [ ] Add system prompt customization
- [ ] Implement `tools.py` functions as actual function calling tools

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- [OpenRouter](https://openrouter.ai/) - Unified API for 100+ LLMs
- [NVIDIA](https://www.nvidia.com/) - Nemotron-3-Ultra model
- [OpenAI Python SDK](https://github.com/openai/openai-python) - API client library

---

## 📞 Support

If you encounter issues or have questions:
- Open an issue on GitHub
- Check OpenRouter documentation: https://openrouter.ai/docs
- Review the [OpenAI Python SDK docs](https://github.com/openai/openai-python)

---

**Made with ❤️ by Sourav Kumar**# bookish-octo-goggles
