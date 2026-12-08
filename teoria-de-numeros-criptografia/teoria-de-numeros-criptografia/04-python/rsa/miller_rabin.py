"""
🎲 Test de primalidad de Miller-Rabin
=====================================
n − 1 = 2^s · d  (d impar). Para una base aleatoria a:
  • si a^d ≡ 1  o  a^(2^r·d) ≡ −1 (mod n) para algún 0 ≤ r < s → pasa la ronda
  • si no → n es COMPUESTO con certeza

Probabilidad de error con k rondas ≤ (1/4)^k.

Ejecuta:
    python miller_rabin.py
"""
import secrets


def descomponer(n: int) -> tuple[int, int]:
    """Devuelve (s, d) con n − 1 = 2^s · d, d impar."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    return s, d


def miller_rabin(n: int, k: int = 40) -> bool:
    """True → 'probablemente primo';  False → compuesto seguro."""
    if n < 4:
        return n in (2, 3)
    if n % 2 == 0:
        return False
    s, d = descomponer(n)
    for _ in range(k):
        a = 2 + secrets.randbelow(n - 3)   # base en [2, n−2]
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False   # a es un "testigo" de que n es compuesto
    return True


def una_ronda_explicada(n: int, a: int) -> bool:
    """Muestra una sola ronda con una base fija (para la pizarra)."""
    s, d = descomponer(n)
    print(f"\n🔎 n = {n}, base a = {a}")
    print(f"   n − 1 = {n-1} = 2^{s} · {d}")
    x = pow(a, d, n)
    print(f"   x = {a}^{d} mod {n} = {x}")
    if x in (1, n - 1):
        print("   ✅ x = 1 o x = n−1 → pasa la ronda")
        return True
    for r in range(1, s):
        x = pow(x, 2, n)
        print(f"   r = {r}: x² mod {n} = {x}")
        if x == n - 1:
            print("   ✅ apareció n − 1 → pasa la ronda")
            return True
    print("   ❌ nunca apareció n − 1 → COMPUESTO")
    return False


def prueba_fermat(n: int, a: int) -> bool:
    """a^(n−1) ≡ 1 (mod n)?  (falla con los números de Carmichael)."""
    return pow(a, n - 1, n) == 1


if __name__ == "__main__":
    una_ronda_explicada(221, 174)   # 221 = 13·17, pero 174 es "mentiroso"
    una_ronda_explicada(221, 137)   # 137 detecta que es compuesto
    una_ronda_explicada(97, 5)      # 97 es primo

    print("\n🃏 Números de Carmichael: 561 = 3·11·17")
    print("   Fermat con a = 2:", "pasa (¡engaña!)" if prueba_fermat(561, 2) else "falla")
    print("   Miller-Rabin(561):", miller_rabin(561))

    print("\nMiller-Rabin(2**127 − 1):", miller_rabin(2**127 - 1), "(primo de Mersenne)")
    print("Miller-Rabin(2**128 + 1):", miller_rabin(2**128 + 1))
