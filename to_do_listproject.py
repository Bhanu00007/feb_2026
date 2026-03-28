class TaskManager:
    def __init__(self):
        self.data = []

    def add(self, work):
        self.data.append({"work": work, "done": False})
        print("Task added!")

    def delete(self, work):
        for item in self.data:
            if item["work"] == work:
                self.data.remove(item)
                print("Task deleted!")
                return
        print("Task not available!")

    def complete(self, work):
        for item in self.data:
            if item["work"] == work:
                item["done"] = True
                print("Task completed!")
                return
        print("Task not found!")

    def show(self):
        if len(self.data) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, item in enumerate(self.data, 1):
                status = "Done" if item["done"] else "Pending"
                print(f"{i}. {item['work']} --> {status}")


def run_app():
    manager = TaskManager()

    while True:
        print("\n==== TASK MENU ====")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Complete Task")
        print("4. View Tasks")
        print("5. Quit")

        option = input("Choose option (1-5): ")

        if option == '1':
            work = input("Enter task: ")
            manager.add(work)

        elif option == '2':
            work = input("Enter task to delete: ")
            manager.delete(work)

        elif option == '3':
            work = input("Enter task to complete: ")
            manager.complete(work)

        elif option == '4':
            manager.show()

        elif option == '5':
            print("Closing program...")
            break

        else:
            print("Wrong choice! Try again.")


run_app()