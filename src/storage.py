TASKS = [
    {"title": "buy milk", "done": False},
    {"title": "write tests", "done": True},
]


def list_tasks():
    return TASKS.copy()


def count_done_tasks(tasks):
    return sum(1 for task in tasks if task["done"])