from typing import List
from app.core.models import Task
from app.events.interfaces import EventManagerInterface

class TaskService:
    def __init__(self, event_manager: EventManagerInterface):
        self.tasks: List[Task] = []
        self.event_manager = event_manager

    def create_task(self, task: Task):
        self.tasks.append(task)
        self.event_manager.notify("task_created", task)
        return task

    def list_tasks(self):
        return self.tasks