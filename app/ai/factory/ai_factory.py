from app.ai.strategies.rule_based import RuleBasedStrategy
from app.ai.strategies.priority_strategy import PriorityStrategy

class AIStrategyFactory:
    @staticmethod
    def create(strategy_type: str):
        if strategy_type == "rule_based":
            return RuleBasedStrategy()
        elif strategy_type == "priority":
            return PriorityStrategy()
        else:
            raise ValueError(f"Unknown strategy: {strategy_type}")