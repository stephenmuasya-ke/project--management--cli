import uuid

class Task:
    def __init__(self, title: str, description: str = "", completed: bool = False, id: str = None):
        self.id = id if id else str(uuid.uuid4())[:8]
        self.title = title
        self.description = description
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

class Project:
    def __init__(self, title: str, description: str = "", id: str = None, tasks: list = None):
        self.id = id if id else str(uuid.uuid4())[:8]
        self.title = title
        self.description = description
        self.tasks = [Task(**t) if isinstance(t, dict) else t for t in (tasks or [])]

    def add_task(self, task: Task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "tasks": [task.to_dict() for task in self.tasks]
        }

class User:
    def __init__(self, username: str, role: str, id: str = None, projects: list = None):
        self.id = id if id else str(uuid.uuid4())[:8]
        self.username = username
        self.role = role
        self.projects = [Project(**p) if isinstance(p, dict) else p for p in (projects or [])]

    def add_project(self, project: Project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "role": self.role,
            "projects": [project.to_dict() for project in self.projects]
        }