from storage import count_done_tasks, list_tasks
from utils import format_tasks_report


def main():
    tasks = list_tasks()
    print(format_tasks_report(tasks))
    print(f"done: {count_done_tasks(tasks)}/{len(tasks)}")


if __name__ == "__main__":
    main()