import re

def validar_email(email):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None

correo = input("Ingresa tu correo: ")

if validar_email(correo):
    print(" El correo es válido.")
else:
    print(" El correo no es válido.")
