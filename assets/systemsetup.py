def outofboxsetup():
    import json
    import time
    with open('assets/systemparams.json', "r") as file:
        setupparameters = json.load(file)
    if setupparameters["setup_completed"]:
        print("", end="")
    else:
        print("Welcome to setup.")
        print("This program will get your device set up for usage.")
        setupparameters["username"] = input("Please enter a username: ")
        setupparameters["password"] = input("Please enter a password: ")
        setupparameters["setup_completed"] = True
        with open('assets/systemparams.json', "w") as file:
            json.dump(setupparameters, file, indent=2)
        print("You have completed setup.")
        time.sleep(2)