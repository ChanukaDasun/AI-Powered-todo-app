from app.infrastructure.container import Container

container = Container.get_instance()

def ai_analyze_task(task):
    container.ai_service.analyze_task(task)

def log_task_created(task):
    print(f"[LOG] Task created: {task.title}")