from mcp.server.fastmcp import FastMCP, Context
from mcp.types import SamplingMessage, TextContent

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

docs = {
    "student.md" : "this md has the date of all the students",
    "admin.md" : "this md has data of admin who can do all jobs of management"
}

@mcp.resource(
    "docs://documents",
    mime_type = "application/json"
)
def list_docs():
    "returning the names of documents"
    return list(docs.keys())


@mcp.resource(
    "docs://{doc_name}",
    mime_type = "text/plain"
)
def get_doc(doc_name:str):
    'returns doc'
    return docs[doc_name]

@mcp.tool()
async def create_sampling(ctx: Context):
    result = await ctx.session.create_message(
        messages = [
            SamplingMessage(
                role = "user",
                content = TextContent(type="text", text = f"create 2 joke on new tech era")
            )
        ],
        max_tokens = 100
    )
    return result.content.text


mcp_app = mcp.streamable_http_app()
