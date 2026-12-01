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


async def pull_jira_board(board_name: str):
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. Отримуємо список усіх доступних дощок без фільтра за назвою
            boards_res = await session.call_tool(
                "jira_get_agile_boards",
                arguments={"limit": 2}
            )
            boards_raw = boards_res.content[0].text
            boards_data = json.loads(boards_raw)
            boards_list = boards_data if isinstance(boards_data, list) else boards_data.get("values", [])


            matched = [b for b in boards_list if board_name.lower() in b.get("name", "").lower()]
            if not matched:
                return
            board_id = matched[0]["id"]

            sprints_res = await session.call_tool(
                "jira_get_sprints_from_board",
                arguments={
                    "board_id": board_id,
                    "state": "active"
                }
            )
            sprints_data = json.loads(sprints_res.content[0].text)
            sprints_list = sprints_data if isinstance(sprints_data, list) else sprints_data.get("values", [])

            active_sprint = sprints_list[0]
            sprint_id = active_sprint["id"]

            issues_res = await session.call_tool(
                "jira_get_sprint_issues",
                arguments={
                    "sprint_id": sprint_id,
                    "fields": "summary,status,assignee,priority,issuetype,customfield_10045,customfield_10016",
                    "limit": 50
                }
            )
            return issues_res.content[0].text


