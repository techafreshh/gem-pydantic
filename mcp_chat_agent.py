import asyncio
from rich.markdown import Markdown
import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage
from pydantic_ai.mcp import MCPServerStdio, MCPServerStreamableHTTP
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# --- Connecting to External MCPs ---
# There are two primary ways to connect to external MCP servers in Pydantic AI:

# 1. Via HTTP SSE (Server-Sent Events) - common for Docker gateways or remote servers
# Uncomment and modify the URL for your Docker gateway:
# mcp_server = MCPServerStreamableHTTP("http://localhost:8000/sse")

# 2. Via Stdio - common for local scripts, docker run, or npx commands

# MCP Server 1: Memory (graph-based memory)
mcp_memory = MCPServerStdio('npx', args=['-y', '@modelcontextprotocol/server-memory'])

# MCP Server 2: Fetch (for reading web content)
mcp_fetch = MCPServerStdio('npx', args=['-y', '@modelcontextprotocol/server-fetch'])

# MCP Server 3: Sequential Thinking (for complex problem solving)
mcp_thinking = MCPServerStdio('npx', args=['-y', '@modelcontextprotocol/server-sequential-thinking'])

# Define the Agent and attach ALL the external MCP toolsets
agent = Agent(
    'openrouter:mistralai/mistral-nemo',
    toolsets=[mcp_memory, mcp_fetch, mcp_thinking],
    instructions='You are a friendly and helpful chat assistant with access to several external MCP tools (Memory, Web Fetch, and Sequential Thinking). Remember the users previous messages to provide context-aware responses.',
)

async def main():
    console.clear()
    console.print(Panel.fit(
        "[bold blue]Pydantic AI Chat Agent (External MCP)[/bold blue]\n[italic]Type 'exit' or 'quit' to end the conversation.[/italic]",
        border_style="blue"
    ))
    
    # Store the conversation history
    history: list[ModelMessage] = []
    
    # We must run the agent inside its async context manager to handle the MCP lifecycle (startup/shutdown)
    console.print("[dim]Connecting to external MCP server...[/dim]")
    async with agent:
        console.print("[green]Connected to MCP successfully![/green]")
        while True:
            try:
                # Get user input
                user_input = Prompt.ask("\n[bold green]You[/bold green]")
                
                if user_input.lower() in ["exit", "quit"]:
                    console.print("[yellow]Goodbye![/yellow]")
                    break
                
                # Run the agent with history
                with console.status("[bold blue]Thinking...[/bold blue]"):
                    # Use run() instead of run_sync() since we are in an async context
                    result = await agent.run(user_input, message_history=history)
                
                # Update history with the full dialogue so far
                history = result.all_messages()
                
                # Display agent response
                console.print(f"\n[bold cyan]Assistant[/bold cyan]")
                console.print(Markdown(result.output))
                
            except KeyboardInterrupt:
                console.print("\n[yellow]Conversation ended.[/yellow]")
                break
            except Exception as e:
                console.print(f"\n[bold red]Error:[/bold red] {e}")
                break

if __name__ == "__main__":
    asyncio.run(main())
