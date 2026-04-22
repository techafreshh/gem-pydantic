from rich.markdown import Markdown
import os
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.messages import ModelMessage
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# Define the Agent
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    instructions='You are a friendly and helpful chat assistant. Remember the users previous messages to provide context-aware responses.',
)

def main():
    console.clear()
    console.print(Panel.fit(
        "[bold blue]Pydantic AI Chat Agent[/bold blue]\n[italic]Type 'exit' or 'quit' to end the conversation.[/italic]",
        border_style="blue"
    ))
    
    # Store the conversation history
    history: list[ModelMessage] = []
    
    while True:
        try:
            # Get user input
            user_input = Prompt.ask("\n[bold green]You[/bold green]")
            
            if user_input.lower() in ["exit", "quit"]:
                console.print("[yellow]Goodbye![/yellow]")
                break
            
            # Run the agent with history
            # .all_messages() includes the system prompt and all previous turns
            with console.status("[bold blue]Thinking...[/bold blue]"):
                result = agent.run_sync(user_input, message_history=history)
            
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
    main()
