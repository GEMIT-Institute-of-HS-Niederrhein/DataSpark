# DataSpark API Reference

## Bio-Economy Evaluator Webhook API

### Endpoint

```
POST http://localhost:5678/webhook/evaluate-idea
```

### Request

#### Headers

```
Content-Type: application/json
```

#### Body

```json
{
  "idea": "string"
}
```

**Parameters**:
- `idea` (string, required): The bio-economy business idea to evaluate. Should be a clear, descriptive statement of the concept.

#### Example Request

```bash
curl -X POST http://localhost:5678/webhook/evaluate-idea \
  -H "Content-Type: application/json" \
  -d '{
    "idea": "Develop biodegradable packaging materials from algae cultivation that can replace petroleum-based plastics in the food industry"
  }'
```

### Response

#### Success Response (200 OK)

```json
{
  "idea": "string",
  "evaluation": {
    "overall_score": 7.8,
    "criteria_scores": {
      "sustainability_impact": 9.0,
      "market_viability": 7.5,
      "technical_feasibility": 7.0,
      "innovation_level": 8.5,
      "scalability": 7.0
    },
    "strengths": [
      "High environmental impact potential",
      "Growing market demand for sustainable packaging",
      "Proven algae cultivation technology"
    ],
    "weaknesses": [
      "Higher production costs compared to traditional plastics",
      "Infrastructure requirements for algae farming",
      "Limited established distribution channels"
    ],
    "recommendations": [
      "Start with high-value niche markets (e.g., premium food brands)",
      "Partner with existing algae cultivation facilities",
      "Seek sustainability-focused investors and grants"
    ],
    "detailed_assessment": "string"
  },
  "sources": {
    "online": {
      "results": []
    },
    "knowledge_base": {
      "results": []
    }
  },
  "timestamp": "2024-11-10T12:00:00.000Z"
}
```

#### Error Response (400 Bad Request)

```json
{
  "error": "Missing required field: idea"
}
```

#### Error Response (500 Internal Server Error)

```json
{
  "error": "Internal processing error",
  "details": "string"
}
```

## Response Fields

### Top-Level Fields

- `idea` (string): The original idea that was evaluated
- `evaluation` (object): The evaluation results
- `sources` (object): Data sources used for evaluation
- `timestamp` (string): ISO 8601 timestamp of evaluation

### Evaluation Object

- `overall_score` (number): Overall score from 1-10
- `criteria_scores` (object): Individual criterion scores
  - `sustainability_impact` (number): Environmental and sustainability score (1-10)
  - `market_viability` (number): Market potential score (1-10)
  - `technical_feasibility` (number): Technical practicality score (1-10)
  - `innovation_level` (number): Innovation and novelty score (1-10)
  - `scalability` (number): Growth and scaling potential score (1-10)
- `strengths` (array): List of identified strengths
- `weaknesses` (array): List of identified weaknesses
- `recommendations` (array): Actionable recommendations
- `detailed_assessment` (string): Comprehensive written analysis

## Evaluation Criteria Details

### Sustainability Impact (1-10)

Evaluates environmental benefits and circular economy principles:
- Carbon footprint reduction
- Resource efficiency
- Waste minimization
- Biodiversity impact
- Circular economy alignment

### Market Viability (1-10)

Assesses commercial potential:
- Target market size
- Customer demand
- Competitive landscape
- Revenue potential
- Regulatory environment

### Technical Feasibility (1-10)

Evaluates technical practicality:
- Technology readiness level (TRL)
- Required resources
- Timeline to market
- Production scalability
- Technical risks

### Innovation Level (1-10)

Measures novelty and advancement:
- Uniqueness compared to existing solutions
- Technological advancement
- Intellectual property potential
- Disruptive potential

### Scalability (1-10)

Assesses growth potential:
- Operational scaling ability
- Market expansion possibilities
- Supply chain scalability
- Geographic expansion potential

## Usage Examples

### Python Example

```python
import requests
import json

url = "http://localhost:5678/webhook/evaluate-idea"

payload = {
    "idea": "Convert agricultural waste into bioethanol using enzymatic hydrolysis for rural energy production"
}

response = requests.post(url, json=payload)

if response.status_code == 200:
    result = response.json()
    print(f"Overall Score: {result['evaluation']['overall_score']}/10")
    print(f"\nStrengths:")
    for strength in result['evaluation']['strengths']:
        print(f"  - {strength}")
    print(f"\nRecommendations:")
    for rec in result['evaluation']['recommendations']:
        print(f"  - {rec}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
```

### JavaScript Example

```javascript
const axios = require('axios');

const evaluateIdea = async (idea) => {
  try {
    const response = await axios.post(
      'http://localhost:5678/webhook/evaluate-idea',
      { idea }
    );
    
    const { evaluation } = response.data;
    
    console.log(`Overall Score: ${evaluation.overall_score}/10`);
    console.log('\nCriteria Scores:');
    Object.entries(evaluation.criteria_scores).forEach(([key, value]) => {
      console.log(`  ${key}: ${value}/10`);
    });
    
    return response.data;
  } catch (error) {
    console.error('Error:', error.message);
  }
};

evaluateIdea('Develop mycelium-based construction materials for sustainable building');
```

### cURL with Multiple Ideas (Batch)

```bash
# Evaluate multiple ideas in sequence
for idea in \
  "Algae-based biodegradable packaging" \
  "Agricultural waste to biofuel conversion" \
  "Mycelium construction materials"
do
  echo "Evaluating: $idea"
  curl -X POST http://localhost:5678/webhook/evaluate-idea \
    -H "Content-Type: application/json" \
    -d "{\"idea\": \"$idea\"}" \
    -s | jq '.evaluation.overall_score'
  echo ""
done
```

## Rate Limits

Currently no rate limits are enforced on the demo webhook. For production use, consider:

- Implementing rate limiting in n8n
- Using API authentication
- Setting up request queuing for high volumes

## Authentication

The demo uses n8n's basic authentication:

```bash
# If basic auth is enabled
curl -X POST http://localhost:5678/webhook/evaluate-idea \
  -u "admin:changeme" \
  -H "Content-Type: application/json" \
  -d '{"idea": "your idea here"}'
```

For production, configure:
- OAuth 2.0
- API keys
- JWT tokens

## Error Handling

Common error scenarios:

### Missing Idea Field

```json
{
  "error": "Missing required field: idea"
}
```

**Solution**: Ensure request body includes the `idea` field.

### LLM Service Unavailable

```json
{
  "error": "LLM service unavailable",
  "details": "Connection timeout"
}
```

**Solution**: Check that Ollama is running or OpenAI API key is valid.

### Vector Database Error

```json
{
  "error": "Vector database query failed",
  "details": "Collection not found"
}
```

**Solution**: Ensure Qdrant is running and collection is created.

## Performance Considerations

- **Response Time**: Typical evaluation takes 5-15 seconds
- **Concurrent Requests**: Depends on LLM and system resources
- **Idea Length**: Optimal length is 50-500 words

## Extending the API

To add custom endpoints:

1. Create new workflow in n8n
2. Add webhook trigger
3. Define processing logic
4. Test with sample requests
5. Document in this file

## Support

For API issues:
- Check n8n workflow execution logs
- Verify service connectivity
- Review Docker container logs: `docker-compose logs -f n8n`
