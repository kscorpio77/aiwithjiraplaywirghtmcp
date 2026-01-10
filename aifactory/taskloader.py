from pathlib import Path

class TaskLoader:
    BASE = Path(__file__).parent / "tasks"

    @staticmethod
    def load(agent: str, task_name: str) -> str:
        task_path = TaskLoader.BASE / agent / f"{task_name}.txt"

        if not task_path.exists():
            raise FileNotFoundError(f"Task file not found: {task_path}")

        return task_path.read_text().strip()
