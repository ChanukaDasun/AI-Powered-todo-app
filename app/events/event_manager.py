from typing import Callable, Dict, List
from app.events.interfaces import EventManagerInterface 

class EventManager(EventManagerInterface):
    def __init__(self):
        self.listeners: Dict[str, List[Callable]] = {}

    # register events 
    def subscribe(self, event_type: str, listener: Callable):
        if event_type not in self.listeners:
            self.listeners[event_type] = []
        self.listeners[event_type].append(listener)

    # invoke them
    def notify(self, event_type: str, data):
        if event_type in self.listeners:
            for listener in self.listeners[event_type]:
                listener(data)