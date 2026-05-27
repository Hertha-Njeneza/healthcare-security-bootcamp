 # Healthcare Login System
# Project 1 - Secure Authentication System
# Day 1 - Basic Authentication

# Our user database - username and password
users = {
    "dr.smith": "password123",
    "nurse.jones": "welcome456",
    "admin.clark": "secure789"
}

# Login function
def login():
    print("=== Hospital Security System ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in users:
        if users[username] == password:
            print(f"Access granted. Welcome {username}")
        else:
            print("Access denied. Wrong password.")
    else:
        print("Access denied. User not found.")

# Run the login
login()