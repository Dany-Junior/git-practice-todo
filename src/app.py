from storage import list_tasks


def main():
    for task in list_tasks():
        mark = "x" if task["done"] else " "
        print(f"[{mark}] {task['title']}")


if __name__ == "__main__":
    main()