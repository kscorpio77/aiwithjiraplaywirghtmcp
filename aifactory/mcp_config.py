import os
from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench


class McpConfig:
    def __init__(self):
        pass
    @staticmethod
    def get_jira_mcp_config():
        jira_mcp_server_param = StdioServerParams(

        command="/usr/local/bin/docker",
        args=[
            "run",
            "-i",
            "--rm",
            "-e", f"JIRA_URL={os.getenv('JIRA_URL')}",
            "-e", f"JIRA_USERNAME={os.getenv('JIRA_USERNAME')}",
            "-e", f"JIRA_API_TOKEN={os.getenv('JIRA_TOKEN')}",
            # "-e", f"JIRA_PROJECTS_FILTER={os.getenv('JIRA_PROJECTS_FILTER')}",
            # "ghcr.io/sooperset/mcp-atlassian:latest"
            # TEMP: comment out filter while debugging
            # "-e", f"JIRA_PROJECTS_FILTER={os.getenv('JIRA_PROJECTS_FILTER')}",

            "-e", "MCP_VERBOSE=false",
            "-e", "MCP_LOGGING_STDOUT=false",

            # Pin instead of :latest while debugging (adjust to a version you choose)
             "ghcr.io/sooperset/mcp-atlassian:latest"

        ], read_timeout_seconds=60

    )

        return jira_mcp_server_param

    # def get_play_wright_mcp_config(self):
    #     pass
    #
    #     return McpWorkbench(server_params=jira_mcp_server_param)