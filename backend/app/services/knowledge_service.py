from pathlib import Path


class KnowledgeService:

    def __init__(self):
        project_root = Path(__file__).resolve().parents[3]
        faq_file = project_root / "knowledge_base" / "company_faq.txt"

        with open(faq_file, "r", encoding="utf-8") as file:
            self.data = file.read()

    def get_context(self):
        return self.data