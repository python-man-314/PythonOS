import time
from datetime import datetime
verbose_yes = False
print("NOTE: This project is under development, expect lots of bugs.")
print("WARNING: This is a live session, data will not be saved. Only minor data will "
"be saved until next boot, such as repeated " 
"settings. We're trying to work on the feature.")
verbose = input("Press v then enter for verbose mode, press any other key then enter to boot normally. Verbose data will be saved... ")
if verbose == "v" or verbose == "V":
    now = datetime.now()
    verbose_yes = True
    str_time_booter = now.strftime("[%Y-%m-%D %H:%M:%S]")
    username1 = "system-SYSTEM"
    password1 = None
    print(f"Last login: {str_time_booter} at \"~/Desktop/PythonOS/exec.sh\", logged in as {username1}")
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
    time.sleep(0.6)
    import numpy as np
    print(f"{str_time_booter} Imported module NUMPY at /usr/bin/python3.14/, using alias np")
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
    print("[OK] Started venv.pip.libraries.python.numpy - NUMPY Library.")
    time.sleep(0.3)
    print("[NAT] Link up, connected to DHCP 192.168.1.1 wlo0")
    time.sleep(0.2)
    print("Initializing PyOS")
    time.sleep(0.5)
else:
    import time
    import webbrowser
    from datetime import datetime
    import numpy as np
    from assets import py_operating_system
    time.sleep(0.8)
print("\n")
version = "1.11"
print(f"PyBoot: version {version}")
print("[1]-Boot into live session [0]-Shut down")
print("Coming soon: Boot from hard disk")
boot = input("Press a number then enter to boot from selected option: ")
if boot == "1":
    from assets.py_operating_system import operating_system
    operating_system() 
    if verbose_yes == True:
        print("Shutting down..")
        now = datetime.now()
        str_time_booter = now.strftime("[%Y-%m-%D %H:%M:%S]")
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
        print("Shutting down..")
        time.sleep(0.8)

elif boot == "0":
    if verbose_yes == True:
        print("Shutting down..")
        now = datetime.now()
        str_time_booter = now.strftime("[%Y-%m-%D %H:%M:%S]")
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
        print("[Unable to ftime to add etch time] Terminated running process com.pyos.pyos with Process ID 1")
        time.sleep(0.3)
    elif verbose_yes == False:
        print("Shutting down..")
        time.sleep(0.8)
else:
    print("Invalid option, rerun to try again.")
    time.sleep(1.5)
