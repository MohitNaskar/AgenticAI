"""
Basic MCP server for learning — run standalone with: python mcp_server.py
"""
# mcp 2.x: FastMCP was renamed to MCPServer
from mcp.server.mcpserver import MCPServer
import datetime

# Create the server — the name shows up in MCP clients
mcp = MCPServer("Learning Server")


# ─────────────────────────────────────────────────────────────
#  TOOLS — functions the LLM can call
#  Rule: return a plain Python value; MCPServer serializes it
# ─────────────────────────────────────────────────────────────

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def get_current_time() -> str:
    """Get the current date and time."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@mcp.tool()
def calculate(expression: str) -> str:
    """Safely evaluate a basic math expression, e.g. '2 + 3 * 4'."""
    allowed = set("0123456789+-*/()., ")
    if not all(c in allowed for c in expression):
        return "Error: only basic math operators are allowed"
    try:
        return str(eval(expression))
    except Exception as e:
        return f"Error: {e}"


@mcp.tool()
def reverse_text(text: str) -> str:
    """Reverse a string."""
    return text[::-1]


# ─────────────────────────────────────────────────────────────
#  RESOURCES — data the LLM can read (read-only, no arguments)
#  Rule: URI scheme is free-form; return a string
# ─────────────────────────────────────────────────────────────

@mcp.resource("notes://all")
def get_notes() -> str:
    """Return saved learning notes."""
    return (
        "Note 1: MCP = Model Context Protocol, open standard by Anthropic\n"
        "Note 2: Three primitives — Tools, Resources, Prompts\n"
        "Note 3: MCP servers run as subprocesses communicating over stdio"
    )


@mcp.resource("info://server")
def server_info() -> str:
    """Return metadata about this server."""
    return f"Learning MCP Server | Started at {datetime.datetime.now()}"


# ─────────────────────────────────────────────────────────────
#  PROMPTS — reusable prompt templates with arguments
#  Rule: return the prompt text; MCPServer wraps it in a message
# ─────────────────────────────────────────────────────────────

@mcp.prompt()
def summarize(topic: str) -> str:
    """Generate a prompt that asks for a 3-point summary."""
    return f"Please give a concise 3-point summary of: {topic}"


@mcp.prompt()
def explain_to_beginner(concept: str) -> str:
    """Generate a prompt that explains a concept in simple terms."""
    return f"Explain '{concept}' in simple terms a 10-year-old would understand."


if __name__ == "__main__":
    mcp.run()   # stdio transport by default
