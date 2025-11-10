# DataSpark Architecture

## System Overview

DataSpark demonstrates an AI agent automation system for bio-economy idea evaluation. The architecture combines workflow orchestration (n8n), large language models (via API or self-hosted), and vector databases for intelligent decision-making.

## Components

### 1. n8n Workflow Automation Platform

**Purpose**: Orchestrates the entire agent workflow, connecting different services and processing steps.

**Key Features**:
- Visual workflow builder
- Webhook endpoints for API integration
- Built-in nodes for HTTP requests, data transformation, and conditionals
- LangChain integration for AI agents
- Credential management for API keys

**Role in Demo**:
- Receives idea submissions via webhook
- Coordinates between LLM, vector search, and external data sources
- Aggregates results and returns structured evaluations

### 2. Large Language Models (LLMs)

**Option A: API-Based (OpenAI, Anthropic, etc.)**
- Cloud-hosted models
- Pay-per-use pricing
- Lower latency
- Latest model capabilities

**Option B: Self-Hosted (Ollama)**
- Local model inference
- Privacy-friendly (data stays on-premise)
- No API costs
- Customizable model selection

**Role in Demo**:
- Analyzes business ideas
- Generates structured evaluations
- Provides reasoning and recommendations

### 3. Qdrant Vector Database

**Purpose**: Stores and retrieves knowledge using semantic similarity search.

**Key Features**:
- Vector embeddings storage
- Semantic search capabilities
- REST API for queries
- Web dashboard for management

**Role in Demo**:
- Stores bio-economy knowledge base
- Retrieves relevant context for idea evaluation
- Enables RAG (Retrieval-Augmented Generation) patterns

## Data Flow

```
1. User submits idea via webhook
   ↓
2. n8n workflow triggered
   ↓
3. Parallel processing:
   ├─→ LLM analyzes idea
   ├─→ Vector DB retrieves relevant knowledge
   └─→ External APIs search online data
   ↓
4. Results aggregated and combined
   ↓
5. Structured evaluation returned to user
```

## Agent Architecture

### Evaluation Agent

The bio-economy evaluation agent follows this structure:

1. **Input Processing**: Receives idea description
2. **Context Gathering**: 
   - Queries vector database for relevant domain knowledge
   - Searches external sources for market data
3. **Analysis**: LLM processes idea with context
4. **Scoring**: Evaluates against multiple criteria:
   - Sustainability impact
   - Market viability
   - Technical feasibility
   - Innovation level
   - Scalability
5. **Output Generation**: Returns structured evaluation with recommendations

## Integration Patterns

### Pattern 1: API-Based LLM with Cloud Vector DB

```
n8n ← → OpenAI API
  ↓
  ├─→ Pinecone/Weaviate (Cloud)
  └─→ External APIs
```

**Pros**: Easy setup, scalable, managed services
**Cons**: Costs, data leaves premises

### Pattern 2: Self-Hosted Everything

```
n8n ← → Ollama (Local)
  ↓
  ├─→ Qdrant (Local)
  └─→ External APIs
```

**Pros**: Privacy, no API costs, full control
**Cons**: Higher resource requirements, maintenance

### Pattern 3: Hybrid Approach

```
n8n ← → OpenAI API (analysis)
  ↓    ↓
  ↓    └─→ Ollama (summarization)
  ↓
  └─→ Qdrant (Local)
```

**Pros**: Balance of performance and cost
**Cons**: More complex configuration

## Security Considerations

1. **API Key Management**: Stored in n8n credentials, never in code
2. **Network Isolation**: Docker network keeps services isolated
3. **Authentication**: Basic auth on n8n (upgrade to OAuth for production)
4. **Data Privacy**: Option for fully local deployment

## Scalability

### Horizontal Scaling
- Multiple n8n instances behind load balancer
- Ollama cluster for distributed inference
- Qdrant sharding for large knowledge bases

### Vertical Scaling
- Increase container resources in docker-compose.yml
- Optimize models (quantization, smaller variants)
- Caching frequently accessed data

## Technology Stack

| Component | Technology | Version |
|-----------|------------|---------|
| Workflow Engine | n8n | latest |
| Self-Hosted LLM | Ollama | latest |
| Vector Database | Qdrant | latest |
| Agent Framework | LangChain | 0.1.x |
| Container Platform | Docker | 20.x+ |
| Orchestration | Docker Compose | 2.x+ |

## Extension Points

### Adding New Agent Types

1. Create new workflow in n8n
2. Define system prompts for agent role
3. Configure tools and data sources
4. Test and deploy

### Integrating Additional Data Sources

1. Add HTTP request nodes in n8n
2. Connect to APIs (databases, web services, etc.)
3. Transform data to agent-compatible format
4. Include in agent context

### Custom LLM Models

1. Pull models to Ollama: `ollama pull <model>`
2. Update workflow to use new model
3. Adjust temperature and parameters
4. Test performance

## Monitoring and Observability

- n8n execution logs (built-in)
- Docker logs: `docker-compose logs -f`
- Qdrant metrics via dashboard
- Ollama performance via API stats

## Future Enhancements

1. **Multi-Agent Collaboration**: Multiple specialized agents working together
2. **Learning Loop**: Feedback mechanism to improve evaluations
3. **Advanced RAG**: Fine-tuned embeddings for bio-economy domain
4. **Batch Processing**: Evaluate multiple ideas simultaneously
5. **Real-time Dashboard**: Visualization of agent activities and results
