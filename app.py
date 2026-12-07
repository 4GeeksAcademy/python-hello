import csv

# ─── FUNCIONES ───

def add_task(tasks):
    """Añade una nueva tarea a la lista."""
    title = input("📝 Escribe el título de la tarea: ")
    new_task = {"texto": title, "completada": False}
    tasks.append(new_task)
    print(f"✅ Tarea añadida: {title}")


def show_tasks(tasks):
    """Muestra todas las tareas con su número y estado."""
    if not tasks:
        print("📭 No hay tareas. ¡Añade una primero!")
        return

    print("\n📋 Tus tareas:")
    print("-" * 20)
    for i, task in enumerate(tasks, start=1):
        estado = "✅" if task["completada"] else " "
        print(f"{i}. [{estado}] {task['texto']}")
    print("-" * 20)


def delete_task(tasks):
    """Elimina una tarea por su número (posición visible para el usuario)."""
    if not tasks:
        print("📭 No hay tareas para eliminar.")
        return

    show_tasks(tasks)

    try:
        num = int(input("\n🔢 Número de la tarea a eliminar: "))
    except ValueError:
        print("❌ Debes escribir un número válido.")
        return

    index = num - 1

    if index < 0 or index >= len(tasks):
        print("❌ Ese número de tarea no existe.")
        return

    removed = tasks.pop(index)
    print(f"🗑️ Tarea eliminada: {removed['texto']}")


def save_tasks(tasks):
    """Guarda todas las tareas en todos.csv (sobrescribe el archivo)."""
    with open("todos.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["texto", "completada"])
        writer.writeheader()
        writer.writerows(tasks)
    print("💾 Tareas guardadas en todos.csv")


def load_tasks():
    """
    Carga las tareas desde todos.csv.
    Si el archivo no existe, devuelve una lista vacía.
    """
    try:
        with open("todos.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            tasks = []
            for row in reader:
                task = {
                    "texto": row["texto"],
                    "completada": row["completada"] == "True"
                }
                tasks.append(task)
        print(f"📂 Tareas cargadas desde todos.csv ({len(tasks)} tareas)")
        return tasks
    except FileNotFoundError:
        print("📭 No se encontró archivo guardado. Empezando lista vacía.")
        return []


# ─── PROGRAMA PRINCIPAL ───

if __name__ == "__main__":
    tasks = load_tasks()

    while True:
        print("\n" + "=" * 25)
        print("     📋 LISTA DE TAREAS")
        print("=" * 25)
        print("1. Añadir tarea")
        print("2. Mostrar tareas")
        print("3. Eliminar tarea")
        print("4. Guardar tareas")
        print("5. Salir")
        print("=" * 25)

        opcion = input("👉 ¿Qué quieres hacer? [1-5]: ")

        if opcion == "1":
            add_task(tasks)
        elif opcion == "2":
            show_tasks(tasks)
        elif opcion == "3":
            delete_task(tasks)
        elif opcion == "4":
            save_tasks(tasks)
        elif opcion == "5":
            save_tasks(tasks)
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Elige del 1 al 5.")
