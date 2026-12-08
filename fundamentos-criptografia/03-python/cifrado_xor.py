
# ==========================================
#             CIFRADO XOR
# ==========================================
# 1. Solicitar mensaje y clave
mensaje = input("Ingrese el mensaje: ")
clave = input("Ingrese la clave: ")
# 2. Convertir mensaje y clave a bytes
datos = mensaje.encode("utf-8")
llave = clave.encode("utf-8")
# 3. Crear variable para almacenar el resultado
cifrado = []
# 4. Recorrer cada byte del mensaje
for i in range(len(datos)):
    # Obtener el byte del mensaje
    m = datos[i]
    # Obtener el byte de la clave
    k = llave[i % len(llave)]
    # Aplicar la operacion XOR
    resultado = m ^ k
    # Guardar el resultado
    cifrado.append(resultado)
# 5. Convertir el resultado a hexadecimal
hexadecimal = bytes(cifrado).hex()
# 6. Mostrar el resultado
print("\n========== RESULTADO ==========")
print("Mensaje original:", mensaje)
print("Clave utilizada:", clave)
print("Mensaje cifrado:", hexadecimal)
