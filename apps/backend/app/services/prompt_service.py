from pathlib import Path
from jinja2 import Template


class PromptService:
    def __init__(self):
        # Find the prompts directory by going up from the current file location
        current_path = Path(__file__).resolve()
        # Go up to the project root (should be 2 levels up from app/services/)
        project_root = current_path.parents[2]  # app/services -> app -> root
        self.base_path = project_root / "prompts"

    def load(self, filename: str) -> str:
        path = self.base_path / filename
        return path.read_text(encoding="utf-8")

    def render(self, filename: str, context: dict[str, object]) -> str:
        content = self.load(filename)
        template = Template(content)
        return template.render(**context)
