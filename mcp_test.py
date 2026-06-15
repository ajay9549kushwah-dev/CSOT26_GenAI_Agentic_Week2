import asyncio
from mcp import ClientSession
from mcp.client.sse import sse_client

SERVER_URL = "https://api.alphaxiv.org/mcp/v1"

async def run_mcp_client():

    async with sse_client(url=SERVER_URL) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("\nConnected to AlphaXiv MCP\n")

            for tool in tools.tools:
                print(tool.name)

asyncio.run(run_mcp_client())