import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

# Database config
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Abhinay@123"
DB_NAME = "tkinter"

# Function to connect DB and return connection, cursor
def get_db_connection():
    conn = mysql.connector.connect(
        host=DB_HOST, user=DB_USER, password=DB_PASSWORD, database=DB_NAME
    )
    return conn, conn.cursor()

# Function to insert data
def save_data():
    name = entry_name.get()
    age = entry_age.get()
    email = entry_email.get()

    if name == "" or age == "" or email == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        conn, cursor = get_db_connection()

        # Create table if not exists
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                age INT,
                email VARCHAR(100)
            )
        """)

        # Insert record
        sql = "INSERT INTO users (name, age, email) VALUES (%s, %s, %s)"
        cursor.execute(sql, (name, age, email))
        conn.commit()

        messagebox.showinfo("Success", "Data inserted successfully!")

        # Clear fields
        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_email.delete(0, tk.END)

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
    finally:
        cursor.close()
        conn.close()

# Function to show table records
def show_table():
    try:
        conn, cursor = get_db_connection()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()

        # Create new window
        win = tk.Toplevel(root)
        win.title("Users Table")
        win.geometry("500x300")

        # Treeview widget
        tree = ttk.Treeview(win, columns=("ID", "Name", "Age", "Email"), show="headings")
        tree.heading("ID", text="ID")
        tree.heading("Name", text="Name")
        tree.heading("Age", text="Age")
        tree.heading("Email", text="Email")
        tree.pack(fill=tk.BOTH, expand=True)

        # Insert rows into treeview
        for row in rows:
            tree.insert("", tk.END, values=row)

        cursor.close()
        conn.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Function to delete table
def delete_table():
    try:
        conn, cursor = get_db_connection()
        cursor.execute("DROP TABLE IF EXISTS users")
        conn.commit()
        messagebox.showinfo("Success", "Table 'users' deleted successfully!")
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# ------------------- Tkinter GUI -------------------
root = tk.Tk()
root.title("User Data Entry Form")
root.geometry("400x400")

# Heading
tk.Label(root, text="Enter User Details", font=("Arial", 16, "bold")).pack(pady=10)

# Name
tk.Label(root, text="Name:").pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack()

# Age
tk.Label(root, text="Age:").pack()
entry_age = tk.Entry(root, width=30)
entry_age.pack()

# Email
tk.Label(root, text="Email:").pack()
entry_email = tk.Entry(root, width=30)
entry_email.pack()

# Buttons
submit_btn = tk.Button(root, text="Submit", command=save_data, bg="green", fg="white")
submit_btn.pack(pady=10)

show_btn = tk.Button(root, text="Show Table", command=show_table, bg="blue", fg="white")
show_btn.pack(pady=10)

delete_btn = tk.Button(root, text="Delete Table", command=delete_table, bg="red", fg="white")
delete_btn.pack(pady=10)

root.mainloop()
