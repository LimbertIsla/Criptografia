"""
🧰 Herramientas de codificación: bytes, ASCII, hex, Base64, enteros y XOR
=========================================================================
Autor: Limbert M. Isla · Ciberseguridad

Cada función es corta a propósito: muestra la instrucción de Python
que hace el trabajo. Ejecuta el archivo para ver una demostración.

    python herramientas.py
"""
import base64

# ───────────────────────── texto ↔ bytes ─────────────────────────

def texto_a_bytes(texto: str) -> bytes:
    """'Hola' → b'Hola'   (str → bytes)"""
    return texto.encode("utf-8")


def bytes_a_texto(datos: bytes) -> str:
    """b'Hola' → 'Hola'   (bytes → str)"""
    return datos.decode("utf-8")


# ───────────────────────── carácter ↔ número ─────────────────────

def ordinales(texto: str) -> list[int]:
    """'Hi' → [72, 105]   usa ord()"""
    return [ord(c) for c in texto]


def desde_ordinales(numeros: list[int]) -> str:
    """[72, 105] → 'Hi'   usa chr()"""
    return "".join(chr(n) for n in numeros)


# ───────────────────────── hexadecimal ───────────────────────────

def a_hex(datos: bytes) -> str:
    """b'Hi' → '4869'"""
    return datos.hex()


def desde_hex(cadena: str) -> bytes:
    """'4869' → b'Hi'"""
    return bytes.fromhex(cadena)


# ───────────────────────── Base64 ────────────────────────────────

def a_base64(datos: bytes) -> str:
    """b'Hi' → 'SGk='"""
    return base64.b64encode(datos).decode()


def desde_base64(cadena: str) -> bytes:
    """'SGk=' → b'Hi'   (validate=True rechaza caracteres no Base64)"""
    return base64.b64decode(cadena, validate=True)


# ───────────────────────── binario ───────────────────────────────

def a_binario(datos: bytes) -> str:
    """b'Hi' → '01001000 01101001'"""
    return " ".join(f"{b:08b}" for b in datos)


def desde_binario(cadena: str) -> bytes:
    """'01001000 01101001' → b'Hi'"""
    return bytes(int(grupo, 2) for grupo in cadena.split())


# ───────────────────────── enteros ↔ bytes ───────────────────────

def bytes_a_entero(datos: bytes) -> int:
    """b'Hi' → 0x4869 → 18537   (big-endian: el primer byte es el más significativo)"""
    return int.from_bytes(datos, "big")


def entero_a_bytes(n: int) -> bytes:
    """18537 → b'Hi'   (equivale a long_to_bytes de PyCryptodome)"""
    longitud = (n.bit_length() + 7) // 8
    return n.to_bytes(longitud, "big")


# ───────────────────────── XOR ───────────────────────────────────

def xor_bytes(a: bytes, b: bytes) -> bytes:
    """XOR byte a byte de dos secuencias de igual longitud."""
    if len(a) != len(b):
        raise ValueError("Para XOR byte a byte ambas secuencias deben medir lo mismo")
    return bytes(x ^ y for x, y in zip(a, b))


def xor_un_byte(datos: bytes, clave: int) -> bytes:
    """XOR de todos los bytes con un mismo byte (0-255)."""
    return bytes(b ^ clave for b in datos)


def xor_repetido(datos: bytes, clave: bytes) -> bytes:
    """XOR con una clave corta que se repite: clave[i % len(clave)]."""
    return bytes(b ^ clave[i % len(clave)] for i, b in enumerate(datos))


def es_imprimible(datos: bytes) -> bool:
    """True si todos los bytes son ASCII imprimibles (32-126)."""
    return all(32 <= b <= 126 for b in datos)


# ───────────────────────── demostración ──────────────────────────

if __name__ == "__main__":
    msg = "Hi!"
    b = texto_a_bytes(msg)
    print(f"Texto       : {msg}")
    print(f"Bytes       : {b}")
    print(f"Ordinales   : {ordinales(msg)}")
    print(f"Binario     : {a_binario(b)}")
    print(f"Hexadecimal : {a_hex(b)}")
    print(f"Base64      : {a_base64(b)}")
    print(f"Entero      : {bytes_a_entero(b)}")
    print(f"Ida y vuelta: {entero_a_bytes(bytes_a_entero(b))}")

    clave = b"K"
    c = xor_repetido(b, clave)
    print(f"\nXOR con 'K' : {a_hex(c)}  →  descifrado: {xor_repetido(c, clave)}")
    print("A ⊕ A = 0   :", xor_bytes(b, b))
