# Save this as rich_demo.py
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.syntax import Syntax
from rich.rule import Rule

console = Console()

# 1. Styles
console.print("\n", Rule("Styles & Colors"))
console.print("This is [bold red]Bold Red[/bold red] and this is [italic cyan]Italic Cyan[/italic cyan].")
console.print(":snake: Emojis are supported too! :rocket:")

# 2. Panels
console.print("\n", Rule("Panels"))
console.print(Panel("This text is inside a [green]Panel[/green] with a border.", title="My Panel"))

# 3. Tables
console.print("\n", Rule("Tables"))
table = Table(title="AI Models Comparison")
table.add_column("Model Name", style="cyan")
table.add_column("Company", style="magenta")
table.add_column("Performance", justify="right", style="green")

table.add_row("Elephant-Alpha", "OpenRouter", "98/100")
table.add_row("Gemini Pro", "Google", "95/100")
table.add_row("GPT-4o", "OpenAI", "99/100")
console.print(table)

# 4. Syntax Highlighting
console.print("\n", Rule("Syntax Highlighting"))
code = """
# Save this as rich_demo.py
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.syntax import Syntax
from rich.rule import Rule

console = Console()

# 1. Styles
console.print("\n", Rule("Styles & Colors"))
console.print("This is [bold red]Bold Red[/bold red] and this is [italic cyan]Italic Cyan[/italic cyan].")
console.print(":snake: Emojis are supported too! :rocket:")

# 2. Panels
console.print("\n", Rule("Panels"))
console.print(Panel("This text is inside a [green]Panel[/green] with a border.", title="My Panel"))

# 3. Tables
console.print("\n", Rule("Tables"))
table = Table(title="AI Models Comparison")
table.add_column("Model Name", style="cyan")
table.add_column("Company", style="magenta")
table.add_column("Performance", justify="right", style="green")

table.add_row("Elephant-Alpha", "OpenRouter", "98/100")
table.add_row("Gemini Pro", "Google", "95/100")
table.add_row("GPT-4o", "OpenAI", "99/100")
console.print(table)

# 4. Syntax Highlighting
console.print("\n", Rule("Syntax Highlighting"))
code = """
def hello_rich():
    print("Rich is awesome!")
"""
syntax = Syntax(code, "python", theme="monokai", line_numbers=True)
console.print(syntax)

"""
syntax = Syntax(code, "python", theme="monokai", line_numbers=True)
console.print(syntax)
