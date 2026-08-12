def calc():
    print("Calculator")
    import math
    import numpy as np
    integerlimit = np.int32(2147483647)
    digit_userinput_1 = input("Type a number... ")
    digit_userinput_2 = input("Type another number... ")
    try:
        digit1 = float(digit_userinput_1)
        digit2 = float(digit_userinput_2)

    except ValueError:
        print("ERROR: invalid character(s) in input")
        return

    ops = ["+", "-", "*", "/", "^", "square-root"]
    print(f"You may use any of these operations: {ops}")
    ops_choice = input("Type a symbol or keyword... ")
    
    if ops_choice == "+":
        try:
            result = digit1 + digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        print(result)
    
    elif ops_choice == "-":
        try:
            result = digit1 - digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "*":
        try:
            result = digit1 * digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "/":
        if digit2 == 0:
            print("ERROR: Cannot divide by zero")
            return
        try:
            result = digit1 / digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "^":
        try:
            result = digit1 ** digit2
        except OverflowError: 
            print("ERROR: Result too large")
            return
        print(result)
    elif ops_choice == "square-root":
        try:
            result = math.sqrt(digit1)
        except OverflowError:
            print("ERROR: Result too large")
        print("Two numbers detected, using the first.")
        print(result)      
    else: 
        print("Invalid. Rerun \"calc\" to try again.")

def newtab():
    import webbrowser
    webbrowser.open_new_tab(url="google.com")

def help_advanced():
    print("""
          newtab-Opens a new tab in your browser.
          calc-Calculator.
          time-Prints the current time.
          help-advanced-Prints this page again.
          help-What are the commands?
          exit-Shuts down the system.
          """)

def time():
    from datetime import datetime
    now = datetime.now()
    str_time = now.strftime("[%d-%m-%Y %H:%M]")
    print(str_time)

def operating_system():
    username1 = "system-SYSTEM"
    password1 = None
    print(f"Welcome, {username1}!")
    help_prompt = "Commands: newtab, calc, time, exit, help, help-advanced. \nType help-advanced for more info."
    print(help_prompt)
    while True:
        main = input("[Integrated]> $ ")
        if main == "newtab":
            newtab()
        elif main == "calc":
            calc()
        elif main == "time":
            time()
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