from pathlib import Path


class PromptLoader:

    @staticmethod
    def load(filename: str) -> str:

        path = Path("prompts") / filename

        print("Reading from:", path.resolve())

        text = path.read_text(encoding="utf-8")

        print("File size:", len(text))

        return text