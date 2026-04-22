import random
from dotenv import load_dotenv
from pydantic_ai import Agent
from rich.console import Console
from rich.panel import Panel

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# 1. Define the Agent
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    instructions='You are a helpful assistant that can roll dice. When asked to roll a die, use the provided tool and report the result.',
)

# 2. Register a tool using @agent.tool_plain
# Use tool_plain because we don't need access to RunContext (deps/usage)
@agent.tool_plain
def roll_die() -> str:
    """Roll a single six-sided die and return the result."""
    result = random.randint(1, 6)
    console.print(f"[italic gray](Tool called: roll_die -> {result})[/italic gray]")
    return str(result)

def main():
    console.print("[bold blue]Running Dice Agent with OpenRouter...[/bold blue]")
    
    try:
        # Run the agent
        # We ask it to roll the die
        result = agent.run_sync('Please roll a die for me and tell me what you got.')
        
        console.print("\n[bold green]Agent Response:[/bold green]")
        console.print(Panel(result.output, title="Dice Result", border_style="cyan"))
        
        # You can also inspect tool calls in the result
        # print(result.all_messages())
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
