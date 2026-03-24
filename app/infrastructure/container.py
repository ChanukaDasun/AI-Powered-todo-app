from app.events.event_manager import EventManager
from app.ai.factory.ai_factory import AIStrategyFactory
from app.ai.ai_service import AIService
from app.events.listeners import log_task_created

class Container:
    _instance = None

    def __init__(self):
        # Core shared services
        self.event_manager = EventManager() # container is low level cause it can be directly inject concrete class

        # AI setup
        strategy = AIStrategyFactory.create("rule_based")
        self.ai_service = AIService(strategy)

        # Register listeners
        self._register_events()

    def _register_events(self):

        self.event_manager.subscribe("task_created", log_task_created)
        self.event_manager.subscribe("task_created", self.ai_service.analyze_task)

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = Container()
        return cls._instance