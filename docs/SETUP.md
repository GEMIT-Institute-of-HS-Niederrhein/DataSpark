# DataSpark Setup Guide

## Overview

DataSpark is an automation demo that showcases AI agent creation and interaction using n8n and LangChain. It demonstrates how to build agentic workflows and integrate LLMs via API or self-hosted models for a bio-economy use case: automated idea evaluation.

## Architecture

The demo consists of three main services:

1. **n8n**: Workflow automation platform for building and orchestrating AI agents
2. **Ollama**: Self-hosted LLM inference server (optional, for local models)
3. **Qdrant**: Vector database for knowledge storage and semantic search

## Prerequisites

- Docker and Docker Compose installed
- At least 8GB of RAM
- For API-based LLMs: OpenAI API key (or similar)
- For self-hosted models: Additional 4GB+ RAM for Ollama

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/GEMIT-Institute-of-HS-Niederrhein/DataSpark.git
cd DataSpark
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your configuration
nano .env
```

Update the following variables:
- `OPENAI_API_KEY`: Your OpenAI API key (if using API-based LLMs)
- `N8N_USER` and `N8N_PASSWORD`: n8n login credentials

### 3. Start Services

```bash
./start.sh
```

Or manually:

```bash
docker-compose up -d
```

### 4. Access n8n

Open your browser and navigate to:
- **URL**: http://localhost:5678
- **Username**: admin (or your configured value)
- **Password**: changeme (or your configured value)

## Setting Up the Bio-Economy Evaluator

### Import the Workflow

1. Log into n8n
2. Click "Import from File" 
3. Select `n8n/workflows/bio-economy-evaluator.json`
4. Activate the workflow

### Configure LLM Integration

#### Option A: Using OpenAI API

1. In n8n, go to **Credentials**
2. Add **OpenAI** credentials
3. Enter your API key
4. Select in the workflow's LLM node

#### Option B: Using Self-Hosted Ollama

1. Pull a model:
   ```bash
   docker exec -it dataspark-ollama ollama pull llama2
   # Or other models: mistral, codellama, etc.
   ```

2. In n8n workflow, replace OpenAI node with Ollama node
3. Set base URL to: `http://ollama:11434`

## Using the Demo

### Test the Idea Evaluator

Send a POST request to the webhook:

```bash
curl -X POST http://localhost:5678/webhook/evaluate-idea \
  -H "Content-Type: application/json" \
  -d '{
    "idea": "Develop biodegradable packaging materials from algae cultivation that can replace petroleum-based plastics in the food industry"
  }'
```

### Sample Ideas

Sample bio-economy ideas are available in `data/sample-bio-economy-ideas.json`.

## LangChain Integration

The repository includes Python examples for building agents with LangChain in the `agents/` directory.

### Running LangChain Agents

1. Install dependencies:
   ```bash
   pip install langchain openai ollama qdrant-client
   ```

2. Run example:
   ```bash
   python agents/langchain_agents.py
   ```

## Customization

### Adding Knowledge to Vector Database

1. Access Qdrant dashboard: http://localhost:6333/dashboard
2. Create a collection named `bio-economy-knowledge`
3. Upload your knowledge base documents

### Creating Custom Workflows

1. In n8n, create a new workflow
2. Add nodes for your specific use case
3. Connect to LLM agents and tools
4. Test and activate

## Troubleshooting

### Services Not Starting

```bash
# Check logs
docker-compose logs -f

# Restart services
docker-compose restart
```

### Memory Issues with Ollama

If running on limited resources, use smaller models:
```bash
docker exec -it dataspark-ollama ollama pull llama2:7b
```

### n8n Connection Issues

Ensure ports 5678, 11434, and 6333 are not in use:
```bash
netstat -tuln | grep -E '5678|11434|6333'
```

## Advanced Configuration

### Using External LLM APIs

Besides OpenAI, you can integrate:
- Anthropic Claude
- Google PaLM
- Cohere
- Azure OpenAI

Configure credentials in n8n and update workflow nodes accordingly.

### Scaling for Production

For production deployments:
1. Use external databases for n8n
2. Set up proper authentication and HTTPS
3. Configure resource limits in docker-compose.yml
4. Use orchestration platforms (Kubernetes) for scaling

## Resources

- [n8n Documentation](https://docs.n8n.io/)
- [LangChain Documentation](https://python.langchain.com/)
- [Ollama Models](https://ollama.ai/library)
- [Qdrant Documentation](https://qdrant.tech/documentation/)

## Support

For issues and questions, please open an issue on GitHub.
