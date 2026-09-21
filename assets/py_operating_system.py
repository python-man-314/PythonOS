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
    username1 = "system-SYSTEM"
    password1 = None
    print(f"Welcome, {username1}!")
    help_prompt = "Commands: username, newtab, calc, time, exit, help, help-advanced. \nType help-advanced for more info."
    print(help_prompt)
    while True:
        main = input("[Integrated]> $ ")
        if main == "newtab":
            from applications import newtab
            newtab.newtab()
        elif main == "username":
            print(username1)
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
            print("ERROR: invalid command")