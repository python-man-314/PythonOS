import json
import hashlib
import colorama
colorama.init(autoreset=True)
def settings_app():
    with open("assets/systemparams.json", "r") as file:
        settings = json.load(file)
    setting_help_prompt = """
     exit: Exit the application.
     username: Change username.
     password: Change password.
     update: Go to GitHub for update.
     factoryreset: Resets this device.
     searchengine: Change search engine for your browser. Default is Google."""
    print("Type 'help' for more information.")
    while True:
        setting_input = input("[integrated-settings]> $ ")
        if setting_input == "exit":
            with open("assets/systemparams.json", "w") as file:
                json.dump(settings, file, indent=2)
            break
        elif setting_input == "update":
            print("Manually update by downloading the new ZIP file. Follow instructions in migrating-your-data.txt for more info.")
            import webbrowser
            webbrowser.open_new_tab(url="https://github.com/python-man-314/PythonOS")
        elif setting_input == "help":
            print(setting_help_prompt)
        elif setting_input == "username":
            settings["username"] = input("Enter new username: ")
            with open("assets/systemparams.json", "w") as file:
                json.dump(settings, file, indent=2)
        elif setting_input == "password":
            old_password = input("Enter old password: ")
            if hashlib.sha256(old_password.encode('utf-8')).hexdigest() == settings["password"]:
                print(colorama.Fore.GREEN + "Verified old password.")
                settings["password"] = hashlib.sha256(
                    input("Enter new password: ").encode('utf-8')
                ).hexdigest()
            else:
                print(colorama.Fore.RED + "Password does not match.")
        elif setting_input == "factoryreset":
            factoryreset = input(colorama.Fore.RED + "You're sure you want to do this, right? Yes or no? ")
            if factoryreset == "yes" or factoryreset == "Yes" or factoryreset == "y":
                print("Restart to finish factory reset.")
                settings["username"] = None
                settings["password"] = None
                settings["setup_completed"] = False
            else:
                print("Canceled.")
        elif setting_input == "searchengine":
            print(""" 
            [G]: Google
            [Y]: Yahoo
            [B]: Bing
            """)
            search_engine_selection = input("Please select a search engine by typing its "
            "corresponding letter. ")
            if search_engine_selection == "G" or search_engine_selection == "g":
                settings["searchengine"] = "https://google.com"
            elif search_engine_selection == "Y" or search_engine_selection == "y":
                settings["searchengine"] = "https://yahoo.com"
            elif search_engine_selection == "B" or search_engine_selection == "b":
                settings["searchengine"] = "https://bing.com"
            else:
                print("Search engine not recognized.")
        elif setting_input == "":
            print("", end="")
        else:
            print(colorama.Fore.RED + "ERROR: invalid command")