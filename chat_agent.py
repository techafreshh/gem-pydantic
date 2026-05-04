import logfire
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

# 1. Configure Logfire - must be called before any other instrumentation
logfire.configure()
# 2. Instrument Pydantic AI - captures all agent runs and LLM interactions
logfire.instrument_pydantic_ai()

# Initialize Rich console
console = Console()

# Define the Agent
agent = Agent(
    'openrouter:mistralai/mistral-nemo',
    instructions='You are a friendly and helpful chat assistant. Remember the users previous messages to provide context-aware responses.',
)

def main():
    console.clear()
    console.print(Panel.fit(
        "[bold blue]Pydantic AI Chat Agent (Instrumented with Logfire)[/bold blue]\n[italic]Type 'exit' or 'quit' to end the conversation.[/italic]",
        border_style="blue"
    ))
    
    # Store the conversation history
    history: list[ModelMessage] = []
    
    while True:
        try:
            # Get user input
            user_input = Prompt.ask("\n[bold green]You[/bold green]")
            
            if user_input.lower() in ["exit", "quit"]:
                logfire.info("User ended the conversation.")
                console.print("[yellow]Goodbye![/yellow]")
                break
            
            # Log the user query for observability
            logfire.info("User query: {user_input}", user_input=user_input)
            
            # Run the agent with history
            with console.status("[bold blue]Thinking...[/bold blue]"):
                result = agent.run_sync(user_input, message_history=history)
            
            # Update history with the full dialogue so far
            history = result.all_messages()
            
            # Display agent response
            console.print(f"\n[bold cyan]Assistant[/bold cyan]")
            console.print(Markdown(result.output))
            
            # Log the assistant response
            logfire.info("Assistant response generated.")
            
        except KeyboardInterrupt:
            logfire.notice("Conversation ended by keyboard interrupt.")
            console.print("\n[yellow]Conversation ended.[/yellow]")
            break
        except Exception as e:
            logfire.exception("An error occurred during the conversation: {error}", error=str(e))
            console.print(f"\n[bold red]Error:[/bold red] {e}")
            break

if __name__ == "__main__":
    main()
