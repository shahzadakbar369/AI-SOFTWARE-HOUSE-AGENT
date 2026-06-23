from app.services.llm_service import LLMService

class BaseAgent:

    def __init__(self):
        self.llm = LLMService()