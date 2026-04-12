import json
import os
from datetime import datetime

class TaskManager:
    def __init__(self, storage_path="tasks.json"):
        self.storage_path = storage_path
        self.tasks = self._load_tasks()

    def _load_tasks(self):
        if os.path.exists(self.storage_path):
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

    def _save_tasks(self):
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)

    def add_task(self, title, description, category, due_date):
        if not title:
            raise ValueError("O título da tarefa não pode estar vazio.")
        
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "category": category,
            "due_date": due_date,
            "status": "pendente",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tasks.append(task)
        self._save_tasks()
        return task

    def list_tasks(self, status=None):
        if status:
            return [t for t in self.tasks if t['status'] == status]
        return self.tasks

    def complete_task(self, task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                task['status'] = 'concluída'
                self._save_tasks()
                return True
        return False

    def remove_task(self, task_id):
        initial_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if t['id'] != task_id]
        if len(self.tasks) < initial_count:
            self._save_tasks()
            return True
        return False
