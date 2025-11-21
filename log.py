import datetime

def registrar_log(msg):
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{agora}] {msg}\n")
