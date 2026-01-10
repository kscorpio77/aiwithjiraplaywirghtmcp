from pathlib import Path

class PromptLoader:
    BASE = Path(__file__).parent / "prompts"

    @staticmethod
    def load(agent: str) -> str:
        agent_dir = PromptLoader.BASE / agent
        pointer = agent_dir / "current.txt"
        version_file = pointer.read_text().strip()
        prompt_path = agent_dir / version_file
        return prompt_path.read_text()



def main():
    result = PromptLoader.load("jira")
    print(result)

if __name__ == '__main__':
    main()