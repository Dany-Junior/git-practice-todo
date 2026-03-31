from src.storage import list_tasks
from src.utils import format_tasks_report


def test_list_tasks_returns_two_items():
    tasks = list_tasks()
    assert len(tasks) == 2


def test_one_task_is_done():
    tasks = list_tasks()
    assert any(task["done"] for task in tasks)


def test_report_contains_task_title():
    report = format_tasks_report(list_tasks())
    assert "buy milk" in report