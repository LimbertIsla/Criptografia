"""
🧪 Generador de ejercicios de codificación y XOR
================================================
Autor: Limbert M. Isla · Ciberseguridad

Genera los datos de los 10 ejercicios propuestos a partir de las banderas.
👉 Autor: cambia las banderas (o la SEMILLA) y vuelve a ejecutar para
   obtener una práctica nueva con sus respuestas.

Ejecuta:
    python generar_ejercicios.py
"""
import base64
import random

SEMILLA = 2026            # misma semilla → mismos ejercicios (reproducible)
rng = random.Random(SEMILLA)
# ⚠️ random.Random sirve para generar ejercicios. Para claves REALES usa: secrets.token_bytes(n)

BANDERAS = {
    1: "crypto{tres_listas_un_secreto}",
    2: "crypto{bloques_al_reves}",            # longitud múltiplo de 4
    3: "crypto{bits_a_texto}",
    4: "crypto{tres_capas_de_codificacion}",
    5: "crypto{un_entero_gigante}",
    6: "crypto{mascara_en_hex}",
    7: "crypto{indice_por_tres}",
    8: "crypto{tres_claves_encadenadas}",
    9: "crypto{hex_bajo_un_byte}",
    10: "crypto{clave_corta_repetida}",
}
def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))
def azar(n: int) -> bytes:
    return bytes(rng.randrange(256) for _ in range(n))
def generar():
    datos = {}
    # 1 · Tres listas (posición i % 3)
    b = BANDERAS[1].encode()
    datos[1] = {f"lista_{r}": [b[i] for i in range(r, len(b), 3)] for r in range(3)}
    # 2 · Bloques de 4 bytes en orden inverso
    b = BANDERAS[2].encode()
    assert len(b) % 4 == 0
    bloques = [b[i:i + 4] for i in range(0, len(b), 4)]
    datos[2] = {"hex": b"".join(bloques[::-1]).hex()}
    # 3 · Binario
    b = BANDERAS[3].encode()
    datos[3] = {"binario": " ".join(f"{x:08b}" for x in b),
                "base64_esperado": base64.b64encode(b).decode()}
    # 4 · Tres capas: Base64 → hex → Base64
    b = BANDERAS[4].encode()
    c1 = base64.b64encode(b)
    c2 = c1.hex().encode()
    c3 = base64.b64encode(c2)
    datos[4] = {"publicado": c3.decode(), "capa_hex": c2.decode(), "capa_b64": c1.decode()}
    # 5 · Un solo entero
    b = BANDERAS[5].encode()
    datos[5] = {"entero": int.from_bytes(b, "big"), "hex": b.hex()}
    # 6 · Cifrado en Base64, máscara en hexadecimal
    b = BANDERAS[6].encode()
    m = azar(len(b))
    datos[6] = {"cifrado_b64": base64.b64encode(xor(b, m)).decode(), "mascara_hex": m.hex()}
    # 7 · Cada byte XOR (3·i mod 256)
    b = BANDERAS[7].encode()
    datos[7] = {"hex": bytes(x ^ (3 * i % 256) for i, x in enumerate(b)).hex()}
    # 8 · Cadena de tres claves
    b = BANDERAS[8].encode()
    k1, k2, k3 = azar(len(b)), azar(len(b)), azar(len(b))
    datos[8] = {"K1^K2": xor(k1, k2).hex(), "K2^K3": xor(k2, k3).hex(),
                "K3": k3.hex(), "BANDERA^K1": xor(b, k1).hex()}
    # 9 · Hex de la bandera XOR un byte, publicado en Base64
    b = BANDERAS[9].encode()
    byte = rng.randrange(1, 256)
    capa = b.hex().encode()
    datos[9] = {"b64": base64.b64encode(bytes(x ^ byte for x in capa)).decode(), "byte": byte}
    # 10 · Clave repetida de 5 bytes, publicado en Base64
    b = BANDERAS[10].encode()
    k = azar(5)
    c = bytes(x ^ k[i % len(k)] for i, x in enumerate(b))
    datos[10] = {"b64": base64.b64encode(c).decode(), "clave_hex": k.hex()}
    return datos
if __name__ == "__main__":
    for n, d in generar().items():
        print(f"\n── Ejercicio {n}  →  {BANDERAS[n]}")
        for k, v in d.items():
            print(f"   {k} = {v}")
