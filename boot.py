import time
from datetime import datetime
verbose_yes = False
verbose = input("Press v then enter for verbose mode, press any other key then enter to boot normally. ")
if verbose == "v" or verbose == "V":
    now = datetime.now()
    verbose_yes = True
    str_time_booter = now.strftime("[%Y-%m-%d %H:%M:%S]")
    print("Initializing core services")
    import json
    import colorama
    colorama.init(autoreset=True)
    print("Preparing files and settings.")
    with open("assets/systemparams.json", "r") as file:
        bootparams = json.load(file)
    print(f"{str_time_booter} begin IMPORT")
    import math
    print(f"{str_time_booter} Imported module MATH at /usr/bin/python3.14")
    import time
    print(f"{str_time_booter} Imported module TIME at /usr/bin/python3.14/")
    time.sleep(0.2)
    import webbrowser
    print(f"{str_time_booter} Imported module WEBBROWSER at /usr/bin/python3.14/")
    time.sleep(0.2)
    from datetime import datetime
    print(f"{str_time_booter} Imported module DATETIME at /usr/bin/python3.14/ and Imported subModule DATETIME at /usr/bin/python3.14/datetime.py")
    time.sleep(0.2)
    from assets import py_operating_system
    print(f"{str_time_booter} Imported package PyOS at ~/Desktop/PythonOS/assets/")
    print("Import complete")
    print("[OK] Started venv.python.math - Python Math Library.")
    time.sleep(0.2)
    print("[OK] Started venv.python.time - Python Delay Library.")
    time.sleep(0.1)
    print("[OK] Started venv.python.webbrowser - Python Browser and Tabs Manager Library.")
    time.sleep(0.1)
    print("[OK] Started venv.python.datetime.datetime - Python Time Manager Library.")
    time.sleep(0.3)
    print("[NAT] Link up, connected to DHCP 192.168.1.1 wlo0")
    time.sleep(0.2)
    print(colorama.Fore.GREEN + "Initializing PyOS")
    time.sleep(0.5)
else:
    import time
    import json
    with open("assets/systemparams.json", "r") as file:
        bootparams = json.load(file)
    import webbrowser
    from datetime import datetime
    import colorama
    colorama.init(autoreset=True)
    import numpy as np
    from assets import py_operating_system
    time.sleep(0.8)
print("\n")
version = bootparams["systemversion"]
print(f"PyBoot: version {version}")
print("[1]-Boot [0]-Shut down")
boot = input("Press a number then enter to boot from selected option: ")
if boot == "1":
    from assets.py_operating_system import operating_system
    from assets.systemsetup import outofboxsetup
    outofboxsetup()
    operating_system()
    with open("assets/systemparams.json", "r") as file:
        bootparams = json.load(file)
    if verbose_yes == True:
        print("Saving files and settings")
        with open("assets/systemparams.json", "w") as file:
            json.dump(bootparams, file, indent=2)
        print("Shutting down..")
        now = datetime.now()
        str_time_booter = now.strftime("[%Y-%m-%d %H:%M:%S]")
        print("[NAT] Link down")
        print("Stopping 5 services")
        time.sleep(3)
        print(f"{str_time_booter} Terminated running process WEBBROWSER with Process ID 13")
        time.sleep(0.2)
        print(f"{str_time_booter} Terminated running process DATETIME with Process ID 12")
        time.sleep(0.2)
        print("[Unable to fetch time] Terminated running process TIME with Process ID 11")
        print("[Unable to fetch time] Terminated running process com.pyos.boot.recovery with Process ID 9")
        print("[Unable to fetch time] Terminated running process com.pyos.boot.pyboot with Process ID 2")
        print("[Unable to fetch time] Terminated running process com.pyos.pyos with Process ID 1")
        time.sleep(0.3)
    elif verbose_yes == False:
        with open("assets/systemparams.json", "w") as file:
            json.dump(bootparams, file, indent=2)
        print("Shutting down..")
        time.sleep(0.8)

elif boot == "0":
    if verbose_yes == True:
        print("Shutting down..")
        now = datetime.now()
        str_time_booter = now.strftime("[%Y-%m-%d %H:%M:%S]")
        print("[NAT] Link down")
        print("Stopping 5 services")
        time.sleep(3)
        print(f"{str_time_booter} Terminated running process WEBBROWSER with Process ID 13")
        time.sleep(0.2)
        print(f"{str_time_booter} Terminated running process DATETIME with Process ID 12")
        time.sleep(0.2)
        print("[Unable to fetch time] Terminated running process TIME with Process ID 11")
        print("[Unable to fetch time] Terminated running process com.pyos.boot.recovery with Process ID 9")
        print("[Unable to fetch time] Terminated running process com.pyos.boot.pyboot with Process ID 2")
        print("[Unable to fetch time] Terminated running process com.pyos.pyos with Process ID 1")
        time.sleep(0.3)
        with open("assets/systemparams.json", "w") as file:
            json.dump(bootparams, file, indent=2)
    elif verbose_yes == False:
        with open("assets/systemparams.json", "w") as file:
            json.dump(bootparams, file, indent=2)
        print("Shutting down..")
        time.sleep(0.8)
else:
    print("Invalid option, rerun to try again.")
    with open("assets/systemparams.json", "w") as file:
        json.dump(bootparams, file, indent=2)
    time.sleep(1.5)