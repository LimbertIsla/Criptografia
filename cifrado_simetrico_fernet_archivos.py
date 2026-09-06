from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
import base64
import os
import hashlib

class Cifrado_Fernet_Archivos:
    def __init__(self, archivo, password):
        self.archivo = archivo
        self.password = password
    def getArchivo(self):
        return self.archivo
    def getPassword(self):
        return self.password
    def generarClaveDesdePassword(self,password, salt):
            kdf = PBKDF2HMAC(algorithm=hashes.SHA256(),length=32, salt=salt, iterations=600_000)
            claveGenerada = base64.urlsafe_b64encode(kdf.derive(password.encode("utf-8")))
            return claveGenerada
    def encriptar(self):
         salt = os.urandom(16)
         claveGenerada = self.generarClaveDesdePassword(self.getPassword(),salt)
         f = Fernet(claveGenerada)
         with open(self.getArchivo(),"rb") as archivo:
              contenido = archivo.read()
         token = f.encrypt(contenido)
         with open(self.getArchivo()+".cifrado","wb") as archivo:
              archivo.write(salt)
              archivo.write(token)
         print("Archivo cifrado correctamente")

    def descifrar(self, nombreArchivo):
         with open(nombreArchivo, "rb") as archivo:
              salt = archivo.read(16)
              token = archivo.read()
              claveGenerada = self.generarClaveDesdePassword(self.getPassword(),salt)
              f = Fernet(claveGenerada)
              descifrar = f.decrypt(token)
              archivoFinal = nombreArchivo.replace(".txt.cifrado","_1.txt")
              with open(archivoFinal,"wb") as archivo:
                   archivo.write(descifrar)
              print("Mensaje descifrado correctamente")

    def generarHash(self, archivo):
         with open(archivo,"rb") as archivo:
              contenido = archivo.read()
         hash = hashlib.sha256(contenido).hexdigest()
         print("Hash: "+hash)
         
         
os.system("cls")
password = input("Introduzca el password: ")
objeto = Cifrado_Fernet_Archivos("D:/Universidad/Docencia/2026/02-2026/CRI201/Ejercicios/datos.txt",password)
#objeto.encriptar()
objeto.descifrar("D:/Universidad/Docencia/2026/02-2026/CRI201/Ejercicios/datos.txt.cifrado")
#objeto.generarHash("D:/Universidad/Docencia/2026/02-2026/CRI201/Ejercicios/datos.txt.cifrado")