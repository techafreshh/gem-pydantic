from rich.markdown import Markdown
import os
import httpx
import psycopg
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
class CustomerSupportDb:
    customer_name: str
    account_id: str
    balance: float
    http_client: httpx.Client
    db_conn_str: str

# 2. Configure the Agent with deps_type
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    deps_type=CustomerSupportDb,
    instructions='You are a customer support agent. Use the provided tools to help the customer with their account.',
)

# 3. Define tools using @agent.tool (requires RunContext)
@agent.tool
def get_customer_details(ctx: RunContext[CustomerSupportDb]) -> str:
    """Retrieve the current customer's name and account ID."""
    console.print(f"[italic gray](Tool called: get_customer_details)[/italic gray]")
    # Access dependencies through ctx.deps
    return f"Customer: {ctx.deps.customer_name}, Account ID: {ctx.deps.account_id}"

@agent.tool
def get_balance(ctx: RunContext[CustomerSupportDb]) -> str:
    """Check the current account balance."""
    console.print(f"[italic gray](Tool called: get_balance)[/italic gray]")
    return f"Current balance: ${ctx.deps.balance:,.2f}"

@agent.tool
def log_support_ticket(ctx: RunContext[CustomerSupportDb], reason: str) -> str:
    """Log a support ticket for a specific reason."""
    console.print(f"[italic gray](Tool called: log_support_ticket with reason: {reason})[/italic gray]")
    # In a real app, you might save this to a database
    return f"Ticket logged for {ctx.deps.customer_name} regarding '{reason}'."

@agent.tool
def get_external_status(ctx: RunContext[CustomerSupportDb]) -> str:
    """Fetch the status of the external service via HTTP."""
    console.print(f"[italic gray](Tool called: get_external_status)[/italic gray]")
    try:
        # Use the client from dependencies
        response = ctx.deps.http_client.get("https://httpbin.org/get")
        if response.status_code == 200:
            return "External service is healthy and reachable."
        return f"External service returned status {response.status_code}."
    except Exception as e:
        return f"Failed to reach external service: {e}"

@agent.tool
def get_db_info(ctx: RunContext[CustomerSupportDb]) -> str:
    """Check the connection to the internal database and get version info."""
    console.print(f"[italic gray](Tool called: get_db_info)[/italic gray]")
    try:
        # Connect to the DB using settings in deps
        with psycopg.connect(ctx.deps.db_conn_str) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()[0]
                return f"Successfully connected to Database. Version: {version}"
    except Exception as e:
        return f"Database connection failed: {e}. (Ensure a PostgreSQL server is running on localhost:5432)"

def main():
    console.print("[bold blue]Running Context Agent with Dependencies...[/bold blue]")
    
    try:
        # 4. Create the dependency instance (with an HTTP client)
        with httpx.Client() as client:
            mock_db = CustomerSupportDb(
                customer_name="Alice Smith",
                account_id="ACC-12345",
                balance=1540.50,
                http_client=client,
                db_conn_str="postgresql://postgres:postgres@localhost:5432/postgres"
            )
            
            # 5. Run the agent, passing the deps
            user_query = "Can you check if the system is up and also tell me what database version we are using?"
            
            result = agent.run_sync(user_query, deps=mock_db)
            
            console.print("\n[bold green]Agent Response:[/bold green]")
            console.print(Panel(Markdown(result.output), title="Customer Support", border_style="cyan"))
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
