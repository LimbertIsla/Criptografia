import math

class PascalCipher:
    def __init__(self, clave: str):
        self.k_bytes = clave.encode("utf-8")
        n = sum(self.k_bytes) % 20 + 20
        self.fila_pascal = [math.comb(n, i) % 256 for i in range(n + 1)]
    def transformar(self, datos: bytes) -> bytes:
        return bytes(
            b ^ self.fila_pascal[i % len(self.fila_pascal)] ^ self.k_bytes[i % len(self.k_bytes)]
            for i, b in enumerate(datos)
        )
    def cifrar(self, mensaje: str) -> str:
        return self.transformar(mensaje.encode("utf-8")).hex()

    def descifrar(self, cifrado_hex: str) -> str:
        return self.transformar(bytes.fromhex(cifrado_hex)).decode("utf-8")
if __name__ == "__main__":
    mensaje = input("Ingrese el mensaje original: ")
    clave = input("Ingrese la clave: ")

    cipher = PascalCipher(clave)
    cifrado = cipher.cifrar(mensaje)
    descifrado = cipher.descifrar(cifrado)

    print("========================================================")
    print(f"Mensaje Original  : {mensaje}")
    print(f"Mensaje Cifrado   : {cifrado}")
    print(f"Mensaje Descifrado: {descifrado}")
    print("========================================================")