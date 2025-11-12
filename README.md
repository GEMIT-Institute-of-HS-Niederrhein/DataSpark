# DataSpark

A self-hosted AI automation platform based on the [n8n Self-hosted AI Starter Kit](https://github.com/n8n-io/self-hosted-ai-starter-kit). Build AI workflows with n8n, Llama via Ollama, and vector search with Qdrant - all running locally with Docker.

## What's Included

- **n8n** - Low-code workflow automation platform with 400+ integrations
- **Ollama** - Run Llama 3.2 and other LLMs locally
- **Qdrant** - Vector database for semantic search
- **PostgreSQL** - Database for n8n

## Quick Start

### Prerequisites

- Docker and Docker Compose
- 8GB+ RAM (12GB+ recommended for better performance)
- For GPU support: NVIDIA or AMD GPU with appropriate drivers

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/GEMIT-Institute-of-HS-Niederrhein/DataSpark.git
cd DataSpark
```

2. **Set up environment variables**:
```bash
cp .env.example .env
```

3. **Start the services**:

For **CPU-only** (default):
```bash
docker compose --profile cpu up
```

For **NVIDIA GPU**:
```bash
docker compose --profile gpu-nvidia up
```

For **AMD GPU**:
```bash
docker compose --profile gpu-amd up
```

4. **Wait for setup to complete**:
   - First run will download Llama 3.2 (may take several minutes)
   - Workflows will be automatically imported
   - n8n will start on http://localhost:5678

### Access the Services

- **n8n Workflows**: http://localhost:5678
- **Ollama API**: http://localhost:11434
- **Qdrant Dashboard**: http://localhost:6333/dashboard

## Included Workflows

The starter kit includes two demo workflows for bio-economy idea evaluation:

1. **bio-economy-evaluator.json** - Uses OpenAI API
2. **bio-economy-evaluator-ollama.json** - Uses local Llama via Ollama

These workflows demonstrate:
- Processing webhook requests
- AI-powered content analysis
- Structured response generation

## Building Your Own Workflows

1. Open n8n at http://localhost:5678
2. Create a new workflow or duplicate an existing one
3. Use the available nodes:
   - **AI nodes**: Ollama, OpenAI, LangChain agents
   - **Vector DB**: Qdrant for semantic search
   - **Data processing**: Transform, filter, aggregate data
   - **Integrations**: 400+ apps and services

4. Save your workflow - it will persist in the PostgreSQL database

## Using Different LLM Models

### Pull additional models:

```bash
# List available models
docker exec ollama ollama list

# Pull a specific model
docker exec ollama ollama pull llama3.1
docker exec ollama ollama pull mistral
docker exec ollama ollama pull codellama
```

### Use in your workflows:

In n8n, configure the Ollama node with:
- **Base URL**: `http://ollama:11434`
- **Model**: Name of your pulled model (e.g., `llama3.2`)

## Project Structure

```
DataSpark/
├── docker-compose.yml          # Service orchestration
├── .env.example                # Environment template
├── n8n/
│   └── demo-data/
│       ├── workflows/          # Auto-imported workflows
│       └── credentials/        # Auto-imported credentials
├── shared/                     # Shared data between containers
└── README.md
```

## Storage and Persistence

All data persists in Docker volumes:
- `n8n_storage` - n8n workflows and settings
- `postgres_storage` - PostgreSQL database
- `ollama_storage` - Downloaded LLM models
- `qdrant_storage` - Vector database collections

## Stopping and Restarting

```bash
# Stop services
docker compose --profile cpu down

# Stop and remove volumes (⚠️ deletes all data)
docker compose --profile cpu down -v

# Restart services
docker compose --profile cpu up
```

## Common Use Cases

Build workflows for:
- **Document Analysis** - Process PDFs, extract insights
- **Chatbots** - Slack bots, Discord bots, custom chat interfaces
- **Data Enrichment** - Augment data with AI-generated content
- **Content Generation** - Create summaries, translations, reports
- **Semantic Search** - Find relevant information using vector embeddings
- **API Automation** - Integrate AI into your existing APIs

## Customization

### Add your own workflows:

1. Export your workflow from n8n as JSON
2. Place it in `n8n/demo-data/workflows/`
3. Restart the services to auto-import

### Configure credentials:

1. Create credentials in n8n UI (OpenAI, APIs, etc.)
2. Workflows can reference these credentials

### Mac Users:

If running Ollama locally on your Mac, uncomment in `.env`:
```bash
OLLAMA_HOST=host.docker.internal:11434
```

## Technologies

- **[n8n](https://n8n.io/)** - Workflow automation
- **[Ollama](https://ollama.ai/)** - Local LLM runtime
- **[Qdrant](https://qdrant.tech/)** - Vector database
- **[PostgreSQL](https://www.postgresql.org/)** - Relational database

## Based On

This project is built on the official [n8n Self-hosted AI Starter Kit](https://github.com/n8n-io/self-hosted-ai-starter-kit), providing a solid foundation for building AI-powered workflows.

## Support

- **n8n Documentation**: https://docs.n8n.io/
- **Ollama Models**: https://ollama.ai/library
- **Qdrant Docs**: https://qdrant.tech/documentation/

For issues specific to this project, please open an issue on GitHub.

## License

This project is provided as a demo and reference implementation.
