import os

def identificar_so():
    sistema = os.name

    if sistema == "nt":
        return "Windows"

    elif sistema == "posix":
        return "Linux/Unix"

    return "Outro sistema"