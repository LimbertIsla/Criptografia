# ==========================================
#          CIFRADO CESAR
# ==========================================
# 1. Definir el alfabeto
alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# 2. Solicitar el mensaje y la clave
mensaje = input("Ingrese el mensaje: ").upper()
k = int(input("Ingrese el desplazamiento: "))
# 3. Obtener la cantidad de letras del alfabeto
n = len(alfabeto)
# 4. Variable para guardar el mensaje cifrado
cifrado = ""
# 5. Recorrer cada letra del mensaje
for letra in mensaje:

    # Verificar si la letra pertenece al alfabeto
    if letra in alfabeto:

        # Obtener la posición de la letra
        posicion = alfabeto.index(letra)

        # Aplicar la fórmula del cifrado César
        nueva_posicion = (posicion + k) % n

        # Obtener la letra cifrada
        nueva_letra = alfabeto[nueva_posicion]

        # Agregarla al resultado
        cifrado = cifrado + nueva_letra
    else:
        # Conservar espacios, números y signos
        cifrado = cifrado + letra
# 6. Mostrar el resultado
print("\n========== RESULTADO ==========")
print("Mensaje original:", mensaje)
print("Clave utilizada:", k)
print("Mensaje cifrado:", cifrado)
