# 🎲 Primos: prueba de Fermat y Miller-Rabin

[⬅️ Anterior: Ejemplo paso a paso](02-ejemplo-paso-a-paso.md) · [Menú RSA](README.md) · [Siguiente: RSA con TCR ➡️](04-rsa-con-tcr.md)

---

## 🤔 El problema

RSA necesita primos de **1024 bits** (≈ 309 cifras). No podemos probar divisores uno por uno. Necesitamos un **test rápido**.

---

## 1️⃣ Prueba de Fermat

Por Fermat, si $n$ es primo: $a^{n-1} \equiv 1 \pmod n$ para todo $a$ coprimo con $n$.

| Resultado | Conclusión |
|:--|:--|
| $a^{n-1} \not\equiv 1 \pmod n$ | $n$ es **compuesto con certeza** ✅ |
| $a^{n-1} \equiv 1 \pmod n$ | $n$ es **primo probable**… o un *pseudoprimo* ⚠️ |

> [!WARNING]
> **Números de Carmichael:** $561 = 3 \cdot 11 \cdot 17$ cumple $a^{560} \equiv 1 \pmod{561}$ para **toda** base coprima con 561… y sin embargo es compuesto.
> **Conclusión:** Fermat sirve como filtro rápido, pero **no** como prueba fiable.

---

## 2️⃣ Miller-Rabin

### Preparación

Escribimos $n - 1 = 2^s \cdot d$ con $d$ impar, y elegimos una base aleatoria $a \in [2, n-2]$.

- $s$: cuántas veces se puede dividir $n-1$ entre 2.
- $d$: el número impar que queda.

### Regla

$n$ **pasa la ronda** si:

$$
a^d \equiv 1 \pmod n \qquad \text{o} \qquad a^{2^r \cdot d} \equiv -1 \pmod n \ \text{ para algún } 0 \le r < s
$$

Si no pasa → $a$ es un **testigo**: $n$ es **compuesto con certeza**.

### Una ronda

```mermaid
flowchart TD
    A["n impar, n − 1 = 2^s · d<br>elegir a ∈ [2, n−2]"] --> B["x = a^d mod n"]
    B --> C{"¿x = 1 o x = n − 1?"}
    C -- sí --> P1["✅ Pasa la ronda"]
    C -- no --> D["repetir s − 1 veces:<br>x ← x² mod n"]
    D --> E{"¿aparece x = n − 1?"}
    E -- sí --> P2["✅ Pasa la ronda"]
    E -- no --> X["❌ COMPUESTO"]
    style X fill:#ffebe9,stroke:#cf222e
    style P1 fill:#dafbe1,stroke:#1a7f37
    style P2 fill:#dafbe1,stroke:#1a7f37
```

### 📝 Ejemplo: $n = 97$, $a = 5$

$96 = 2^5 \cdot 3$ → $s = 5$, $d = 3$

| Paso | Cálculo | Valor |
|:--|:--|:-:|
| $x = 5^3 \bmod 97$ | $125 - 97$ | 28 |
| $r = 1$ | $28^2 \bmod 97$ | 8 |
| $r = 2$ | $8^2 \bmod 97$ | 64 |
| $r = 3$ | $64^2 \bmod 97$ | 22 |
| $r = 4$ | $22^2 \bmod 97$ | **96** $= n - 1$ ✅ |

→ 97 **pasa** (y de hecho es primo).

### 📝 Ejemplo: $n = 221 = 13 \cdot 17$

$220 = 2^2 \cdot 55$ → $s = 2$, $d = 55$

| Base | $x = a^{55} \bmod 221$ | $x^2 \bmod 221$ | Resultado |
|:-:|:-:|:-:|:--|
| $a = 174$ | 47 | **220** | ✅ pasa (¡174 es un "mentiroso"!) |
| $a = 137$ | 188 | 205 | ❌ **compuesto** |

> [!TIP]
> Por eso se hacen **varias rondas** con bases distintas. Si $n$ es compuesto, **al menos ¾ de las bases lo detectan**. Con $k$ rondas, la probabilidad de error es $\le (1/4)^k$. Con $k = 40$: menos de $10^{-24}$.
>
> A diferencia de Fermat, **ningún compuesto engaña a todas las bases** (ni siquiera 561).

---

## 🏭 Generación de primos grandes

```mermaid
flowchart LR
    A["1 · Candidato<br>b bits al azar<br>bit alto y bajo = 1"] --> B["2 · Filtro<br>descartar múltiplos<br>de primos pequeños"]
    B --> C["3 · Miller-Rabin<br>k rondas"]
    C -- "compuesto" --> A
    C -- "primo probable" --> D["✅ Primo"]
```

| Dato | Valor |
|:--|:--|
| Densidad de primos de 1024 bits | ≈ 1 de cada 710 (1 de cada 355 impares) |
| Tamaño de cada primo en RSA-2048 | 1024 bits |
| Seguridad de RSA-2048 / RSA-3072 | ≈ 112 / 128 bits |

## 🐍 En Python

```python
import secrets

def miller_rabin(n, k=40):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for _ in range(k):
        a = 2 + secrets.randbelow(n - 3)
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else:
            return False
    return True

miller_rabin(561)          # False
miller_rabin(2**127 - 1)   # True (primo de Mersenne)
```

> [!NOTE]
> Se usa `secrets` y no `random`: para generar claves se exige un generador **criptográficamente seguro**.

👉 [`04-python/rsa/miller_rabin.py`](../04-python/rsa/miller_rabin.py) incluye la ronda explicada paso a paso.

---

[⬅️ Anterior: Ejemplo paso a paso](02-ejemplo-paso-a-paso.md) · [Menú RSA](README.md) · [Siguiente: RSA con TCR ➡️](04-rsa-con-tcr.md)
