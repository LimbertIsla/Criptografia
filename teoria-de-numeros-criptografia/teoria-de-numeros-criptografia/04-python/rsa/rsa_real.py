"""
🏭 RSA con claves de tamaño real (2048 bits)
============================================
• Genera primos de 1024 bits con Miller-Rabin
• Cifra un texto convertido a número
• Descifra de dos formas: normal y con el Teorema Chino del Resto (TCR)

⚠️  Esto es "RSA de libro de texto" (sin relleno OAEP). En producción
    se usan librerías como `cryptography`, nunca una implementación propia.

Ejecuta:
    python rsa_real.py
"""
import secrets
import time

from miller_rabin import miller_rabin

PRIMOS_PEQUENOS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def generar_primo(bits: int) -> int:
    """1) candidato aleatorio con los 2 bits altos y el bajo en 1
       2) filtro con primos pequeños
       3) Miller-Rabin
       4) repetir hasta encontrar uno"""
    intentos = 0
    while True:
        intentos += 1
        candidato = secrets.randbits(bits) | (3 << (bits - 2)) | 1  # 2 bits altos → n de tamaño exacto
        if any(candidato % p == 0 for p in PRIMOS_PEQUENOS):
            continue
        if miller_rabin(candidato, k=40):
            return candidato, intentos


def generar_claves(bits: int = 2048, e: int = 65537):
    while True:
        p, ip = generar_primo(bits // 2)
        q, iq = generar_primo(bits // 2)
        phi = (p - 1) * (q - 1)
        if p != q and phi % e != 0:
            break
    n = p * q
    d = pow(e, -1, phi)
    print(f"   p: {p.bit_length()} bits ({ip} candidatos)  |  q: {q.bit_length()} bits ({iq} candidatos)")
    print(f"   n: {n.bit_length()} bits  →  {len(str(n))} cifras decimales")
    return {"n": n, "e": e, "d": d, "p": p, "q": q}


def texto_a_numero(texto: str) -> int:
    return int.from_bytes(texto.encode("utf-8"), "big")


def numero_a_texto(m: int) -> str:
    return m.to_bytes((m.bit_length() + 7) // 8, "big").decode("utf-8")


def descifrar_tcr(c: int, k: dict) -> int:
    """Descifrado acelerado:  m_p = c^(d mod p−1) mod p,  m_q = c^(d mod q−1) mod q,
    y se recombinan con el TCR (≈ 4 veces más rápido)."""
    p, q, d = k["p"], k["q"], k["d"]
    mp = pow(c, d % (p - 1), p)
    mq = pow(c, d % (q - 1), q)
    q_inv = pow(q, -1, p)
    h = (q_inv * (mp - mq)) % p
    return mq + h * q


if __name__ == "__main__":
    print("🔑 Generando claves RSA-2048...")
    t = time.perf_counter()
    k = generar_claves()
    print(f"   listo en {time.perf_counter() - t:.2f} s")

    mensaje = "Hola estudiantes de criptografía 🔐"
    m = texto_a_numero(mensaje)
    assert m < k["n"]
    c = pow(m, k["e"], k["n"])
    print(f"\n📨 Mensaje: {mensaje}")
    print(f"   Como número: {str(m)[:40]}...")
    print(f"   Cifrado C  : {str(c)[:40]}...")

    REP = 50
    t = time.perf_counter()
    for _ in range(REP):
        m1 = pow(c, k["d"], k["n"])
    t_normal = time.perf_counter() - t

    t = time.perf_counter()
    for _ in range(REP):
        m2 = descifrar_tcr(c, k)
    t_tcr = time.perf_counter() - t

    print(f"\n🔓 Descifrado normal: {numero_a_texto(m1)}")
    print(f"🔓 Descifrado TCR   : {numero_a_texto(m2)}")
    print(f"\n⏱️  {REP} descifrados → normal {t_normal:.3f} s | TCR {t_tcr:.3f} s "
          f"(≈ {t_normal / t_tcr:.1f}× más rápido)")
