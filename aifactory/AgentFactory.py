from autogen_agentchat.agents import AssistantAgent

from aifactory.promptloader import PromptLoader


class AgentFactory:
    def __init__(self, model_client_info, work_bench_info):
        self.model_client_info = model_client_info
        self.work_bench_info=work_bench_info


    def create_jira_agent(self):
        system_msg = PromptLoader.load("jira")
        bugAnalyst = AssistantAgent(name="bugAnalyst", model_client=self.model_client_info,
                                    workbench=self.work_bench_info, system_message=system_msg,
                                    max_tool_iterations=3,reflect_on_tool_use=True )
        return bugAnalyst

    def create_play_wright_agent(self):
        pass

    def create_db_agent(self):
        pass