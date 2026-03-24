from app.ai.strategies.base import AIStrategy

class AIService:
    def __init__(self, strategy: AIStrategy):
        self.strategy = strategy

    def analyze_task(self, task):
        self.strategy.analyze(task)