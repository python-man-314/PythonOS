def newtab():
    import webbrowser
    import json
    with open("assets/systemparams.json", "r") as file:
        config = json.load(file)
    webbrowser.open_new_tab(url=config["searchengine"])
