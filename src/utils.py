def load_tasks(filename: str):
    try:
        with open(filename, 'r') as file:
            tasks = file.read().splitlines()
        return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks: list, filename: str):
    with open(filename, 'w') as file:
        for task in tasks:
            file.write(f"{task}\n")