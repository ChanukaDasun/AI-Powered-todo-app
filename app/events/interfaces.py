from abc import ABC, abstractclassmethod
from typing import Callable

class EventManagerInterface(ABC):
    @abstractclassmethod
    def notify(self, event_type: str, data):
        pass

    @abstractclassmethod
    def subscribe(self, event_type: str, listener: Callable):
        pass