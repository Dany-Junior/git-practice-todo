from storage import list_tasks
from utils import render_tasks


def main():
    print(render_tasks(list_tasks()))


if __name__ == "__main__":
    main()