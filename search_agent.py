from rich.markdown import Markdown
import os
import requests
from dataclasses import dataclass
from dotenv import load_dotenv
from pydantic_ai import Agent, RunContext
from rich.console import Console
from rich.panel import Panel

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# 1. Define the Dependency type
@dataclass
class SearchConfig:
    base_url: str
    session: requests.Session

# 2. Configure the Agent with deps_type
agent = Agent(
    'openrouter:google/gemini-2.0-flash-001',
    deps_type=SearchConfig,
    instructions=(
        'You are a research assistant with access to web search. '
        'Use the searxng_search tool to find information on the web. '
        'Provide a concise summary based on the results found.'
    ),
)

@agent.tool
def searxng_search(ctx: RunContext[SearchConfig], query: str) -> str:
    """Search the web for a given query using a local SearXNG instance."""
    console.print(f"[italic gray](Searching for: {query})[/italic gray]")
    
    url = f"{ctx.deps.base_url}/search"
    params = {
        "q": query,
        "format": "json"  # We need json format to parse results
    }
    
    # Simple direct GET request matching search_test.py
    response = ctx.deps.session.get(url, params=params, timeout=10)
    
    if response.status_code != 200:
        error_msg = f"SearXNG returned status {response.status_code}: {response.text[:200]}"
        console.print(f"[bold red]{error_msg}[/bold red]")
        return error_msg
        
    data = response.json()
    results = data.get("results", [])
    
    if not results:
        return "No results found for this query."
    
    # Format the top 3 results for the agent
    formatted_results = []
    for i, res in enumerate(results[:3]):
        title = res.get("title", "No Title")
        snippet = res.get("content", res.get("snippet", "No Snippet"))
        link = res.get("url", "No Link")
        formatted_results.append(f"[{i+1}] {title}\nSnippet: {snippet}\nURL: {link}")
    
    console.print(f"[green]Successfully found {len(results)} results.[/green]")
    return "\n\n".join(formatted_results)

def main():
    console.print("[bold blue]Running Simplified SearXNG Search Agent...[/bold blue]")
    
    # 3. Create the dependency instance
    session = requests.Session()
    
    config = SearchConfig(
        base_url="http://localhost:9253",
        session=session
    )
    
    try:
        user_query = "What are the latest developments in Pydantic AI?"
        result = agent.run_sync(user_query, deps=config)
        
        console.print("\n[bold green]Agent Response:[/bold green]")
        console.print(Panel(Markdown(result.output), title="Search Results Summary", border_style="cyan"))
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
