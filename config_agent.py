import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from rich.console import Console

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

def main():
    console.print("[bold blue]Initializing agent from YAML file...[/bold blue]")
    
    try:
        # Load the agent from the YAML spec
        # This automatically handles the model, instructions, and capabilities defined in the file
        agent = Agent.from_file('agent.yaml')
        
        console.print("[green]Agent successfully loaded![/green]")
        
        # Run the agent
        result = agent.run_sync('What is the benefit of using a YAML file for agent configuration?')
        
        console.print("\n[bold green]Agent Response:[/bold green]")
        console.print(result.output)
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
