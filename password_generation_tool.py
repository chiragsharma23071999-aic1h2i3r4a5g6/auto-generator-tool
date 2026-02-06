# importing random module to generate random characters
import random

# importing datetime module to get current date and time
import datetime


# creating a class called PasswordTool
class PasswordTool:

    # constructor method which runs automatically when object is created
    def __init__(self):

        # tuple of all uppercase letters
        self.uppercase = (
            'A','B','C','D','E','F','G','H','I','J',
            'K','L','M','N','O','P','Q','R','S','T',
            'U','V','W','X','Y','Z'
        )

        # tuple of all lowercase letters
        self.lowercase = (
            'a','b','c','d','e','f','g','h','i','j',
            'k','l','m','n','o','p','q','r','s','t',
            'u','v','w','x','y','z'
        )

        # tuple of numbers from 0 to 9
        self.numbers = (
            '0','1','2','3','4','5','6','7','8','9'
        )

        # tuple of special symbols
        self.symbols = (
            '!','@','#','$','%','&','*'
        )

        # combining all characters into one tuple
        self.all_characters = (
            self.uppercase +
            self.lowercase +
            self.numbers +
            self.symbols
        )

    # function to generate a password
    def generate_password(self, current_user):

        # asking user to enter the length of password
        length = int(input("Enter password length: "))

        # empty string to store the password
        password = ""

        # loop runs for the length entered by user
        for i in range(length):
            # randomly choosing one character and adding to password
            password = password + random.choice(self.all_characters)

        # printing the generated password
        print("Generated Password:", password)

        # asking user if they want to save the password
        save = input("Do you want to save this password? (yes/no): ")

        # checking if user entered yes
        if save.lower() == "yes":
            # asking account name like Instagram or Gmail
            account = input("Enter account name (e.g., Instagram): ")
            # calling save_password function
            self.save_password(current_user, account, password)

    # function to check password strength
    def check_password(self):

        # taking password input from user
        password = input("Enter password to check: ")

        # variables to check different conditions
        has_upper = False
        has_lower = False
        has_digit = False
        has_symbol = False

        # checking each character in password
        for ch in password:
            if ch.isupper():
                has_upper = True
            elif ch.islower():
                has_lower = True
            elif ch.isdigit():
                has_digit = True
            else:
                has_symbol = True

        # checking all conditions for strong password
        if len(password) >= 8 and has_upper and has_lower and has_digit and has_symbol:
            print("Password Strength: STRONG")
        else:
            print("Password Strength: WEAK")

    # function to save password into a file
    def save_password(self, username, account, password):

        # opening file in append mode
        file = open("saved_passwords.txt", "a")

        # getting current date and time
        current_time = datetime.datetime.now()

        # writing details into file
        file.write("User: " + username + "\n")
        file.write("Account: " + account + "\n")
        file.write("Password: " + password + "\n")
        file.write("Saved on: " + str(current_time) + "\n")
        file.write("-----------------------------\n")

        # closing the file
        file.close()

        # message for successful saving
        print("Password saved successfully.")

    # function to view saved passwords of current user
    def view_passwords(self, current_user):

        try:
            # opening the file in read mode
            file = open("saved_passwords.txt", "r")
            data = file.readlines()
            file.close()

            # printing header
            print("\nSaved Passwords for user:", current_user)
            print("------------------------------------")

            # variable to check if user's data is found
            found = False

            # reading each line from file
            for line in data:
                # checking if line contains current user's name
                if "User: " + current_user in line:
                    found = True
                # printing lines related to that user
                if found:
                    print(line.strip())
                # stopping when separator is found
                if "-----------------------------" in line:
                    found = False

        # handling error if file does not exist
        except FileNotFoundError:
            print("No saved passwords file found.")


# MAIN PROGRAM STARTS HERE

# creating object of PasswordTool class
tool = PasswordTool()

# welcome message
print("WELCOME TO PASSWORD APPLICATION")

# taking username from user
current_user = input("Enter your username: ")

# infinite loop to keep program running
while True:

    print("\nLogged in as:", current_user)

    # menu options
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. View My Saved Passwords")
    print("4. Exit")

    # taking user choice
    choice = input("Enter your choice: ")

    # calling functions based on user choice
    if choice == '1':
        tool.generate_password(current_user)

    elif choice == '2':
        tool.check_password()

    elif choice == '3':
        tool.view_passwords(current_user)

    elif choice == '4':
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
