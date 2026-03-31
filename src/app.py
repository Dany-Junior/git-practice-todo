from storage import list_tasks
from utils import format_tasks_report


def main():
    print(format_tasks_report(list_tasks()))


if __name__ == "__main__":
    main()