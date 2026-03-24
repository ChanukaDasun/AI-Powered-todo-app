from app.ai.strategies.base import AIStrategy

class PriorityStrategy(AIStrategy):
    def analyze(self, task):
        print("[AI] Assigning default priority score")