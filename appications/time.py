def time():
    from datetime import datetime
    now = datetime.now()
    str_time = now.strftime("[%d-%m-%Y %H:%M]")
    print(str_time)