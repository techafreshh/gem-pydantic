from fastmcp import FastMCP
from datetime import datetime

# Create an MCP server
mcp = FastMCP("LocalService")

@mcp.tool()
def get_time() -> str:
    """Get the current time."""
    return f"The current time is {datetime.now().strftime('%H:%M:%S')}."

@mcp.tool()
def echo(message: str) -> str:
    """Repeat the message back."""
    return f"Echo: {message}"

if __name__ == "__main__":
    mcp.run()
