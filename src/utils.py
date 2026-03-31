def format_tasks_report(tasks):
    lines = []
    for task in tasks:
        mark = "x" if task["done"] else " "
        lines.append(f"[{mark}] {task['title']}")
    return "\n".join(lines)