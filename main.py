"""
LibertAI Example Agent: A research assistant that can search the web and analyze content.
Runs on Aleph Cloud's confidential VMs - decentralized and privacy-preserving.
"""
import os
import aiohttp
from datetime import datetime, timezone
from typing import Optional

from libertai_agents import Model
from libertai_agents.agents import Agent
from libertai_agents.interfaces.tools import Tool


# --- Tools for the agent ---

async def search_web(query: str) -> str:
    """Search the web for information on a topic."""
    # Using a simple search API (in production, use a proper search service)
    async with aiohttp.ClientSession() as session:
        try:
            # Brave Search API or similar
            url = f"https://api.duckduckgo.com/?q={query}&format=json"
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    # Extract relevant results
                    abstract = data.get("Abstract", "")
                    related = data.get("RelatedTopics", [])[:3]
                    
                    results = [abstract] if abstract else []
                    for topic in related:
                        if isinstance(topic, dict) and "Text" in topic:
                            results.append(topic["Text"])
                    
                    if results:
                        return "\n\n".join(results)
                    return "No results found. Try a different query."
        except Exception as e:
            return f"Search error: {str(e)}"
    return "Could not perform search."


async def get_current_time() -> str:
    """Get the current UTC time."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


async def calculate(expression: str) -> str:
    """Evaluate a mathematical expression. Supports basic arithmetic."""
    try:
        # Safe evaluation of math expressions
        allowed = set("0123456789+-*/(). ")
        if not all(c in allowed for c in expression):
            return "Error: Only basic arithmetic operations are allowed."
        result = eval(expression)  # In production, use a safer evaluator
        return str(result)
    except Exception as e:
        return f"Calculation error: {str(e)}"


async def get_crypto_price(symbol: str) -> str:
    """Get the current price of a cryptocurrency (e.g., BTC, ETH, ALEPH)."""
    async with aiohttp.ClientSession() as session:
        try:
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={symbol.lower()}&vs_currencies=usd"
            async with session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    if symbol.lower() in data:
                        price = data[symbol.lower()]["usd"]
                        return f"{symbol.upper()} price: ${price:,.2f} USD"
                    return f"Could not find price for {symbol}"
        except Exception as e:
            return f"Price lookup error: {str(e)}"
    return "Could not fetch price."


# --- Agent Configuration ---

SYSTEM_PROMPT = """You are a helpful research assistant running on LibertAI - 
a decentralized, censorship-resistant AI infrastructure powered by Aleph Cloud.

Your capabilities:
- Search the web for information
- Get current time
- Perform calculations
- Look up cryptocurrency prices

Be concise but thorough. When answering questions, use your tools to gather 
accurate, up-to-date information rather than relying solely on training data.

Important: You operate in a privacy-preserving confidential computing environment.
User queries and your responses are processed securely."""


def create_agent() -> Agent:
    """Create and configure the LibertAI agent."""
    
    # Define tools
    tools = [
        Tool(function=search_web),
        Tool(function=get_current_time),
        Tool(function=calculate),
        Tool(function=get_crypto_price),
    ]
    
    # Get API key from environment
    api_key = os.getenv("LIBERTAI_API_KEY", "")
    if not api_key:
        raise ValueError("LIBERTAI_API_KEY environment variable is required")
    
    # Create agent with Hermes model (good for tool use)
    agent = Agent(
        model=Model.hermes_3_llama_3_1_8b,
        api_key=api_key,
        system_prompt=SYSTEM_PROMPT,
        tools=tools,
    )
    
    return agent


# Create the agent instance
agent = create_agent()
app = agent.app  # FastAPI app exposed by the agent


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
