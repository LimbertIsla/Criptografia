
# ============================================================
# PROYECTO: TRIPLE DES (3DES) EN PYTHON
# Modos ECB y CBC
# Implementacion directa y por partes
# ============================================================
from Crypto.Cipher import DES
from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import os
# ============================================================
# DATOS GENERALES
# ============================================================
mensaje = b'limbert'
clave1 = b'isla1234'
clave2 = b'fisica12'
clave3 = b'algebra1'
clavesuma = clave1 + clave2 + clave3
mensajerelleno = pad(mensaje, 8)
# ============================================================
# 1. TRIPLE DES - MODO ECB DIRECTO
# ============================================================
def DES3_ECB():
    print("\n========== DES3 ECB DIRECTO ==========")
    print("Longitud del mensaje:", len(mensaje))
    print("Mensaje relleno:", mensajerelleno)
    # CIFRADO
    cifrado = DES3.new(clavesuma, DES3.MODE_ECB)
    mensajecifrado = cifrado.encrypt(mensajerelleno)
    print("Mensaje cifrado ECB:", mensajecifrado.hex())
    # DESCIFRADO
    decifrado = DES3.new(clavesuma, DES3.MODE_ECB)
    mensajedecifrado = unpad(decifrado.decrypt(mensajecifrado), 8)
    print("Mensaje descifrado ECB:", mensajedecifrado.decode())
# ============================================================
# 2. TRIPLE DES - MODO CBC DIRECTO
# ============================================================
def DES3_CBC():
    print("\n========== DES3 CBC DIRECTO ==========")
    print("Longitud del mensaje:", len(mensaje))
    mensajerelleno = pad(mensaje, 8)
    print("Mensaje relleno:", mensajerelleno)
    # VECTOR DE INICIALIZACION
    iv = get_random_bytes(8)
    print("Vector IV:", iv.hex())
    # CIFRADO
    cifrado = DES3.new(clavesuma, DES3.MODE_CBC, iv)
    mensajecifrado = cifrado.encrypt(mensajerelleno)
    print("Mensaje cifrado CBC:", mensajecifrado.hex())
    # DESCIFRADO
    decifrado = DES3.new(clavesuma, DES3.MODE_CBC, iv)
    mensajedecifrado = unpad(decifrado.decrypt(mensajecifrado), 8)
    print("Mensaje descifrado CBC:", mensajedecifrado.decode())
# ============================================================
# 3. TRIPLE DES - ECB POR PARTES (EDE)
# ============================================================
def DES3_ECB_PARTES():
    print("\n========== DES3 ECB POR PARTES ==========")
    print("Longitud del mensaje:", len(mensaje))
    mensajerelleno = pad(mensaje, 8)
    print("Mensaje relleno:", mensajerelleno)
    # PRIMERA ETAPA: CIFRAR CON K1
    cifrado1 = DES.new(clave1, DES.MODE_ECB)
    mensajecifrado1 = cifrado1.encrypt(mensajerelleno)
    print("Cifrado con K1:", mensajecifrado1.hex())
    # SEGUNDA ETAPA: DESCIFRAR CON K2
    decifrado1 = DES.new(clave2, DES.MODE_ECB)
    mensajedecifrado = decifrado1.decrypt(mensajecifrado1)
    print("Descifrado con K2:", mensajedecifrado.hex())
    # TERCERA ETAPA: CIFRAR CON K3
    cifrado2 = DES.new(clave3, DES.MODE_ECB)
    mensajecifrado2 = cifrado2.encrypt(mensajedecifrado)
    print("Cifrado con K3:", mensajecifrado2.hex())
    # ================= DESCIFRADO =================
    # PRIMERA ETAPA: DESCIFRAR CON K3
    decifradoA = DES.new(clave3, DES.MODE_ECB)
    mensajedecifradoA = decifradoA.decrypt(mensajecifrado2)
    # SEGUNDA ETAPA: CIFRAR CON K2
    cifradoB = DES.new(clave2, DES.MODE_ECB)
    mensajecifradoB = cifradoB.encrypt(mensajedecifradoA)
    # TERCERA ETAPA: DESCIFRAR CON K1
    decifradoC = DES.new(clave1, DES.MODE_ECB)
    mensajedecifradoC = unpad(decifradoC.decrypt(mensajecifradoB), 8)
    print("Mensaje descifrado ECB:", mensajedecifradoC.decode())
# ============================================================
# 4. TRIPLE DES - CBC POR PARTES (EDE)
# ============================================================
def DES3_CBC_PARTES():
    print("\n========== DES3 CBC POR PARTES ==========")
    print("Longitud del mensaje:", len(mensaje))
    mensajerelleno = pad(mensaje, 8)
    print("Mensaje relleno:", mensajerelleno)
    # VECTOR DE INICIALIZACION
    iv = get_random_bytes(8)
    print("Vector IV:", iv.hex())
    # PRIMERA ETAPA: CIFRAR CON K1
    cifrado1 = DES.new(clave1, DES.MODE_CBC, iv)
    mensajecifrado1 = cifrado1.encrypt(mensajerelleno)
    print("Cifrado con K1:", mensajecifrado1.hex())
    # SEGUNDA ETAPA: DESCIFRAR CON K2
    decifrado1 = DES.new(clave2, DES.MODE_CBC, iv)
    mensajedecifrado = decifrado1.decrypt(mensajecifrado1)
    print("Descifrado con K2:", mensajedecifrado.hex())
    # TERCERA ETAPA: CIFRAR CON K3
    cifrado2 = DES.new(clave3, DES.MODE_CBC, iv)
    mensajecifrado2 = cifrado2.encrypt(mensajedecifrado)
    print("Cifrado con K3:", mensajecifrado2.hex())
    # ================= DESCIFRADO =================
    # PRIMERA ETAPA: DESCIFRAR CON K3
    decifradoA = DES.new(clave3, DES.MODE_CBC, iv)
    mensajedecifradoA = decifradoA.decrypt(mensajecifrado2)
    # SEGUNDA ETAPA: CIFRAR CON K2
    cifradoB = DES.new(clave2, DES.MODE_CBC, iv)
    mensajecifradoB = cifradoB.encrypt(mensajedecifradoA)
    # TERCERA ETAPA: DESCIFRAR CON K1
    decifradoC = DES.new(clave1, DES.MODE_CBC, iv)
    mensajedecifradoC = unpad(decifradoC.decrypt(mensajecifradoB), 8)
    print("Mensaje descifrado CBC:", mensajedecifradoC.decode())
# ============================================================
# MENU PRINCIPAL
# ============================================================
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    print("====================================")
    print("       PROYECTO TRIPLE DES")
    print("====================================")
    print("1. DES3 ECB directo")
    print("2. DES3 CBC directo")
    print("3. DES3 ECB por partes")
    print("4. DES3 CBC por partes")
    opcion = input("\nSeleccione una opcion: ")
    if opcion == "1":
        DES3_ECB()
    elif opcion == "2":
        DES3_CBC()
    elif opcion == "3":
        DES3_ECB_PARTES()
    elif opcion == "4":
        DES3_CBC_PARTES()
    else:
        print("Opcion no valida")
