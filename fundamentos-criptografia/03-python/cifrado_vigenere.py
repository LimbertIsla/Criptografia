# ==========================================
#          CIFRADO DE VIGENERE
# ==========================================
# 1. Definir el alfabeto
alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# 2. Solicitar el mensaje y la clave
mensaje = input("Ingrese el mensaje: ").upper()
clave = input("Ingrese la clave: ").upper()
# 3. Obtener el tamaño del alfabeto
n = len(alfabeto)
# 4. Inicializar variables
cifrado = ""
j = 0
# 5. Recorrer cada letra del mensaje
for letra in mensaje:
    # Verificar si pertenece al alfabeto
    if letra in alfabeto:
        # Obtener la posicion de la letra del mensaje
        posicionM = alfabeto.index(letra)
        # Obtener la letra correspondiente de la clave
        letraClave = clave[j % len(clave)]
        # Obtener la posicion de la letra de la clave
        posicionK = alfabeto.index(letraClave)
        # Aplicar la formula de Vigenere
        nuevaPosicion = (posicionM + posicionK) % n
        # Obtener la letra cifrada
        nuevaLetra = alfabeto[nuevaPosicion]
        # Agregar al resultado
        cifrado = cifrado + nuevaLetra
        # Avanzar en la clave
        j = j + 1
    else:
        # Conservar espacios, numeros y signos
        cifrado = cifrado + letra
# 6. Mostrar resultados
print("\n========== RESULTADO ==========")
print("Mensaje original:", mensaje)
print("Clave:", clave)
print("Mensaje cifrado:", cifrado)
