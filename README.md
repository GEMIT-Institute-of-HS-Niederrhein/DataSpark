# DataSpark

An automation demo showcasing AI agent creation and interaction using n8n and LangChain. Build agentic workflows and integrate LLMs via API or self-hosted models. The entire demo runs in Docker for easy startup and testing.

## Overview

DataSpark demonstrates an intelligent automation system for evaluating bio-economy business ideas using AI agents. The system combines workflow orchestration (n8n), large language models (OpenAI API or self-hosted Ollama), and vector databases (Qdrant) to provide automated, consistent, and comprehensive idea assessments.

## Features

- 🤖 **AI Agent Workflows**: Visual workflow builder with n8n
- 🧠 **Flexible LLM Integration**: Use OpenAI API or self-hosted models (Ollama)
- 📚 **Vector Knowledge Base**: Semantic search with Qdrant
- 🌱 **Bio-Economy Use Case**: Automated idea evaluation against sustainability, market viability, and technical feasibility
- 🐳 **Docker-Based**: Complete stack runs with docker-compose
- 🔧 **Extensible**: Built on LangChain for easy customization

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   n8n       │────▶│  LLM Agent  │────▶│   Qdrant    │
│  Workflows  │     │ (OpenAI or  │     │  Vector DB  │
│             │     │   Ollama)   │     │             │
└─────────────┘     └─────────────┘     └─────────────┘
```

## Quick Start

### Prerequisites

- Docker and Docker Compose
- 8GB+ RAM (12GB+ for self-hosted models)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/GEMIT-Institute-of-HS-Niederrhein/DataSpark.git
cd DataSpark
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

3. Start services:
```bash
./start.sh
```

### Access Points

- **n8n Dashboard**: http://localhost:5678 (admin/changeme)
- **Ollama API**: http://localhost:11434
- **Qdrant Dashboard**: http://localhost:6333/dashboard

## Usage

### Import Bio-Economy Workflow

1. Access n8n at http://localhost:5678
2. Click "Import from File"
3. Select `n8n/workflows/bio-economy-evaluator.json`
4. Configure your LLM credentials (OpenAI or Ollama)
5. Activate the workflow

### Evaluate an Idea

Send a POST request to the webhook:

```bash
curl -X POST http://localhost:5678/webhook/evaluate-idea \
  -H "Content-Type: application/json" \
  -d '{
    "idea": "Develop biodegradable packaging from algae cultivation"
  }'
```

### Using Self-Hosted Models

Pull a model with Ollama:

```bash
docker exec -it dataspark-ollama ollama pull llama2
```

## Documentation

- [Setup Guide](docs/SETUP.md) - Detailed installation and configuration
- [Architecture](docs/ARCHITECTURE.md) - System design and components
- [Use Case](docs/USE_CASE.md) - Bio-economy evaluation scenarios

## Project Structure

```
DataSpark/
├── docker-compose.yml          # Service orchestration
├── .env.example                # Environment template
├── start.sh                    # Startup script
├── n8n/
│   └── workflows/              # n8n workflow definitions
│       └── bio-economy-evaluator.json
├── agents/
│   └── langchain_agents.py     # LangChain agent examples
├── data/
│   └── sample-bio-economy-ideas.json
├── docs/                       # Documentation
└── requirements.txt            # Python dependencies
```

## LLM Options

### Option 1: OpenAI API (Recommended for Getting Started)

- Fast and reliable
- Latest models (GPT-4, etc.)
- Requires API key and usage fees

### Option 2: Self-Hosted with Ollama

- Run locally, no API costs
- Privacy-friendly (data stays on-premise)
- Requires more computational resources

## Customization

### Add Your Own Knowledge Base

1. Access Qdrant at http://localhost:6333/dashboard
2. Create or update collections
3. Upload domain-specific documents
4. Update n8n workflow to query your data

### Create Custom Agents

1. Use LangChain examples in `agents/` directory
2. Define agent roles and tools
3. Build workflows in n8n
4. Connect to your data sources

## Use Cases

The demo showcases bio-economy idea evaluation, but the architecture supports:

- Research proposal assessment
- Product concept validation
- Market analysis automation
- Technical feasibility studies
- Grant application screening
- Innovation portfolio management

## Technologies

- **n8n**: Workflow automation platform
- **LangChain**: Agent framework for LLM applications
- **Ollama**: Self-hosted LLM inference server
- **Qdrant**: Vector database for semantic search
- **Docker**: Containerization and orchestration

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is provided as a demo and reference implementation.

## Support

For questions and support, please open an issue on GitHub.
