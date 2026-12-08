# ============================================================
# TEMA: ALGORITMO DE CIFRADO AES
# MODOS DE OPERACION: ECB Y CBC
# ============================================================
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad
from Crypto.Random import get_random_bytes
import os
# ==================================================
# CONFIGURACION GENERAL
# ==================================================
def seleccionar_clave():
    print('\n========== TAMAÑO DE CLAVE AES ==========')
    print('1. AES-128 (128 bits)')
    print('2. AES-192 (192 bits)')
    print('3. AES-256 (256 bits)')
    opcion=int(input('Seleccione el tamaño de clave: '))
    if opcion==1:
        clave=get_random_bytes(16)
    elif opcion==2:
        clave=get_random_bytes(24)
    elif opcion==3:
        clave=get_random_bytes(32)
    else:
        print('Opcion no valida')
        return None
    return clave
def mostrar_bloques(mensaje):
    print('\n========== DIVISION EN BLOQUES ==========')
    for i in range(0,len(mensaje),16):
        bloque=mensaje[i:i+16]
        print('Bloque',i//16+1,':',bloque)
        print('Hexadecimal:',bloque.hex())
# ==================================================
# 1. AES EN MODO ECB
# ==================================================
def AES_ECB():
    print('\n========== AES MODO ECB ==========')
    mensaje=input('Ingrese el mensaje: ').encode()
    clave=seleccionar_clave()
    if clave is None:
        return
    print('\nClave:',clave.hex())
    print('Longitud de clave:',len(clave),'bytes')
    print('Longitud original:',len(mensaje),'bytes')
    mensajeRelleno=pad(mensaje,16)
    print('\nMensaje con relleno:',mensajeRelleno)
    print('Longitud con relleno:',len(mensajeRelleno),'bytes')
    mostrar_bloques(mensajeRelleno)
    # CIFRADO
    cifrador=AES.new(clave,AES.MODE_ECB)
    mensajeCifrado=cifrador.encrypt(mensajeRelleno)
    print('\n========== CIFRADO ==========')
    print('Mensaje cifrado:',mensajeCifrado.hex())
    print('Longitud cifrada:',len(mensajeCifrado),'bytes')
    # DESCIFRADO
    descifrador=AES.new(clave,AES.MODE_ECB)
    mensajeDescifrado=descifrador.decrypt(mensajeCifrado)
    mensajeFinal=unpad(mensajeDescifrado,16)
    print('\n========== DESCIFRADO ==========')
    print('Mensaje antes de quitar relleno:',mensajeDescifrado)
    print('Mensaje recuperado:',mensajeFinal.decode())
# ==================================================
# 2. AES EN MODO CBC
# ==================================================
def AES_CBC():
    print('\n========== AES MODO CBC ==========')
    mensaje=input('Ingrese el mensaje: ').encode()
    clave=seleccionar_clave()
    if clave is None:
        return
    # CBC requiere un IV de 16 bytes
    iv=get_random_bytes(16)
    print('\nClave:',clave.hex())
    print('Longitud de clave:',len(clave),'bytes')
    print('Vector de inicializacion:',iv.hex())
    mensajeRelleno=pad(mensaje,16)
    print('\nMensaje original:',mensaje)
    print('Mensaje con relleno:',mensajeRelleno)
    mostrar_bloques(mensajeRelleno)
    # CIFRADO
    cifrador=AES.new(clave,AES.MODE_CBC,iv)
    mensajeCifrado=cifrador.encrypt(mensajeRelleno)
    print('\n========== CIFRADO ==========')
    print('Mensaje cifrado:',mensajeCifrado.hex())
    # DESCIFRADO
    descifrador=AES.new(clave,AES.MODE_CBC,iv)
    mensajeDescifrado=descifrador.decrypt(mensajeCifrado)
    mensajeFinal=unpad(mensajeDescifrado,16)
    print('\n========== DESCIFRADO ==========')
    print('Mensaje antes de quitar relleno:',mensajeDescifrado)
    print('Mensaje recuperado:',mensajeFinal.decode())
# ==================================================
# 3. AES ECB POR BLOQUES
# ==================================================
def AES_ECB_PARTES():
    print('\n========== AES ECB POR BLOQUES ==========')
    mensaje=input('Ingrese el mensaje: ').encode()
    clave=seleccionar_clave()
    if clave is None:
        return
    mensajeRelleno=pad(mensaje,16)
    print('\nClave:',clave.hex())
    print('Mensaje con relleno:',mensajeRelleno)
    cifrador=AES.new(clave,AES.MODE_ECB)
    bloquesCifrados=[]
    # CIFRADO DE CADA BLOQUE
    print('\n========== CIFRADO POR BLOQUES ==========')
    for i in range(0,len(mensajeRelleno),16):
        bloque=mensajeRelleno[i:i+16]
        print('\nBloque original:',bloque)
        bloqueCifrado=cifrador.encrypt(bloque)
        bloquesCifrados.append(bloqueCifrado)
        print('Bloque cifrado:',bloqueCifrado.hex())
    mensajeCifrado=b''.join(bloquesCifrados)
    print('\nMensaje cifrado completo:',mensajeCifrado.hex())
    # DESCIFRADO DE CADA BLOQUE
    print('\n========== DESCIFRADO POR BLOQUES ==========')
    descifrador=AES.new(clave,AES.MODE_ECB)
    bloquesDescifrados=[]
    for bloque in bloquesCifrados:
        bloqueDescifrado=descifrador.decrypt(bloque)
        bloquesDescifrados.append(bloqueDescifrado)
        print('\nBloque cifrado:',bloque.hex())
        print('Bloque recuperado:',bloqueDescifrado)
    mensajeDescifrado=b''.join(bloquesDescifrados)
    mensajeFinal=unpad(mensajeDescifrado,16)
    print('\nMensaje recuperado:',mensajeFinal.decode())
# ==================================================
# 4. AES CBC POR BLOQUES
# ==================================================
def AES_CBC_PARTES():
    print('\n========== AES CBC POR BLOQUES ==========')
    mensaje=input('Ingrese el mensaje: ').encode()
    clave=seleccionar_clave()
    if clave is None:
        return
    iv=get_random_bytes(16)
    mensajeRelleno=pad(mensaje,16)
    print('\nClave:',clave.hex())
    print('IV:',iv.hex())
    print('Mensaje con relleno:',mensajeRelleno)
    bloquesCifrados=[]
    bloqueAnterior=iv
    # CIFRADO CBC MANUAL POR BLOQUES
    print('\n========== CIFRADO CBC ==========')
    for i in range(0,len(mensajeRelleno),16):
        bloque=mensajeRelleno[i:i+16]
        print('\nBloque original:',bloque)
        print('Bloque anterior o IV:',bloqueAnterior.hex())
        # XOR entre el bloque original y el anterior
        bloqueXOR=bytes(a^b for a,b in zip(bloque,bloqueAnterior))
        print('Resultado XOR:',bloqueXOR.hex())
        cifrador=AES.new(clave,AES.MODE_ECB)
        bloqueCifrado=cifrador.encrypt(bloqueXOR)
        print('Bloque cifrado:',bloqueCifrado.hex())
        bloquesCifrados.append(bloqueCifrado)
        bloqueAnterior=bloqueCifrado
    mensajeCifrado=b''.join(bloquesCifrados)
    print('\nMensaje cifrado completo:',mensajeCifrado.hex())
    # DESCIFRADO CBC MANUAL POR BLOQUES
    print('\n========== DESCIFRADO CBC ==========')
    bloquesDescifrados=[]
    bloqueAnterior=iv
    for bloque in bloquesCifrados:
        descifrador=AES.new(clave,AES.MODE_ECB)
        bloqueTemporal=descifrador.decrypt(bloque)
        print('\nBloque cifrado:',bloque.hex())
        print('Resultado AES inverso:',bloqueTemporal.hex())
        # XOR con el IV o bloque cifrado anterior
        bloqueDescifrado=bytes(a^b for a,b in zip(bloqueTemporal,bloqueAnterior))
        print('Bloque recuperado:',bloqueDescifrado)
        bloquesDescifrados.append(bloqueDescifrado)
        bloqueAnterior=bloque
    mensajeDescifrado=b''.join(bloquesDescifrados)
    mensajeFinal=unpad(mensajeDescifrado,16)
    print('\nMensaje recuperado:',mensajeFinal.decode())
# ==================================================
# MENU PRINCIPAL
# ==================================================
def menu():
    while True:
        print('\n========================================')
        print('       ALGORITMO DE CIFRADO AES')
        print('========================================')
        print('1. AES ECB')
        print('2. AES CBC')
        print('3. AES ECB POR BLOQUES')
        print('4. AES CBC POR BLOQUES')
        print('5. SALIR')
        opcion=input('\nSeleccione una opcion: ')
        if opcion=='1':
            AES_ECB()
        elif opcion=='2':
            AES_CBC()
        elif opcion=='3':
            AES_ECB_PARTES()
        elif opcion=='4':
            AES_CBC_PARTES()
        elif opcion=='5':
            print('Programa finalizado')
            break
        else:
            print('Opcion incorrecta')
menu()
