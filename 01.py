# variables
signup_done = 0
login_done = 0
stored_name = ""
stored_password = ""
stored_email = ""


def signup_login():
    global signup_done, login_done
    global stored_name, stored_password, stored_email

    # Signup
    if signup_done == 0:
        stored_name = input("Enter your name: ")
        stored_password = input("Enter your password: ")
        stored_email = input("Enter your email: ")
        confirm_password = input("Enter confirm password: ")

        if stored_password == confirm_password:
            signup_done = 1
            print("Signup successful")
        else:
            print("Password and confirm password do not match")
            return

    # Login
    user_name = input("Enter your name for login: ")
    user_password = input("Enter your password for login: ")

    if user_name == stored_name and user_password == stored_password:
        login_done = 1
        print("Login successful")
    else:
        print("Login failed")


is_account = input("Do you already have an account? (yes/no): ")

if is_account == "no":
    signup_login()

elif is_account == "yes":
    # If user already has an account, we need some stored data to compare with.
    # For demo purpose, let's assume account already exists:
    stored_name = "maaz"
    stored_password = "1234"

    user_name = input("Enter your name: ")
    user_password = input("Enter your password: ")

    if user_name == stored_name and user_password == stored_password:
        print("Login successful")
    else:
        print("Login failed")