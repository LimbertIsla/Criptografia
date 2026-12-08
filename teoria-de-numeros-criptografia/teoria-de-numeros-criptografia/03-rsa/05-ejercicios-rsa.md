# ✍️ Ejercicios de RSA

[⬅️ Menú RSA](README.md) · [🏠 Inicio](../README.md)

> [!TIP]
> Haz los cálculos a mano y verifica con `python 04-python/rsa/rsa_didactico.py p q e M`. Haz clic en ▶️ para ver la solución.

---

### 🟢 R1 · Claves básicas

Con $p = 5$, $q = 11$ y $e = 3$:
a) Calcula $n$, $\varphi(n)$ y $d$.  b) Cifra $M = 9$.  c) Descifra el resultado.

<details>
<summary>▶️ Ver solución</summary>

- $n = 55$, $\varphi(n) = 4 \cdot 10 = 40$, $\gcd(3, 40) = 1$ ✔
- $40 = 13 \cdot 3 + 1$ → $1 = 40 - 13 \cdot 3$ → $d = -13 \equiv \mathbf{27} \pmod{40}$ ✅ ($3 \cdot 27 = 81 = 2 \cdot 40 + 1$)
- $C = 9^3 \bmod 55 = 729 \bmod 55 = \mathbf{14}$
- $M = 14^{27} \bmod 55 = \mathbf{9}$ ✅

</details>

---

### 🟢 R2 · ¿Qué e sirven?

Si $\varphi(n) = 160$, ¿cuáles de estos valores son válidos como $e$?
$\{3, 5, 7, 9, 11, 13, 15, 17\}$

<details>
<summary>▶️ Ver solución</summary>

$160 = 2^5 \cdot 5$ → $e$ no puede ser múltiplo de 2 ni de 5.

✅ Válidos: **3, 7, 9, 11, 13, 17** · ❌ No válidos: **5, 15**

</details>

---

### 🟡 R3 · El ejemplo clásico

Con $p = 61$, $q = 53$ y $e = 17$, calcula $d$ y cifra $M = 65$.

<details>
<summary>▶️ Ver solución</summary>

- $n = 3233$, $\varphi(n) = 60 \cdot 52 = 3120$
- $d = 17^{-1} \bmod 3120 = \mathbf{2753}$ ($17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$)
- $C = 65^{17} \bmod 3233 = \mathbf{2790}$
- Comprobación: $2790^{2753} \bmod 3233 = 65$ ✅

</details>

---

### 🟡 R4 · Descifrado con TCR

Con la clave del [ejemplo de clase](02-ejemplo-paso-a-paso.md) ($p = 11$, $q = 17$, $d = 23$), descifra $C = 147$ usando el Teorema Chino del Resto.

<details>
<summary>▶️ Ver solución</summary>

$d_p = 3$, $d_q = 7$ → $m_p = 4^3 \bmod 11 = 9$, $m_q = 11^7 \bmod 17 = 3$
TCR: $M \equiv 9 \pmod{11}$, $M \equiv 3 \pmod{17}$ → $\mathbf{M = 20}$ ✅

Desarrollo completo en [RSA con TCR](04-rsa-con-tcr.md).

</details>

---

### 🔴 R5 · ¡Rompe la clave! 🕵️

Interceptas la clave pública $(e, n) = (7, 143)$ y el mensaje cifrado $C = 81$. Recupera $M$.

<details>
<summary>▶️ Ver pista</summary>

$n$ es pequeño: factorízalo probando primos hasta $\sqrt{143} \approx 12$.

</details>

<details>
<summary>▶️ Ver solución</summary>

1. $143 = 11 \cdot 13$
2. $\varphi(143) = 10 \cdot 12 = 120$
3. $d = 7^{-1} \bmod 120 = \mathbf{103}$ ($7 \cdot 103 = 721 = 6 \cdot 120 + 1$)
4. $M = 81^{103} \bmod 143 = \mathbf{42}$ ✅

🔐 **Lección:** toda la seguridad de RSA depende de que $n$ sea imposible de factorizar.

</details>

---

### 🔴 R6 · Cifrar una palabra letra por letra

Con $(e, n) = (7, 187)$ y A = 0, B = 1, …, Z = 25, cifra `HOLA` letra por letra. ¿Qué problemas de seguridad observas?

<details>
<summary>▶️ Ver solución</summary>

| Letra | H | O | L | A |
|:--|:-:|:-:|:-:|:-:|
| $M$ | 7 | 14 | 11 | 0 |
| $C = M^7 \bmod 187$ | **182** | **108** | **88** | **0** |

⚠️ **Problemas:**
1. $M = 0$ (y $M = 1$) se cifran a sí mismos: la **A** queda expuesta.
2. Cifrar letra por letra es una **sustitución monoalfabética**: la misma letra siempre da el mismo número → se rompe con análisis de frecuencias.

Por eso en la práctica se cifra el mensaje completo como **un solo número** con **relleno aleatorio** (OAEP).

</details>

---

### 🔴 R7 · Miller-Rabin a mano

Aplica una ronda de Miller-Rabin a $n = 221$ con las bases $a = 174$ y $a = 137$. ¿Qué concluyes?

<details>
<summary>▶️ Ver solución</summary>

$220 = 2^2 \cdot 55$ → $s = 2$, $d = 55$

- $a = 174$: $x = 174^{55} \bmod 221 = 47$, $47^2 \bmod 221 = 220 = n - 1$ → **pasa** (falso positivo)
- $a = 137$: $x = 188$, $188^2 \bmod 221 = 205$ → **compuesto** ✅

Una sola base puede engañar; por eso se hacen muchas rondas. En efecto, $221 = 13 \cdot 17$.

</details>

---

### 💻 R8 · Proyecto de programación

1. Ejecuta [`rsa_real.py`](../04-python/rsa/rsa_real.py) y genera claves de 2048 bits.
2. Modifícalo para cifrar **tu nombre** y descifrarlo.
3. Compara el tiempo del descifrado normal vs. TCR con claves de 1024, 2048 y 3072 bits. ¿Se mantiene la mejora ≈ 4×?

---

[⬅️ Menú RSA](README.md) · [🐍 Ir al código Python ➡️](../04-python/README.md)
