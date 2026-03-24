from fastapi import FastAPI
from app.api.router import api_router
from app.infrastructure.container import Container

app = FastAPI(title="AI Task Assistant (Learning Project)")

Container.get_instance()

app.include_router(api_router)

def main() -> None:
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

if __name__ == "__main__":
    main()