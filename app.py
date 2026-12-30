
import csv
from pathlib import Path

todos = []
CSV_FILE = Path(__file__).with_name("todos.csv")


def add_one_task(title):
    title = title.strip()

    if not title:
        print("Task title cannot be empty.")
        return

    todos.append(title)
    print("Task added successfully.")


def print_list():
    if not todos:
        print("There are no pending tasks.")
        return

    for index, task in enumerate(todos, start=1):
        print(f"{index}. {task}")


def delete_task(number_to_delete):
    if 1 <= number_to_delete <= len(todos):
        todos.pop(number_to_delete - 1)
        print("Task deleted successfully.")
    else:
        print("Invalid task number.")


def save_todos():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        for task in todos:
            writer.writerow([task])

    print("Tasks saved successfully.")


def load_todos():
    if not CSV_FILE.exists():
        print("No saved tasks found.")
        return

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        todos.clear()

        for row in reader:
            if row:
                todos.append(row[0])

    print("Tasks loaded successfully.")


def main():
    load_todos()

    while True:
        print("\n--- TODO LIST ---")
        print("1. Add task")
        print("2. List tasks")
        print("3. Delete task")
        print("4. Save tasks")
        print("5. Load tasks")
        print("6. Exit")

        option = input("Choose an option: ").strip()

        if option == "1":
            title = input("Enter task title: ")
            add_one_task(title)

        elif option == "2":
            print_list()

        elif option == "3":
            print_list()

            try:
                number = int(input("Enter task number: "))
                delete_task(number)
            except ValueError:
                print("Please enter a valid number.")

        elif option == "4":
            save_todos()

        elif option == "5":
            load_todos()

        elif option == "6":
            save_todos()
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
