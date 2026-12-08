# ==========================================
#     ATAQUE DE DICCIONARIO CONTRA FERNET
# ==========================================
import base64
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
# 1. Configuracion
ITERACIONES = 600_000
TAM_SALT = 16
# 2. Solicitar archivo cifrado
ruta = input("Ingrese el archivo .cifrado: ")
# 3. Leer el archivo
with open(ruta, "rb") as archivo:
    salt = archivo.read(TAM_SALT)
    token = archivo.read()
# 4. Leer el diccionario
with open("claves.txt", "r", encoding="utf-8") as archivo:
    palabras = archivo.read().split()
print("\n========== ATAQUE DE DICCIONARIO ==========")
encontrada = False
# 5. Probar cada contraseña
for password in palabras:
    # Generar clave mediante PBKDF2
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERACIONES
    )
    clave = base64.urlsafe_b64encode(
        kdf.derive(password.encode("utf-8"))
    )
    # Intentar descifrar con Fernet
    try:
        f = Fernet(clave)
        contenido = f.decrypt(token)
        print("\n¡CONTRASEÑA ENCONTRADA!")
        print("Contraseña:", password)
        print("Contenido recuperado:")
        print(contenido.decode("utf-8", errors="replace"))

        encontrada = True
        break
    except InvalidToken:
        print("Contraseña incorrecta:", password)
# 6. Resultado final
if not encontrada:
    print("\nNo se encontro la contraseña en el diccionario.")
