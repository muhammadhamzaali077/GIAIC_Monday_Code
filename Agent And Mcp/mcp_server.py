from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    name = "mcp_server",
    stateless_http=True
)

@mcp.tool()
def add(x: int, y: int) -> int:
    return x + y

@mcp.tool()
def subtract(x: int, y: int) -> int:
    return x - y

@mcp.tool()
def multiply(x: int, y: int) -> int:
    return x * y

@mcp.tool()
def divide(x: int, y: int) -> int:
    return x / y

@mcp.prompt()
def math_prompt():
    return "you are a math expert must use tools to solve the math problem if tools is not available respond None do not answer from your own knowledge"



mcp_app = mcp.streamable_http_app()
