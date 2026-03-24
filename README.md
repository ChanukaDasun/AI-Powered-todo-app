# 🤖 AI Task Assistant (Learning Project)

This project is built to **learn and apply core software engineering concepts** including:

* SOLID Principles
* Clean Architecture
* Design Patterns (Strategy, Factory, Observer, Singleton)
* Separation of Concerns

The goal is not just to build features, but to **write maintainable, scalable, and extensible code**.

---

# 🏗️ Project Architecture

The backend follows a **layered architecture**:

```
Client (React UI)
        ↓
API Layer (FastAPI)
        ↓
Application / Service Layer
        ↓
Domain Layer (Core Logic)
        ↓
AI Layer (Strategies)
        ↓
Infrastructure Layer (DB, Logger, Config)
```

---

# 📁 Folder Structure

```
backend/
├── app/
│   ├── api/                   # FastAPI routes (controllers)
│   │   └── task_routes.py
│   │
│   ├── core/                  # Domain logic (pure business rules)
│   │   ├── models/            # Domain models (e.g., Task)
│   │   │   └── task.py
│   │   │
│   │   ├── services/          # Business logic / use cases
│   │   │   └── task_service.py
│   │
│   ├── ai/                    # AI-related logic
│   │   ├── strategies/        # Strategy Pattern implementations
│   │   │   ├── base.py
│   │   │   ├── rule_based.py
│   │   │   └── priority_strategy.py
│   │   │
│   │   └── factory/           # Factory Pattern
│   │       └── ai_factory.py
│   │
│   ├── events/                # Observer Pattern implementation
│   │   ├── event_manager.py
│   │   └── listeners.py
│   │
│   ├── infrastructure/        # External systems & utilities
│   │   ├── database.py
│   │   ├── logger.py
│   │   └── config.py
│   │
│   └── main.py                # Application entry point
│
├── pyproject.toml             # Dependency management (uv)
└── README.md
```

---

# 🧠 Design Principles Applied

## SOLID Principles

* **Single Responsibility Principle (SRP)**
  Each module has a single responsibility (API, services, AI, etc.)

* **Open/Closed Principle (OCP)**
  New AI strategies can be added without modifying existing code

* **Liskov Substitution Principle (LSP)**
  AI strategies can be swapped without breaking functionality

* **Interface Segregation Principle (ISP)**
  Small, focused interfaces (e.g., AI strategy interface)

* **Dependency Inversion Principle (DIP)**
  High-level modules depend on abstractions, not concrete implementations

---

# 🧩 Design Patterns Used

* **Strategy Pattern**
  Used in `ai/strategies/` to support multiple AI behaviors

* **Factory Pattern**
  Used in `ai/factory/` to dynamically create AI strategies

* **Observer Pattern**
  Used in `events/` to trigger actions when events occur

* **Singleton Pattern**
  Used for shared resources like logger/config

---

# 🔄 Request Flow Example

```
Client → API → TaskService → EventManager
                               ↓
                        AI Analysis
                        Notifications
                        Logging
```

---

# ⚙️ Tech Stack

* Backend: FastAPI (Python)
* Frontend: React (TypeScript)
* Dependency Management: uv
* Storage: In-memory / SQLite (optional)

---

# 🚀 Running the Project

```bash
uv add fastapi uvicorn
uv run uvicorn app.main:app --reload
```

Visit:

* API: http://127.0.0.1:8000
* Docs: http://127.0.0.1:8000/docs

---

# 🎯 Learning Goal

This project is intentionally structured to:

* Practice real-world architecture
* Understand why design patterns exist
* Improve code readability and maintainability
* Learn how to refactor messy code into clean systems

---

# ⚠️ Notes

* Start simple → then refactor
* Avoid over-engineering early
* Focus on clean structure over features

---

# 📌 Future Improvements

* Add database integration (PostgreSQL / SQLite)
* Integrate real AI APIs
* Add authentication
* Improve UI

---

# 👨‍💻 Author

Learning-focused implementation to master software engineering principles.
