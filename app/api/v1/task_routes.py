from fastapi import APIRouter
from app.core.models import Task
from app.core.services import TaskService
from app.events.event_instance import event_manager
from app.infrastructure.container import Container

router = APIRouter()

container = Container.get_instance()
task_service = TaskService(container.event_manager)

@router.get("/")
def get_tasks():
    return task_service.list_tasks()

@router.post("/")
def create_task(task: Task):
    return task_service.create_task(task)