from agents import Agent, set_tracing_disabled, OpenAIChatCompletionsModel, Runner
from agents.mcp import MCPServerStreamableHttp, MCPServerStreamableHttpParams
from openai import AsyncOpenAI
import asyncio
import pprint

GEMINI_MODEL = "gemini-2.5-flash"
GEMINI_API_KEY = "AIzaSyAnlbUdQ32zg8tNt3YutZXu9_XXFvN0ljY"
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

set_tracing_disabled(disabled=True)

external_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=GEMINI_BASE_URL
)

model = OpenAIChatCompletionsModel(
    model=GEMINI_MODEL,
    openai_client=external_client
)



async def main():
    config = MCPServerStreamableHttpParams(
        host="127.0.0.1",
        port=8000,
        url="http://127.0.0.1:8000/mcp",
    )
    
    async with MCPServerStreamableHttp(params=config, name = "mcp_server") as server:
        print("MCP server started")
        tools = await server.list_tools()
        prompts = await server.list_prompts()
        math_prompts = await server.get_prompt("math_prompt")
        # pprint.pprint(tools)
        # pprint.pprint(prompts)
        # print(math_prompts.messages[0].content.text)
        
        agent = Agent(
            name="agent",
            instructions=math_prompts.messages[0].content.text,
            model=model,
            mcp_servers=[server]
        )
        
        result = await Runner.run(agent, "what is 2 + 2")
        pprint.pprint(result.final_output)         
        
asyncio.run(main())