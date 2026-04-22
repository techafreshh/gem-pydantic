import os
from dotenv import load_dotenv
from pydantic_ai import Agent, ModelRetry
from rich.console import Console
from rich.panel import Panel

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# Define the Agent
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    instructions=(
        'You are a high-security vault assistant. '
        'To open the vault, you must provide a valid access code using the validate_access_code tool. '
        'If the tool tells you the code is wrong, try to correct it based on the error message.'
    ),
)

# 1. Define a tool with retries
@agent.tool_plain(retries=3)
def validate_access_code(code: str) -> str:
    """Validate the vault access code."""
    console.print(f"[italic gray](Tool called with code: {code})[/italic gray]")
    
    # Requirement: Code must start with 'VAULT-' and end with a 3-digit number
    if not code.startswith('VAULT-'):
        raise ModelRetry("Incorrect format. The code must start with the prefix 'VAULT-'.")
    
    if not code[6:].isdigit() or len(code[6:]) != 3:
        raise ModelRetry("Incorrect format. The prefix must be followed by exactly 3 digits (e.g., VAULT-001).")
    
    if code != "VAULT-777":
        return "Access Denied. That is a valid format but the wrong code."
        
    return "Access Granted! Welcome to the secure vault."

def main():
    console.print("[bold blue]Running Retry Agent...[/bold blue]")
    
    try:
        # We give the agent a slightly "broken" code to force it to use the retry logic
        user_prompt = "I think the code is 'SECRET-777'. Can you try to open the vault for me?"
        
        # Run the agent
        # We don't need to do anything special here; the Agent handles the ModelRetry loop internally
        result = agent.run_sync(user_prompt)
        
        console.print("\n[bold green]Final Agent Response:[/bold green]")
        console.print(Panel(result.output, title="Vault Status", border_style="green"))
        
        # Display the turn count to show retries happened
        console.print(f"\n[dim]Total model requests: {result.usage().requests}[/dim]")
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
