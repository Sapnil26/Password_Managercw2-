import getpass

class PasswordManager:
    def __init__(self):
        self.passwords = {}

    def add_password(self):
        website = input("Enter the website or service name: ")
        username = input("Enter the username: ")
        password = getpass.getpass("Enter the password: ")
        self.passwords[website] = {"username": username, "password": password}
        print(f"Password for {website} added successfully!")

    def view_password(self):
        website = input("Enter the website or service name: ")
        if website in self.passwords:
            print(f"Username: {self.passwords[website]['username']}")
            print(f"Password: {self.passwords[website]['password']}")
        else:
            print("No password found for this website.")

    def delete_password(self):
        website = input("Enter the website or service name to delete: ")
        if website in self.passwords:
            del self.passwords[website]
            print(f"Password for {website} deleted successfully.")
        else:
            print("No password found for this website.")

    def display_menu(self):
        while True:
            print("\nPassword Manager Menu")
            print("1. Add a password")
            print("2. View a password")
            print("3. Delete a password")
            print("4. Exit")

            choice = input("Choose an option (1-4): ")
            if choice == "1":
                self.add_password()
            elif choice == "2":
                self.view_password()
            elif choice == "3":
                self.delete_password()
            elif choice == "4":
                print("Exiting password manager...")
                break
            else:
                print("Invalid option, please try again.")

if __name__ == "__main__":
    manager = PasswordManager()
    manager.display_menu()