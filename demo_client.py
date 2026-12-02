"""Preview the server's tools without an AI assistant.

Spins up the MCP server in-process and calls a few tools, printing results.
Handy for a quick check that everything works.

    python demo_client.py
"""

import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    params = StdioServerParameters(command="python", args=["server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Available tools:")
            for t in tools.tools:
                print(f"  - {t.name}: {t.description.splitlines()[0]}")

            print("\nCalling followup_summary() ...")
            result = await session.call_tool("followup_summary", {})
            print(result.content[0].text)

            print("\nCalling get_lead('L-1003') ...")
            result = await session.call_tool("get_lead", {"lead_id": "L-1003"})
            print(result.content[0].text)


if __name__ == "__main__":
    asyncio.run(main())
