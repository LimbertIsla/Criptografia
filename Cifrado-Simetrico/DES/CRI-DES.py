# ============================================================
# TEMA: ALGORITMO DE CIFRADO DES
# MODOS DE OPERACION: ECB Y CBC
# ============================================================
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad,unpad
from Crypto.Random import get_random_bytes
import os
# ============================================================
# DATOS GENERALES
# DES utiliza bloques de 8 bytes y claves de 8 bytes.
# ============================================================

# ============================================================
# 1. CIFRADO Y DESCIFRADO UTILIZANDO EL MODO ECB
# ============================================================
def des_ecb():
     print("\n========== CIFRADO DES - MODO ECB ==========")
     # PASO 1: DEFINIR EL MENSAJE ORIGINAL
     mensaje=b'Hola mundo'
     print("\n1. MENSAJE ORIGINAL")
     print("Mensaje:",mensaje)
     print("Cantidad de bytes:",len(mensaje))
     # PASO 2: APLICAR RELLENO PKCS7
     # DES trabaja con bloques de 8 bytes.
     # Si el mensaje no completa un bloque, se agrega relleno.
     mensajerelleno=pad(mensaje,8)
     print("\n2. APLICAR RELLENO")
     print("Mensaje rellenado:",mensajerelleno)
     print("Cantidad de bytes:",len(mensajerelleno))
     # PASO 3: DEFINIR LA CLAVE
     # La clave debe tener exactamente 8 bytes.
     clave=b'12345678'
     print("\n3. CLAVE DE CIFRADO")
     print("Clave:",clave)
     # PASO 4: REALIZAR EL CIFRADO
     # ECB cifra cada bloque independientemente.
     cifrado=DES.new(clave,DES.MODE_ECB)
     mensajecifrado=cifrado.encrypt(mensajerelleno)
     print("\n4. MENSAJE CIFRADO")
     print("Resultado hexadecimal:",mensajecifrado.hex())
     # PASO 5: REALIZAR EL DESCIFRADO
     decifrado=DES.new(clave,DES.MODE_ECB)
     mensajedecifrado=decifrado.decrypt(mensajecifrado)
     print("\n5. MENSAJE DESCIFRADO CON RELLENO")
     print("Resultado:",mensajedecifrado)
     # PASO 6: ELIMINAR EL RELLENO
     mensajeoriginal=unpad(mensajedecifrado,8)
     print("\n6. RECUPERAR EL MENSAJE ORIGINAL")
     print("Mensaje recuperado:",mensajeoriginal.decode())
# ============================================================
# 2. CIFRADO Y DESCIFRADO UTILIZANDO EL MODO CBC
# ============================================================
def des_cbc():
     print("\n========== CIFRADO DES - MODO CBC ==========")
     # PASO 1: DEFINIR EL MENSAJE ORIGINAL
     mensaje=b'limbert'
     print("\n1. MENSAJE ORIGINAL")
     print("Mensaje:",mensaje)
     print("Cantidad de bytes:",len(mensaje))
     # PASO 2: APLICAR RELLENO PKCS7
     mensajerelleno=pad(mensaje,8)
     print("\n2. APLICAR RELLENO")
     print("Mensaje rellenado:",mensajerelleno)
     print("Cantidad de bytes:",len(mensajerelleno))
     # PASO 3: GENERAR EL VECTOR DE INICIALIZACION
     # CBC necesita un IV aleatorio de 8 bytes.
     iv=get_random_bytes(8)
     print("\n3. VECTOR DE INICIALIZACION")
     print("IV:",iv.hex())
     # PASO 4: DEFINIR LA CLAVE
     clave=b'isla1234'
     print("\n4. CLAVE DE CIFRADO")
     print("Clave:",clave)
     # PASO 5: REALIZAR EL CIFRADO
     # Cada bloque se combina mediante XOR con el bloque anterior.
     # El primer bloque utiliza el vector IV.
     cifrado=DES.new(clave,DES.MODE_CBC,iv)
     mensajecifrado=cifrado.encrypt(mensajerelleno)
     print("\n5. MENSAJE CIFRADO")
     print("Resultado hexadecimal:",mensajecifrado.hex())
     # PASO 6: REALIZAR EL DESCIFRADO
     # Se utiliza la misma clave y el mismo IV.
     decifrado=DES.new(clave,DES.MODE_CBC,iv)
     mensajedecifrado=decifrado.decrypt(mensajecifrado)
     print("\n6. MENSAJE DESCIFRADO CON RELLENO")
     print("Resultado:",mensajedecifrado)
     # PASO 7: ELIMINAR EL RELLENO
     mensajeoriginal=unpad(mensajedecifrado,8)
     print("\n7. RECUPERAR EL MENSAJE ORIGINAL")
     print("Mensaje recuperado:",mensajeoriginal.decode())
# ============================================================
# MENU PRINCIPAL
# ============================================================
if __name__=="__main__":
     os.system('cls' if os.name=='nt' else 'clear')
     print("========================================")
     print("       PRACTICA DE CIFRADO DES")
     print("========================================")
     print("1. CIFRADO DES - MODO ECB")
     print("2. CIFRADO DES - MODO CBC")
     print("========================================")
     opcion=input("Seleccione una opcion: ")
     if opcion=="1":
          des_ecb()
     elif opcion=="2":
          des_cbc()
     else:
          print("Opcion no valida")
