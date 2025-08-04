import mysql.connector
from cryptography.fernet import Fernet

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
def add_password(cursor, service, username, password, key):
    try:
        if service and username and password:
            encrypted_password = encrypt_password(key, password)
            cursor.execute("INSERT INTO passwords (service_name, username, password) VALUES (%s, %s, %s)",
                           (service, username, encrypted_password))
            db_connection.commit()  # Commit changes to the database
            print("Password added successfully!")
        else:
            print("Please fill in all the fields.")
    except Exception as e:
        print(f"Error adding password: {e}")

# Get password from the database
def get_password(cursor, service, key):
    try:
        cursor.execute("SELECT username, password FROM passwords WHERE service_name = %s", (service,))
        result = cursor.fetchone()

        if result:
            decrypted_password = decrypt_password(key, result[1])
            print(f"Username: {result[0]}\nPassword: {decrypted_password}")
        else:
            print("Password not found.")
    except Exception as e:
        print(f"Error retrieving password: {e}")

# Set up MySQL connection
try:
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",  # Default username for XAMPP MySQL
        password="",  # Default password for XAMPP MySQL
        database="password_manager"
    )
    print("Database connected successfully.")
except mysql.connector.Error as err:
    print(f"Error: {err}")
    exit()

# Initialize encryption key
key = generate_key()

# Create cursor
cursor = db_connection.cursor()

# Create table if not exists (for initial setup)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS passwords (
        id INT AUTO_INCREMENT PRIMARY KEY,
        service_name VARCHAR(255) NOT NULL,
        username VARCHAR(255) NOT NULL,
        password TEXT NOT NULL
    )
""")
db_connection.commit()

# CLI Loop
while True:
    print("\nPassword Manager CLI")
    print("1. Add Password")
    print("2. Get Password")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        service = input("Enter Account Name: ")
        username = input("Enter Username: ")
        password = input("Enter Password: ")
        add_password(cursor, service, username, password, key)
    elif choice == "2":
        service = input("Enter Account Name: ")
        get_password(cursor, service, key)
    elif choice == "3":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

# Close the cursor and database connection
cursor.close()
db_connection.close()