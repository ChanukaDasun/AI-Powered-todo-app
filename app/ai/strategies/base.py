from abc import ABC, abstractmethod
from app.core.models.task import Task

class AIStrategy(ABC):
    @abstractmethod
    def analyze(self, task: Task):
        pass