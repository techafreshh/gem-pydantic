import asyncio
import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.mcp import MCPServerStdio
import logfire

# Load environment variables (for API keys)
load_dotenv()

# Configure Logfire for observability
logfire.configure(send_to_logfire=False)  # Set to True if you have a Logfire token
logfire.instrument_pydantic_ai()

# Define the MCP server connection
# Using the absolute path to the venv python to ensure it works correctly on Windows
venv_python = r"C:\Users\h\Desktop\rl python\gem_pydantic\.venv\Scripts\python.exe"
mcp_server = MCPServerStdio(
    venv_python,
    args=['weather_mcp.py'],
)

# Create the agent and attach the MCP server as a toolset
agent = Agent(
    'openrouter:mistralai/mistral-nemo',
    toolsets=[mcp_server],
    instructions="You are a helpful assistant. Use the provided tools to answer questions.",
)

async def main():
    # Use the agent as an async context manager to handle MCP server lifecycle
    async with agent:
        print("--- Running Agent with MCP ---")
        
        # Test the 'get_time' tool from MCP
        result = await agent.run("What time is it right now?")
        print(f"Agent Response (Time): {result.output}")
        
        print("-" * 30)
        
        # Test the 'echo' tool from MCP
        result = await agent.run("Can you echo 'Pydantic AI + MCP is awesome!'?")
        print(f"Agent Response (Echo): {result.output}")

if __name__ == "__main__":
    asyncio.run(main())
