import json
import os
import sys
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()

server_params = StdioServerParameters(
    command=sys.executable,
    args=["-c", "from mcp_atlassian import main; main()"],
    env={
        **os.environ,
        "JIRA_URL": os.getenv("JIRA_URL"),
        "JIRA_USERNAME": os.getenv("JIRA_EMAIL"),
        "JIRA_API_TOKEN": os.getenv("JIRA_API_TOKEN"),
    },
)


async def pull_jira_board(board_id: str):
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            sprints_res = await session.call_tool(
                "jira_get_sprints_from_board",
                arguments={
                    "board_id": board_id,
                    "state": "active"
                }
            )
            if sprints_res.isError:
                raise RuntimeError(f"jira_get_sprints_from_board failed: {sprints_res.content[0].text}")
            sprints_data = json.loads(sprints_res.content[0].text)
            sprints_list = sprints_data if isinstance(sprints_data, list) else sprints_data.get("values", [])

            active_sprint = sprints_list[0]
            sprint_id = active_sprint["id"]

            issues_res = await session.call_tool(
                "jira_get_sprint_issues",
                arguments={
                    "sprint_id": str(sprint_id),
                    "fields": "summary,status,assignee,priority,issuetype,customfield_10045,customfield_10016",
                    "limit": 50
                }
            )
            if issues_res.isError:
                raise RuntimeError(f"jira_get_sprint_issues failed: {issues_res.content[0].text}")
            return issues_res.content[0].text


