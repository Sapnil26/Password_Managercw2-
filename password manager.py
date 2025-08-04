import tkinter as tk
from tkinter import messagebox
from cryptography.fernet import Fernet
import mysql.connector

# Generate encryption key
def generate_key():
    return Fernet.generate_key()

# Encrypt password
def encrypt_password(key, password):
    f = Fernet(key)
    return f.encrypt(password.encode()).decode()

# Decrypt password
def decrypt_password(key, encrypted_password):
    f = Fernet(key)
    return f.decrypt(encrypted_password.encode()).decode()

# Add password to the database
def add_password():
    service = service_entry.get()
    username = username_entry.get()
    password = password_entry.get()

    if service and username and password:
        encrypted_password = encrypt_password(key, password)
        cursor = db_connection.cursor()
        cursor.execute("INSERT INTO passwords (service_name, username, password) VALUES (%s, %s, %s)",
                       (service, username, encrypted_password))
        db_connection.commit()
        cursor.close()
        messagebox.showinfo("Success", "Password added successfully!")
    else:
        messagebox.showwarning("Error", "Please fill in all the fields.")

# Get password from the database
def get_password():
    service = service_entry.get()
    cursor = db_connection.cursor()
    cursor.execute("SELECT username, password FROM passwords WHERE service_name = %s", (service,))
    result = cursor.fetchone()
    cursor.close()

    if result:
        decrypted_password = decrypt_password(key, result[1])
        messagebox.showinfo("Password", f"Username: {result[0]}\nPassword: {decrypted_password}")
    else:
        messagebox.showwarning("Error", "Password not found.")

# Initialize encryption key
key = generate_key()

# Set up MySQL connection
db_connection = mysql.connector.connect(
    host="localhost",
    user="root",  # Default username for XAMPP MySQL
    password="",  # Default password for XAMPP MySQL
    database="password_manager"
)

# Create the GUI window
window = tk.Tk()
window.title("Password Manager")
window.configure(bg="orange")
window.resizable(False, False)

# Center frame for the UI components
center_frame = tk.Frame(window, bg="#d3d3d3")
center_frame.grid(row=0, column=0, padx=10, pady=10)

# Instructions Label
instructions = '''To add a password, fill all the fields and press "Add Password".
To view a password, enter Account Name and press "Get Password".'''
instruction_label = tk.Label(center_frame, text=instructions, bg="#d3d3d3")
instruction_label.grid(row=0, column=1, padx=10, pady=5)

# Service name input
service_label = tk.Label(center_frame, text="Account:", bg="#d3d3d3")
service_label.grid(row=1, column=0, padx=10, pady=5)
service_entry = tk.Entry(center_frame)
service_entry.grid(row=1, column=1, padx=10, pady=5)

# Username input
username_label = tk.Label(center_frame, text="Username:", bg="#d3d3d3")
username_label.grid(row=2, column=0, padx=10, pady=5)
username_entry = tk.Entry(center_frame)
username_entry.grid(row=2, column=1, padx=10, pady=5)

# Password input
password_label = tk.Label(center_frame, text="Password:", bg="#d3d3d3")
password_label.grid(row=3, column=0, padx=10, pady=5)
password_entry = tk.Entry(center_frame, show="*")
password_entry.grid(row=3, column=1, padx=10, pady=5)

# Buttons
add_button = tk.Button(center_frame, text="Add Password", command=add_password, height=1, width=10)
add_button.grid(row=5, column=4, padx=10, pady=5)

get_button = tk.Button(center_frame, text="Get Password", command=get_password, height=1, width=10)
get_button.grid(row=6, column=4, padx=10, pady=5)

# Signature label
signature = "Developed by Student"
signature_label = tk.Label(center_frame, text=signature, bg="#d3d3d3")
signature_label.grid(row=7, column=1, padx=5, pady=5)

# Run the window
window.mainloop()

# Close the database connection when the window is closed
db_connection.close()