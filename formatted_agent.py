import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from rich.console import Console
from rich.markdown import Markdown

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# Define a basic agent with no tools using OpenRouter
# Model: openrouter/elephant-alpha
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    instructions='You are a helpful assistant. Use markdown formatting in your responses (headers, bullet points, bold text, etc.) where appropriate.',
)

def main():
    # Run the agent synchronously
    # Note: This will only work if OPENROUTER_API_KEY is set in .env
    console.print("[bold blue]Running formatted agent with OpenRouter...[/bold blue]")
    
    try:
        # Prompting for something that benefits from markdown
        result = agent.run_sync('Explain the core components of an AI agent using bullet points and headers.')
        
        console.print("\n[bold green]Agent Response:[/bold green]")
        # Render the output as Markdown
        md = Markdown(result.output)
        console.print(md)
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")
        console.print("\n[bold yellow][!] IMPORTANT:[/bold yellow] Make sure you have added your OpenRouter API key to the .env file.")
        console.print("The .env file should contain: [cyan]OPENROUTER_API_KEY=sk-or-v1-...[/cyan]")

if __name__ == "__main__":
    main()
