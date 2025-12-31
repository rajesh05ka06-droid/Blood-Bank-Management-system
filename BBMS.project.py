import tkinter as tk
from tkinter import messagebox, ttk
import sqlite3

# ================= DATABASE =================
conn = sqlite3.connect("bbms.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS donors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    blood_group TEXT,
    phone TEXT
)
""")
conn.commit()

# ================= LOGIN WINDOW =================
def login():
    if entry_user.get() == "admin" and entry_pass.get() == "admin123":
        login_window.destroy()
        main_window()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")

login_window = tk.Tk()
login_window.title("BBMS Login")
login_window.geometry("380x300")
login_window.configure(bg="#121212")

style = ttk.Style()
style.theme_use("clam")

style.configure("Dark.TEntry",
                fieldbackground="#1e1e1e",
                background="#1e1e1e",
                foreground="#e0e0e0")

style.configure("Dark.TButton",
                background="#b71c1c",
                foreground="white",
                font=("Segoe UI", 10, "bold"),
                padding=6)

tk.Label(login_window, text="Blood Bank Login",
         bg="#b71c1c", fg="white",
         font=("Segoe UI", 18, "bold"),
         pady=12).pack(fill="x")

card = tk.Frame(login_window, bg="#1e1e1e", bd=2, relief="ridge")
card.pack(pady=30, padx=30, fill="both")

tk.Label(card, text="Username", bg="#1e1e1e", fg="#e0e0e0").pack(pady=(15,5))
entry_user = ttk.Entry(card, width=28, style="Dark.TEntry")
entry_user.pack()

tk.Label(card, text="Password", bg="#1e1e1e", fg="#e0e0e0").pack(pady=(10,5))
entry_pass = ttk.Entry(card, width=28, show="*", style="Dark.TEntry")
entry_pass.pack()

ttk.Button(card, text="LOGIN", style="Dark.TButton",
           command=login).pack(pady=20)

# ================= MAIN WINDOW =================
def main_window():
    root = tk.Tk()
    root.title("Blood Bank Management System")
    root.geometry("1000x650")
    root.configure(bg="#121212")

    # ---------------- STYLE ----------------
    style.configure("Dark.TLabel",
                    background="#121212",
                    foreground="#e0e0e0",
                    font=("Segoe UI", 11))

    style.configure("Dark.TCombobox",
                    fieldbackground="#1e1e1e",
                    background="#1e1e1e",
                    foreground="#e0e0e0")

    style.configure("Treeview",
                    background="#1e1e1e",
                    foreground="#e0e0e0",
                    fieldbackground="#1e1e1e",
                    rowheight=28)

    style.configure("Treeview.Heading",
                    background="#2b2b2b",
                    foreground="white",
                    font=("Segoe UI", 10, "bold"))

    # ---------------- FUNCTIONS ----------------
    def add_donor():
        if entry_name.get() == "" or entry_age.get() == "" or entry_phone.get() == "":
            messagebox.showwarning("Error", "All fields required")
            return

        cur.execute("INSERT INTO donors VALUES(NULL, ?, ?, ?, ?)",
                    (entry_name.get(), entry_age.get(),
                     entry_blood.get(), entry_phone.get()))
        conn.commit()
        status.set("Donor added successfully")
        clear_fields()
        view_donors()

    def view_donors():
        table.delete(*table.get_children())
        cur.execute("SELECT * FROM donors")
        for row in cur.fetchall():
            table.insert("", tk.END, values=row)

    def search_donor():
        table.delete(*table.get_children())
        cur.execute("SELECT * FROM donors WHERE blood_group=?", (entry_blood.get(),))
        for row in cur.fetchall():
            table.insert("", tk.END, values=row)

    def delete_donor():
        selected = table.selection()
        if not selected:
            messagebox.showwarning("Select", "Select donor to delete")
            return
        donor_id = table.item(selected)["values"][0]
        cur.execute("DELETE FROM donors WHERE id=?", (donor_id,))
        conn.commit()
        status.set("Donor deleted")
        view_donors()

    def clear_fields():
        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
        entry_blood.set("A+")

    # ---------------- HEADER ----------------
    tk.Label(root, text="Blood Bank Management System",
             bg="#b71c1c", fg="white",
             font=("Segoe UI", 20, "bold"),
             pady=14).pack(fill="x")

    # ---------------- FORM CARD ----------------
    form = tk.Frame(root, bg="#1e1e1e", bd=2, relief="ridge")
    form.pack(padx=20, pady=20, fill="x")

    labels = ["Name", "Age", "Blood Group", "Phone"]
    for i, lbl in enumerate(labels):
        tk.Label(form, text=lbl,
                 bg="#1e1e1e", fg="#e0e0e0",
                 font=("Segoe UI", 11)).grid(row=i, column=0, pady=10, padx=10, sticky="w")

    entry_name = ttk.Entry(form, width=30, style="Dark.TEntry")
    entry_age = ttk.Entry(form, width=30, style="Dark.TEntry")

    blood_groups = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
    entry_blood = ttk.Combobox(form, values=blood_groups,
                               width=28, style="Dark.TCombobox")
    entry_blood.set("A+")

    entry_phone = ttk.Entry(form, width=30, style="Dark.TEntry")

    entry_name.grid(row=0, column=1)
    entry_age.grid(row=1, column=1)
    entry_blood.grid(row=2, column=1)
    entry_phone.grid(row=3, column=1)

    # ---------------- BUTTONS ----------------
    btn_frame = tk.Frame(root, bg="#121212")
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="Add Donor", style="Dark.TButton",
               command=add_donor).grid(row=0, column=0, padx=6)
    ttk.Button(btn_frame, text="Search Blood", style="Dark.TButton",
               command=search_donor).grid(row=0, column=1, padx=6)
    ttk.Button(btn_frame, text="Delete Donor", style="Dark.TButton",
               command=delete_donor).grid(row=0, column=2, padx=6)
    ttk.Button(btn_frame, text="View All", style="Dark.TButton",
               command=view_donors).grid(row=0, column=3, padx=6)
    ttk.Button(btn_frame, text="Clear", style="Dark.TButton",
               command=clear_fields).grid(row=0, column=4, padx=6)

    # ---------------- TABLE ----------------
    table_frame = tk.Frame(root, bg="#121212")
    table_frame.pack(padx=20, pady=20, fill="both", expand=True)

    cols = ("ID", "Name", "Age", "Blood", "Phone")
    table = ttk.Treeview(table_frame, columns=cols, show="headings")

    for col in cols:
        table.heading(col, text=col)
        table.column(col, anchor="center")

    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scrollbar.set)

    table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ---------------- STATUS BAR ----------------
    status = tk.StringVar(value="Ready")
    tk.Label(root, textvariable=status,
             bg="#1e1e1e", fg="#e0e0e0",
             anchor="w", padx=10).pack(fill="x", side="bottom")

    view_donors()
    root.mainloop()

login_window.mainloop()
