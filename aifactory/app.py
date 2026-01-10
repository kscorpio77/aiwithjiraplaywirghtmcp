import asyncio

from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_ext.tools.mcp import McpWorkbench

from aifactory.AgentFactory import AgentFactory
from aifactory.config import ModelConfig
from aifactory.mcp_config import McpConfig
from dotenv import load_dotenv

from aifactory.modelfactory import ModelFactory
from aifactory.taskloader import TaskLoader

load_dotenv()
async def main():
    model_info= ModelFactory.create_client(ModelConfig("gpt-4o",120, 1))
    wb_info = McpWorkbench(McpConfig.get_jira_mcp_config())
    factory = AgentFactory(model_info, wb_info)
    jiraAgent = factory.create_jira_agent()
    team = RoundRobinGroupChat(participants=[jiraAgent], termination_condition=TextMentionTermination("**Task Completed**"))
    await Console(team.run_stream(task = TaskLoader.load("jira","get_latest_defects")))

asyncio.run(main())