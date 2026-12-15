import csv
import os

# Lista en memoria para almacenar tareas
tasks = []

CSV_FILE = "todos.csv"


def add_one_task(title):
    """
    Agrega una nueva tarea a la lista en memoria.
    
    Args:
        title (str): El título o descripción de la tarea
        
    Returns:
        dict: La tarea agregada con su información
    """
    if not title or not isinstance(title, str):
        raise ValueError("El título debe ser un string no vacío")
    
    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }
    tasks.append(task)
    print(f"✓ Tarea agregada: {title}")
    return task


def print_list():
    """Imprime todas las tareas con posiciones numéricas claras."""
    if not tasks:
        print("\nℹ No hay tareas en la lista.\n")
        return
    
    print("\n========== LISTA DE TAREAS ==========")
    for index, task in enumerate(tasks, 1):
        status = "✓" if task["completed"] else " "
        print(f"[{index}] [{status}] {task['title']}")
    print("=====================================\n")


def delete_task(number_to_delete):
    """
    Elimina una tarea usando su posición en la lista.
    
    Args:
        number_to_delete (int): La posición de la tarea a eliminar (1-indexado)
    """
    global tasks
    
    if not isinstance(number_to_delete, int) or number_to_delete < 1:
        raise ValueError("Debe proporcionar un número válido")
    
    if number_to_delete > len(tasks):
        raise ValueError(f"No existe tarea en posición {number_to_delete}")
    
    deleted_task = tasks.pop(number_to_delete - 1)
    print(f"✓ Tarea eliminada: {deleted_task['title']}")


def save_todos():
    """Persiste las tareas en todos.csv."""
    if not tasks:
        print("ℹ No hay tareas para guardar.")
        return
    
    try:
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['id', 'title', 'completed'])
            writer.writeheader()
            writer.writerows(tasks)
        print(f"✓ Tareas guardadas en {CSV_FILE} ({len(tasks)} tarea(s))")
    except IOError as e:
        print(f"✗ Error al guardar: {e}")


def load_todos():
    """Carga tareas desde todos.csv hacia memoria."""
    global tasks
    
    if not os.path.exists(CSV_FILE):
        print(f"ℹ Archivo {CSV_FILE} no encontrado. Comenzando con lista vacía.")
        return
    
    try:
        tasks.clear()
        with open(CSV_FILE, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                task = {
                    "id": int(row['id']),
                    "title": row['title'],
                    "completed": row['completed'].lower() == 'true'
                }
                tasks.append(task)
        print(f"✓ Tareas cargadas desde {CSV_FILE} ({len(tasks)} tarea(s))")
    except (IOError, ValueError) as e:
        print(f"✗ Error al cargar: {e}")


def show_menu():
    """Muestra el menú de opciones."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar nueva tarea")
    print("2. Ver todas las tareas")
    print("3. Eliminar una tarea")
    print("4. Guardar tareas")
    print("5. Cargar tareas")
    print("6. Salir")
    print("====================================")


def main():
    """Función principal - CLI interactiva."""
    print("\n╔════════════════════════════════╗")
    print("║  GESTOR DE TAREAS - BIENVENIDA ║")
    print("╚════════════════════════════════╝")
    
    # Cargar tareas existentes al iniciar
    load_todos()
    
    while True:
        show_menu()
        choice = input("Selecciona una opción (1-6): ").strip()
        
        if choice == "1":
            title = input("Ingresa el título de la tarea: ").strip()
            if title:
                try:
                    add_one_task(title)
                except ValueError as e:
                    print(f"✗ Error: {e}")
            else:
                print("✗ El título no puede estar vacío.")
        
        elif choice == "2":
            print_list()
        
        elif choice == "3":
            print_list()
            try:
                number = int(input("Ingresa el número de la tarea a eliminar: ").strip())
                delete_task(number)
            except ValueError as e:
                print(f"✗ Error: {e}")
        
        elif choice == "4":
            save_todos()
        
        elif choice == "5":
            load_todos()
        
        elif choice == "6":
            print("\n¿Deseas guardar antes de salir? (s/n): ", end="")
            if input().strip().lower() == "s":
                save_todos()
            print("✓ ¡Hasta luego!\n")
            break
        
        else:
            print("✗ Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()