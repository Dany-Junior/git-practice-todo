from src.storage import list_tasks


def test_list_tasks_returns_two_items():
    tasks = list_tasks()
    assert len(tasks) == 2


def test_one_task_is_done():
    tasks = list_tasks()
    assert any(task["done"] for task in tasks)