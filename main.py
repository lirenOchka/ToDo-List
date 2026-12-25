import datetime

tasks = []


def add_task(title: str, priority: str = "обычный") -> dict:
    """Добавляет новую задачу в список."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название задачи не может быть пустым.")

    allowed = {"низкий", "обычный", "высокий"}
    priority = priority.strip().lower()
    if priority not in allowed:
        raise ValueError(f"Приоритет должен быть одним из: {', '.join(allowed)}")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "priority": priority,
        "done": False,
        "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    print(f"✅ Задача #{task['id']} добавлена: «{task['title']}» (приоритет: {task['priority']})")
    return task


# ------------------- НОВАЯ ФУНКЦИЯ -------------------
def delete_task(task_id: int) -> dict:
    """
    Удаляет задачу по её id.

    :param task_id: идентификатор задачи
    :return: удалённая задача (dict)
    :raises ValueError: если задачи с таким id нет
    """
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            print(f"🗑️  Задача #{removed['id']} удалена: «{removed['title']}»")
            return removed

    raise ValueError(f"Задача с id={task_id} не найдена.")
# ---------------------------------------------------


def cli_add_task():
    title = input("Введите название задачи: ").strip()
    if not title:
        print("❌ Название не может быть пустым.")
        return
    priority = input("Приоритет (низкий/обычный/высокий) [обычный]: ").strip() or "обычный"
    try:
        add_task(title, priority)
    except ValueError as e:
        print(f"❌ Ошибка: {e}")


def cli_delete_task():
    raw = input("Введите id задачи для удаления: ").strip()
    if not raw.isdigit():
        print("❌ id должен быть числом.")
        return
    try:
        delete_task(int(raw))
    except ValueError as e:
        print(f"❌ Ошибка: {e}")


def list_tasks():
    if not tasks:
        print("📭 Список задач пуст.")
        return
    print("\nТекущий список задач:")
    for t in tasks:
        status = "✔ выполнено" if t["done"] else "• в работе"
        print(f"  #{t['id']} [{t['priority']}] {t['title']} — {status}")


if __name__ == "__main__":
    cli_add_task()
    cli_add_task()
    list_tasks()

    cli_delete_task()
    list_tasks()