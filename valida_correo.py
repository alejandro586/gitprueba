import re

def validar_email(email):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None

print(validar_email("usuario@example.com"))  
print(validar_email("correo-invalido"))      
