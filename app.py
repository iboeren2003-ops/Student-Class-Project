import tkinter as tk
from tkinter import ttk, messagebox
from student import Student


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management")
        self.root.geometry("760x540")
        self.root.minsize(680, 480)

        self.students = {}
        self._build_interface()

    def _build_interface(self):
        main = ttk.Frame(self.root, padding=20)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Student Management System",
                  font=("Arial", 20, "bold")).pack(anchor="w")
        ttk.Label(main, text="A simple GUI based on the Student class diagram",
                  font=("Arial", 10)).pack(anchor="w", pady=(2, 16))

        form = ttk.LabelFrame(main, text="Student Information", padding=12)
        form.pack(fill="x")

        self.entries = {}
        fields = [
            ("Student ID", "studentID"),
            ("First Name", "firstName"),
            ("Last Name", "lastName"),
            ("Email", "email"),
            ("Age", "age"),
        ]

        for row, (label, key) in enumerate(fields):
            ttk.Label(form, text=label + ":").grid(row=row, column=0, sticky="w", padx=6, pady=5)
            entry = ttk.Entry(form, width=38)
            entry.grid(row=row, column=1, sticky="ew", padx=6, pady=5)
            self.entries[key] = entry

        form.columnconfigure(1, weight=1)

        buttons = ttk.Frame(main)
        buttons.pack(fill="x", pady=12)
        ttk.Button(buttons, text="Add Student", command=self.add_student).pack(side="left", padx=(0, 8))
        ttk.Button(buttons, text="Show Details", command=self.show_details).pack(side="left", padx=8)
        ttk.Button(buttons, text="Update Email", command=self.update_email).pack(side="left", padx=8)
        ttk.Button(buttons, text="Clear", command=self.clear_form).pack(side="left", padx=8)

        content = ttk.LabelFrame(main, text="Registered Students", padding=10)
        content.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(
            content,
            columns=("id", "name", "email", "age"),
            show="headings",
            height=8
        )
        for col, heading, width in [
            ("id", "Student ID", 100),
            ("name", "Full Name", 180),
            ("email", "Email", 250),
            ("age", "Age", 60),
        ]:
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=width, anchor="w")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.load_selected)

        ttk.Label(main, text="Select a student from the table to view or update their information.",
                  foreground="gray").pack(anchor="w", pady=(8, 0))

    def _get_values(self):
        values = {key: entry.get().strip() for key, entry in self.entries.items()}
        if not all(values.values()):
            messagebox.showwarning("Missing information", "Please complete all fields.")
            return None
        try:
            values["studentID"] = int(values["studentID"])
            values["age"] = int(values["age"])
            if values["age"] < 1:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid input", "Student ID and age must be valid positive numbers.")
            return None
        if "@" not in values["email"] or "." not in values["email"].split("@")[-1]:
            messagebox.showerror("Invalid email", "Please enter a valid email address.")
            return None
        return values

    def add_student(self):
        values = self._get_values()
        if values is None:
            return
        sid = values["studentID"]
        if sid in self.students:
            messagebox.showerror("Duplicate ID", "A student with this ID already exists.")
            return
        student = Student(
            values["studentID"], values["firstName"], values["lastName"],
            values["email"], values["age"]
        )
        self.students[sid] = student
        self.tree.insert("", "end", iid=str(sid),
                         values=(sid, f"{student.firstName} {student.lastName}",
                                 student.email, student.age))
        messagebox.showinfo("Success", "Student added successfully.")
        self.clear_form()

    def _selected_student(self):
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("No selection", "Please select a student from the table.")
            return None
        return self.students[int(selection[0])]

    def show_details(self):
        student = self._selected_student()
        if student:
            messagebox.showinfo("Student Details", student.getDetails())

    def update_email(self):
        student = self._selected_student()
        if not student:
            return
        new_email = self.entries["email"].get().strip()
        if "@" not in new_email or "." not in new_email.split("@")[-1]:
            messagebox.showerror("Invalid email", "Enter the new email in the Email field.")
            return
        student.updateEmail(new_email)
        self.tree.set(str(student.studentID), "email", student.email)
        messagebox.showinfo("Success", "Student email updated successfully.")

    def load_selected(self, _event):
        student = self._selected_student()
        if not student:
            return
        values = {
            "studentID": student.studentID,
            "firstName": student.firstName,
            "lastName": student.lastName,
            "email": student.email,
            "age": student.age,
        }
        for key, value in values.items():
            self.entries[key].delete(0, tk.END)
            self.entries[key].insert(0, str(value))

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
