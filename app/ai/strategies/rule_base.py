from app.ai.strategies.base import AIStrategy

class RuleBasedStrategy(AIStrategy):
    def analyze(self, task):
        if "urgent" in task.title.lower():
            print("[AI] Marking task as HIGH priority")
        else:
            print("[AI] Normal priority")