import tkinter as tk
from tkinter import messagebox, simpledialog

class TaskManager:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 Task Manager")
        self.root.geometry("400x400")

        self.task_list = []

        self.label = tk.Label(root, text="Task Manager", font=("Arial", 16))
        self.label.pack(pady=10)

        self.task_entry = tk.Entry(root, width=30)
        self.task_entry.pack(pady=5)

        self.add_btn = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_btn.pack(pady=5)

        self.del_btn = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.del_btn.pack(pady=5)

        self.update_btn = tk.Button(root, text="Update Task", command=self.update_task)
        self.update_btn.pack(pady=5)

        self.view_btn = tk.Button(root, text="View Tasks", command=self.view_tasks)
        self.view_btn.pack(pady=5)

        self.exit_btn = tk.Button(root, text="Exit", command=root.quit)
        self.exit_btn.pack(pady=5)

        self.tasks_display = tk.Text(root, height=10, width=45)
        self.tasks_display.pack(pady=10)

    def add_task(self):
        task = self.task_entry.get().strip().capitalize()
        if task:
            if task in self.task_list:
                messagebox.showinfo("Duplicate", "❌ Task already exists!")
            else:
                self.task_list.append(task)
                self.task_entry.delete(0, tk.END)
                messagebox.showinfo("Success", "✅ Task Added!")
        else:
            messagebox.showwarning("Empty", "❌ Please enter a task!")

    def delete_task(self):
        task = self.task_entry.get().strip().capitalize()
        if task in self.task_list:
            self.task_list.remove(task)
            messagebox.showinfo("Deleted", "✅ Task Deleted!")
        else:
            messagebox.showerror("Not Found", "❌ Task not found!")

    def update_task(self):
        task = self.task_entry.get().strip().capitalize()
        if task in self.task_list:
            index = self.task_list.index(task)
            new_task = simpledialog.askstring("Update", "Enter new task name:")
            if new_task:
                self.task_list[index] = new_task.capitalize()
                messagebox.showinfo("Updated", "✅ Task Updated!")
            else:
                messagebox.showwarning("Empty", "❌ New task cannot be empty!")
        else:
            messagebox.showerror("Not Found", "❌ Task not found!")

    def view_tasks(self):
        self.tasks_display.delete("1.0", tk.END)
        if not self.task_list:
            self.tasks_display.insert(tk.END, "No tasks added yet.")
        else:
            for idx, task in enumerate(self.task_list, 1):
                self.tasks_display.insert(tk.END, f"{idx}. {task}\n")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManager(root)
    root.mainloop()
