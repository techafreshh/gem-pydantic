import os
from typing import List
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from pydantic_ai import Agent
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Load environment variables from .env
load_dotenv()

# Initialize Rich console
console = Console()

# 1. Define the custom output schema
class Ingredient(BaseModel):
    name: str
    amount: str
    unit: str

class Recipe(BaseModel):
    name: str = Field(description="The name of the recipe")
    cooking_time_minutes: int = Field(description="Total cooking time in minutes")
    ingredients: List[Ingredient] = Field(description="List of ingredients needed")
    instructions: List[str] = Field(description="Step-by-step cooking instructions")

# 2. Configure the Agent with output_type
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    output_type=Recipe,
    instructions="Extract recipe details from the user's request into a structured format.",
)

def main():
    console.print("[bold blue]Running Schema Agent with OpenRouter...[/bold blue]")
    
    user_prompt = "I want to make some delicious chocolate chip cookies. I need 2 cups of flour, 1 cup of sugar, and 200g of chocolate. It takes about 15 minutes to prep and 10 minutes to bake."
    
    try:
        # Run the agent
        result = agent.run_sync(user_prompt)
        
        # Access the validated output data
        recipe: Recipe = result.output
        
        console.print(f"\n[bold green]Extracted Recipe: {recipe.name}[/bold green]")
        console.print(f"Total Time: {recipe.cooking_time_minutes} minutes\n")
        
        # Display ingredients in a table
        table = Table(title="Ingredients")
        table.add_column("Name", style="cyan")
        table.add_column("Amount", style="magenta")
        table.add_column("Unit", style="green")
        
        for ing in recipe.ingredients:
            table.add_row(ing.name, ing.amount, ing.unit)
        
        console.print(table)
        
        # Display instructions in a panel
        instr_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(recipe.instructions)])
        console.print(Panel(instr_text, title="Instructions", border_style="yellow"))
        
    except Exception as e:
        console.print(f"\n[bold red]Error:[/bold red] {e}")

if __name__ == "__main__":
    main()
