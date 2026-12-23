def help_advanced():
    print("""
          username: Prints the current user.
          newtab-Opens a new tab in your browser.
          calc-Calculator.
          time-Prints the current time.
          help-advanced-Prints this page again.
          help-What are the commands?
          exit-Shuts down the system.
          """)
def operating_system():
    import json
    import colorama
    import hashlib
    with open("assets/systemparams.json", "r") as file:
        osdata = json.load(file)
    username = osdata["username"]
    password = osdata["password"]
    while True:
        password_input = input("Enter your password. ")
        if password == hashlib.sha256(password_input.encode('utf-8')).hexdigest():
            print("", end="")
            break
        else:
            print(colorama.Fore.RED + "ERROR: invalid password")
    print(colorama.Fore.GREEN + f"Welcome, {username}!")
    help_prompt = "Commands: username, newtab, calc, time, exit, help, settings, help-advanced. \nType help-advanced for more info."
    print(help_prompt)
    while True:
        main = input("[Integrated]> $ ")
        if main == "newtab":
            from applications import newtab
            newtab.newtab()
        elif main == "settings":
            from applications import settings
            settings.settings_app()
        elif main == "username":
            with open("assets/systemparams.json", "r") as file:
                print(json.load(file)["username"])
        elif main == "calc":
            from applications import calc
            calc.calc()
        elif main == "time":
            from applications import time
            time.time()
        elif main == "help":
            print(help_prompt)
        elif main == "exit":
            break
        elif main == "help-advanced":
            help_advanced()
        elif main == "":
            print("", end="")
        else:
            print(colorama.Fore.RED + "ERROR: invalid command")