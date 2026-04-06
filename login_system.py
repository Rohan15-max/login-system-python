import json

print("🔐 Login System")

# load users from file
try:
    with open("users.json", "r") as file:
        users = json.load(file)
except:
    users = {}

while True:
    print("\n1. Signup")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    # SIGNUP
    if choice == "1":
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username in users:
            print("❌ Username already exists!")
        else:
            users[username] = password

            with open("users.json", "w") as file:
                json.dump(users, file)

            print("✅ Signup successful!")

    # LOGIN
    elif choice == "2":
        username = input("Enter username: ")
        password = input("Enter password: ")

        if username in users and users[username] == password:
            print("🎉 Login successful!")
        else:
            print("❌ Invalid username or password")

    # EXIT
    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice ❌")