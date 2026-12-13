
# Basic Login System

# Predefined username and password
correct_username = "admin"
correct_password = "12345"

# Take input from user
username = input("Enter Username: ")
password = input("Enter Password: ")

# Check login details
if username == correct_username and password == correct_password:
    print("\nLogin Successful!")
    print("Welcome to Dashboard.")
else:
    print("\nInvalid Username or Password!")
    print("Please try again.")
