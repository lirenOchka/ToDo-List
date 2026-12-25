import datetime

# Глобальное хранилище задач (пока в памяти)
tasks = []


def add_task(title: str, priority: str = "обычный") -> dict:
    """
    Добавляет новую задачу в список.

    :param title: текст задачи (обязательно, не пустой)
    :param priority: приоритет — "низкий" | "обычный" | "высокий"
    :return: словарь с данными созданной задачи
    """
    # --- Валидация названия ---
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Название задачи не может быть пустым.")

    # --- Валидация приоритета ---
    allowed = {"низкий", "обычный", "высокий"}
    priority = priority.strip().lower()
    if priority not in allowed:
        raise ValueError(f"Приоритет должен быть одним из: {', '.join(allowed)}")

    # --- Формируем задачу ---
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


# --- Простой CLI-ввод для проверки работы ---
def cli_add_task():
    """Запрашивает данные у пользователя и добавляет задачу."""
    title = input("Введите название задачи: ").strip()
    if not title:
        print("❌ Название не может быть пустым.")
        return

    priority = input("Приоритет (низкий/обычный/высокий) [обычный]: ").strip() or "обычный"

    try:
        add_task(title, priority)
    except ValueError as e:
        print(f"❌ Ошибка: {e}")


if __name__ == "__main__":
    # Небольшая демонстрация
    cli_add_task()
    cli_add_task()

    print("\nТекущий список задач:")
    for t in tasks:
        print(f"  #{t['id']} [{t['priority']}] {t['title']} — {'выполнено' if t['done'] else 'в работе'}")