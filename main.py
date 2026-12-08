import csv

FILENAME = "todos.csv"
todos = []

def add_one_task(title):
    title = title.strip()
    if title == "":
        print("Task title can't be empty.")
        return
    todos.append(title)
    print(f"Added: {title}")

def print_list():
    if len(todos) == 0:
        print("No pending tasks.")
        return
    print("\nPending tasks:")
    for position, task in enumerate(todos, start=1):
        print(f"{position}. {task}")

def delete_task(number_to_delete):
    try:
        index = int(number_to_delete) - 1
    except ValueError:
        print("Please enter a number.")
        return
    if 0 <= index < len(todos):
        removed = todos.pop(index)
        print(f"Deleted: {removed}")
    else:
        print("That task number doesn't exist.")

def save_todos():
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        for task in todos:
            writer.writerow([task])
    print(f"Saved {len(todos)} task(s) to {FILENAME}")

def load_todos():
    try:
        with open(FILENAME, "r", newline="") as file:
            reader = csv.reader(file)
            todos.clear()
            for row in reader:
                if row:
                    todos.append(row[0])
        print(f"Loaded {len(todos)} task(s) from {FILENAME}")
    except FileNotFoundError:
        print(f"No {FILENAME} found yet. Save some tasks first.")

def main():
    load_todos()
    while True:
        print("""
Choose an option:
  1. Add a task
  2. Show tasks
  3. Delete a task
  4. Save tasks to todos.csv
  5. Load tasks from todos.csv
  6. Exit""")
        choice = input("> ").strip()

        if choice == "1":
            add_one_task(input("Task title: "))
        elif choice == "2":
            print_list()
        elif choice == "3":
            if len(todos) == 0:
                print("No tasks to delete.")
                continue
            print_list()
            delete_task(input("Number of the task to delete: "))
        elif choice == "4":
            save_todos()
        elif choice == "5":
            load_todos()
        elif choice == "6":
            save_todos()
            print("Bye!")
            break
        else:
            print("Invalid option, choose 1-6.")


if __name__ == "__main__":
    main()