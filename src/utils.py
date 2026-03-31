def render_tasks(tasks):
    lines = []
    for task in tasks:
        mark = "x" if task["done"] else " "
        lines.append(f"[{mark}] {task['title']}")
    return "\n".join(lines)