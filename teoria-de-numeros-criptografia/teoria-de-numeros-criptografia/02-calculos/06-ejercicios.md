# ✍️ Ejercicios · Cálculos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS PARA PRACTICAR

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Menú Cálculos](README.md) · [🏠 Inicio](../README.md)

> [!TIP]
> Resuelve a mano, luego **verifica con Python** (`pow(a, -1, n)`, `pow(a, e, n)` o los scripts de [`04-python`](../04-python/README.md)). Haz clic en ▶️ para ver la solución.

---

## 🔁 A. Inverso modular

| # | Ejercicio |
|:-:|:--|
| A1 | $9x \equiv 1 \pmod{23}$ |
| A2 | $5x \equiv 1 \pmod{32}$ |
| A3 | $5x \equiv 1 \pmod{26}$ |
| A4 | $7x \equiv 1 \pmod{26}$ |
| A5 | $6x \equiv 1 \pmod 9$ |

<details>
<summary>▶️ Ver soluciones</summary>

| # | Euclides | Resultado | Comprobación |
|:-:|:--|:-:|:--|
| A1 | $23 = 2 \cdot 9 + 5,\ 9 = 1 \cdot 5 + 4,\ 5 = 1 \cdot 4 + 1$ | **18** | $9 \cdot 18 = 162 = 7 \cdot 23 + 1$ |
| A2 | $32 = 6 \cdot 5 + 2,\ 5 = 2 \cdot 2 + 1$ | **13** | $5 \cdot 13 = 65 = 2 \cdot 32 + 1$ |
| A3 | $26 = 5 \cdot 5 + 1$ → $1 = 26 - 5 \cdot 5$ | **21** | $5 \cdot 21 = 105 = 4 \cdot 26 + 1$ |
| A4 | $26 = 3 \cdot 7 + 5,\ 7 = 1 \cdot 5 + 2,\ 5 = 2 \cdot 2 + 1$ | **15** | $7 \cdot 15 = 105 = 4 \cdot 26 + 1$ |
| A5 | $\gcd(6, 9) = 3$ | **No existe** ❌ | |

</details>

---

## 📐 B. Congruencias lineales

| # | Ejercicio |
|:-:|:--|
| B1 | $3x \equiv 1 \pmod 3$ |
| B2 | $6x \equiv 5 \pmod 9$ |
| B3 | $4x \equiv 6 \pmod{10}$ |

<details>
<summary>▶️ Ver soluciones</summary>

- **B1:** $\gcd(3,3) = 3 \nmid 1$ → **sin solución** ($3x$ siempre es múltiplo de 3).
- **B2:** $\gcd(6,9) = 3 \nmid 5$ → **sin solución**.
- **B3:** $\gcd(4,10) = 2 \mid 6$ → $2x \equiv 3 \pmod 5$ → $x \equiv 4 \pmod 5$ → $\boxed{x \in \{4, 9\}} \pmod{10}$.

</details>

---

## 🧩 C. Sistemas de congruencias

**C1.**
$$
\begin{cases}
7x \equiv 5 \pmod{11} \\
4x \equiv 3 \pmod 9
\end{cases}
$$

**C2.**
$$
\begin{cases}
5x \equiv 3 \pmod 7 \\
3x \equiv 2 \pmod 5 \\
4x \equiv 1 \pmod 9
\end{cases}
$$

<details>
<summary>▶️ Ver soluciones</summary>

**C1:** $x \equiv 7 \pmod{11}$, $x \equiv 3 \pmod 9$ → $\boxed{x \equiv 84 \pmod{99}}$

**C2:** despejando cada una:

| Congruencia | Inverso | Resultado |
|:--|:--|:--|
| $5x \equiv 3 \pmod 7$ | $5^{-1} \equiv 3$ | $x \equiv 9 \equiv 2 \pmod 7$ |
| $3x \equiv 2 \pmod 5$ | $3^{-1} \equiv 2$ | $x \equiv 4 \pmod 5$ |
| $4x \equiv 1 \pmod 9$ | $4^{-1} \equiv 7$ | $x \equiv 7 \pmod 9$ |

$N = 7 \cdot 5 \cdot 9 = 315$ → $\boxed{x \equiv 79 \pmod{315}}$

✅ $5 \cdot 79 = 395 \equiv 3 \pmod 7$ · $3 \cdot 79 = 237 \equiv 2 \pmod 5$ · $4 \cdot 79 = 316 \equiv 1 \pmod 9$

</details>

---

## ⚡ D. Potencias modulares

| # | Ejercicio |
|:-:|:--|
| D1 | $7^{23} \bmod 13$ |
| D2 | $3^{100} \bmod 7$ |
| D3 | $3^{200} \bmod 13$ |
| D4 | $2^{2026} \bmod 17$ |

<details>
<summary>▶️ Ver soluciones</summary>

- **D1:** $7^{23} = 7^{12} \cdot 7^8 \cdot 7^2 \cdot 7 \equiv 1 \cdot 3 \cdot 10 \cdot 7 = 210 \equiv \mathbf{2}$
- **D2:** $\varphi(7) = 6$, $100 \bmod 6 = 4$ → $3^4 = 81 \equiv \mathbf{4}$
- **D3:** $\varphi(13) = 12$, $200 \bmod 12 = 8$ → $3^8$. Como $3^3 = 27 \equiv 1$, $3^8 = 3^6 \cdot 3^2 \equiv 9$ → **9**
- **D4:** $\varphi(17) = 16$, $2026 \bmod 16 = 10$ → $2^{10} = 1024 = 60 \cdot 17 + 4$ → **4**

</details>

---

## 🔤 E. Cifrado afín (programación)

Implementa el cifrado afín:

$$
c_i = (a \cdot m_i + b) \bmod n \qquad\qquad m_i = a^{-1}(c_i - b) \bmod n
$$

con $\gcd(a, n) = 1$. Cifra `TEORIA DE NUMEROS` con $a = 5$, $b = 3$ y el alfabeto español de 27 letras (con Ñ).

<details>
<summary>▶️ Ver solución</summary>

$5^{-1} \bmod 27 = 11$. Resultado: `VWXMPD RW ÑAJWMXQ`

Código completo: [`04-python/cifrado_afin.py`](../04-python/cifrado_afin.py)

</details>

---

[⬅️ Menú Cálculos](README.md) · [Siguiente sección: 🔐 RSA ➡️](../03-rsa/README.md)
