# ==========================================
#             CIFRADO FERNET
# ==========================================
from cryptography.fernet import Fernet
# 1. Generar una clave secreta
clave = Fernet.generate_key()
# 2. Crear el objeto de cifrado
cifrador = Fernet(clave)
# 3. Solicitar un mensaje
mensaje = input("Ingrese el mensaje: ")
# 4. Convertir el mensaje a bytes
datos = mensaje.encode("utf-8")
# 5. Cifrar el mensaje
token = cifrador.encrypt(datos)
# 6. Mostrar los resultados
print("\n========== RESULTADO ==========")
print("Clave secreta:", clave.decode())
print("Mensaje original:", mensaje)
print("Token Fernet:", token.decode())
