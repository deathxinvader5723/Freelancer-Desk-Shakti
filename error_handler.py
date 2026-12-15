from datetime import datetime

def error_handler(e):
    log = open("error_log.txt", 'a')
    log.write(f"{datetime.now()} {e}\n")
    log.flush()
    log.close()
    

