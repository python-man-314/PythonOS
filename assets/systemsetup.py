import hashlib
import json
def hash_password():
    unhashed = setupparameters["password"]
    setupparameters["password"] = hashlib.sha256(unhashed.encode('utf-8')).hexdigest()
with open('assets/systemparams.json', "r") as file:
    setupparameters = json.load(file)
def outofboxsetup():
    import json
    import time
    import colorama
    if setupparameters["setup_completed"]:
        print("", end="")
    else:
        print("Welcome to setup.")
        print("This program will get your device set up for usage.")
        setupparameters["username"] = input("Please enter a username: ")
        setupparameters["password"] = input("Please enter a password: ")
        hash_password()
        setupparameters["setup_completed"] = True
        with open('assets/systemparams.json', "w") as file:
            json.dump(setupparameters, file, indent=2)
        print(colorama.Fore.GREEN + "You have completed setup.")
        time.sleep(2)
