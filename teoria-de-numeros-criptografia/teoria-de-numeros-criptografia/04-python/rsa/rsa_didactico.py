"""
🔐 RSA paso a paso (números pequeños, para aprender)
====================================================
Ejemplo de clase:  p = 11, q = 17, e = 7, M = 20

⚠️  Con números tan pequeños RSA NO es seguro: es solo para
    entender el algoritmo. Ver rsa_real.py para claves de verdad.

Ejecuta:
    python rsa_didactico.py
    python rsa_didactico.py 61 53 17 65      # p q e M personalizados
"""
import sys
from math import gcd


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def es_primo(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def rsa_paso_a_paso(p, q, e, M):
    linea = "─" * 55
    print(linea)
    print("1️⃣  GENERACIÓN DE CLAVES (Alice)")
    print(linea)
    assert es_primo(p) and es_primo(q), "p y q deben ser primos"
    n = p * q
    phi = (p - 1) * (q - 1)
    print(f"   Primos:  p = {p}, q = {q}")
    print(f"   Módulo:  n = p·q = {n}")
    print(f"   φ(n) = (p−1)(q−1) = {p-1}·{q-1} = {phi}")

    print("\n   ¿Qué valores de e sirven? (1 < e < φ(n) y mcd(e, φ(n)) = 1)")
    for cand in range(2, 12):
        ok = gcd(cand, phi) == 1
        print(f"      e = {cand:<3} mcd = {gcd(cand, phi):<3} {'✅ sí' if ok else '❌ no'}")
    if gcd(e, phi) != 1:
        raise ValueError(f"e = {e} no es válido")
    print(f"   → Elegimos e = {e}")

    g, x, _ = egcd(e, phi)
    d = x % phi
    print(f"\n   Clave privada: d ≡ e⁻¹ (mod φ(n))  →  d = {d}")
    print(f"   Comprobación: e·d = {e}·{d} = {e*d} = {e*d // phi}·{phi} + {e*d % phi}  ✔")
    print(f"\n   🔓 Clave pública  (e, n) = ({e}, {n})   ← se comparte")
    print(f"   🔒 Clave privada  (d, n) = ({d}, {n})   ← secreta")

    print("\n" + linea)
    print("2️⃣  CIFRADO (Bob usa la clave pública)")
    print(linea)
    assert 0 <= M < n, "El mensaje debe cumplir 0 ≤ M < n"
    C = pow(M, e, n)
    print(f"   C = M^e mod n = {M}^{e} mod {n} = {C}")

    print("\n" + linea)
    print("3️⃣  DESCIFRADO (Alice usa la clave privada)")
    print(linea)
    M2 = pow(C, d, n)
    print(f"   M = C^d mod n = {C}^{d} mod {n} = {M2}")
    print(f"\n   {'✅ Mensaje recuperado' if M2 == M else '❌ Error'}: M = {M2}")
    return (e, n), (d, n), C


if __name__ == "__main__":
    if len(sys.argv) == 5:
        p, q, e, M = map(int, sys.argv[1:])
    else:
        p, q, e, M = 11, 17, 7, 20
    rsa_paso_a_paso(p, q, e, M)
