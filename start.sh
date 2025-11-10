#!/bin/bash

# DataSpark - Bio-Economy Demo Startup Script

set -e

echo "========================================"
echo "DataSpark Bio-Economy Demo Setup"
echo "========================================"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✓ .env file created. Please update with your API keys and configuration."
    echo ""
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "Starting DataSpark services..."
echo ""

# Start services with Docker Compose
docker-compose up -d

echo ""
echo "Waiting for services to start..."
sleep 10

echo ""
echo "========================================"
echo "Services Status"
echo "========================================"

# Check service status
docker-compose ps

echo ""
echo "========================================"
echo "Access Information"
echo "========================================"
echo ""
echo "n8n Automation Platform:"
echo "  → http://localhost:5678"
echo "  → Default credentials: admin / changeme"
echo ""
echo "Ollama (Self-hosted LLM):"
echo "  → http://localhost:11434"
echo ""
echo "Qdrant (Vector Database):"
echo "  → http://localhost:6333"
echo "  → Dashboard: http://localhost:6333/dashboard"
echo ""
echo "========================================"
echo "Next Steps"
echo "========================================"
echo ""
echo "1. Access n8n at http://localhost:5678"
echo "2. Import the bio-economy workflow from n8n/workflows/"
echo "3. Configure your LLM (OpenAI API or Ollama)"
echo "4. Test the idea evaluation agent"
echo ""
echo "To pull Ollama models, run:"
echo "  docker exec -it dataspark-ollama ollama pull llama2"
echo ""
echo "To stop all services:"
echo "  docker-compose down"
echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
