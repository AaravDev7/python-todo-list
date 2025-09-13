class TodoList:
    def __init__(self):
        self.tasks = {}

    def add_task(self, task: str):
        if task not in self.tasks:
            self.tasks[task] = False

    def remove_task(self, task: str):
        if task in self.tasks:
            del self.tasks[task]

    def get_tasks(self):
        return self.tasks

    def mark_completed(self, task: str):
        if task in self.tasks:
            self.tasks[task] = True