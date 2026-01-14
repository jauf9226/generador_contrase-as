import string
import random


longitud = int(input("Ingrese el tamaño de su contraseña: "))

caracteres = string.ascii_letters + string.digits + string.punctuation

contra = "".join(random.choice(caracteres) for i in range(longitud))
print("La contraseña generada es: " + contra)
