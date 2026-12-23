def calc():
    print("Calculator")
    import math
    digit_userinput_1 = input("Type a number... ")
    digit_userinput_2 = input("Type another number... ")
    try:
        digit1 = float(digit_userinput_1)
        digit2 = float(digit_userinput_2)

    except ValueError:
        print("ERROR: invalid character(s) in input")
        return

    ops = ["+", "-", "*", "/", "^", "sqrt"]
    print(f"You may use any of these operations: {ops}")
    ops_choice = input("Type a symbol or keyword... ")

    if ops_choice == "+":
        try:
            result = digit1 + digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        if not math.isfinite(result):
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "-":
        try:
            result = digit1 - digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        if not math.isfinite(result):
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "*":
        try:
            result = digit1 * digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        if not math.isfinite(result):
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
        if not math.isfinite(result):
            print("ERROR: Result too large")
            return
        print(result)

    elif ops_choice == "^":
        try:
            result = digit1 ** digit2
        except OverflowError:
            print("ERROR: Result too large")
            return
        if not isinstance(result, complex) and not math.isfinite(result):
            print("ERROR: Result too large")
            return
        print(result)
    elif ops_choice == "sqrt":
        try:
            result = math.sqrt(digit1)
        except ValueError:
            print("ERROR: Cannot take the square root of a negative number")
            return
        except OverflowError:
            print("ERROR: Result too large")
            return
        print("Two numbers detected, using the first.")
        print(result)
    else:
        print("Invalid. Rerun \"calc\" to try again.")