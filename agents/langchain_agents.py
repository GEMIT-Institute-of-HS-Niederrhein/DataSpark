"""
DataSpark Agent Configuration Examples
Using LangChain for Bio-Economy Idea Evaluation
"""

from langchain.agents import initialize_agent, Tool, AgentType
from langchain.llms import OpenAI, Ollama
from langchain.memory import ConversationBufferMemory
from langchain.vectorstores import Qdrant
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceEmbeddings
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
import os

# Example 1: Using OpenAI API
def create_openai_agent():
    """
    Create an agent using OpenAI API for idea evaluation
    """
    llm = OpenAI(
        temperature=0.7,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        model_name="gpt-4"
    )
    
    tools = [
        Tool(
            name="Bio-Economy Knowledge Base",
            func=query_knowledge_base,
            description="Search the bio-economy knowledge base for relevant information about sustainability, market trends, and technical feasibility."
        ),
        Tool(
            name="Market Analysis",
            func=analyze_market,
            description="Analyze market viability, competition, and potential revenue streams for bio-economy ideas."
        ),
        Tool(
            name="Sustainability Calculator",
            func=calculate_sustainability,
            description="Calculate environmental impact and sustainability metrics for proposed bio-economy solutions."
        )
    ]
    
    memory = ConversationBufferMemory(memory_key="chat_history")
    
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
        memory=memory,
        verbose=True
    )
    
    return agent


# Example 2: Using Self-Hosted Ollama
def create_ollama_agent():
    """
    Create an agent using self-hosted Ollama for local LLM inference
    """
    llm = Ollama(
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        model="llama2",
        temperature=0.7
    )
    
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    
    # Connect to Qdrant vector store
    vectorstore = Qdrant(
        url=os.getenv("QDRANT_URL", "http://localhost:6333"),
        collection_name="bio-economy-knowledge",
        embeddings=embeddings
    )
    
    tools = [
        Tool(
            name="Vector Search",
            func=vectorstore.similarity_search,
            description="Search the knowledge base using semantic similarity."
        )
    ]
    
    agent = initialize_agent(
        tools,
        llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )
    
    return agent


# Example 3: Evaluation Chain
def create_evaluation_chain():
    """
    Create a specialized evaluation chain for bio-economy ideas
    """
    template = """
    You are an expert evaluator for bio-economy business ideas.
    
    Evaluate the following idea based on these criteria:
    1. Sustainability Impact (1-10)
    2. Market Viability (1-10)
    3. Technical Feasibility (1-10)
    4. Innovation Level (1-10)
    5. Scalability (1-10)
    
    Idea: {idea}
    
    Provide a structured evaluation with:
    - Overall score
    - Detailed assessment for each criterion
    - Top 3 strengths
    - Top 3 weaknesses
    - Recommendations
    
    Evaluation:
    """
    
    prompt = PromptTemplate(
        template=template,
        input_variables=["idea"]
    )
    
    llm = OpenAI(temperature=0.7)
    chain = LLMChain(llm=llm, prompt=prompt)
    
    return chain


# Helper functions (placeholder implementations)
def query_knowledge_base(query: str) -> str:
    """Query the bio-economy knowledge base"""
    return f"Knowledge base results for: {query}"


def analyze_market(idea: str) -> str:
    """Analyze market viability"""
    return f"Market analysis for: {idea}"


def calculate_sustainability(idea: str) -> str:
    """Calculate sustainability metrics"""
    return f"Sustainability metrics for: {idea}"


# Example usage
if __name__ == "__main__":
    # Using OpenAI API
    print("Creating OpenAI-based agent...")
    openai_agent = create_openai_agent()
    
    # Using self-hosted Ollama
    print("Creating Ollama-based agent...")
    ollama_agent = create_ollama_agent()
    
    # Using evaluation chain
    print("Creating evaluation chain...")
    eval_chain = create_evaluation_chain()
    
    # Example evaluation
    sample_idea = "Develop biodegradable packaging from algae"
    result = eval_chain.run(idea=sample_idea)
    print(result)
