# 🗝️ Cifrado mediante un sistema de congruencias

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# CIFRADO CON CONGRUENCIAS

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Potencias modulares](04-potencias-modulares.md) · [Menú](README.md) · [Ejercicios ✍️](06-ejercicios.md)

---

Juntamos todo lo anterior en un mini-sistema de cifrado:

```mermaid
flowchart LR
    S["Sistema de<br>congruencias"] -- "TCR" --> K["🔑 Llave k<br>y módulo N"]
    K --> C["Cifrar<br>C ≡ (M + k) mod N"]
    C --> D["Descifrar por partes<br>(mod 11 y mod 9)"]
    D -- "TCR" --> M["Mensaje M"]
    style K fill:#fff8c5,stroke:#9a6700
    style M fill:#2ea44f,color:#fff
```

---

## 1️⃣ Obtener la llave

$$
\begin{cases}
7x \equiv 5 \pmod{11} \\
4x \equiv 3 \pmod 9
\end{cases}
$$

<table>
<tr><th>7x ≡ 5 (mod 11)</th><th>4x ≡ 3 (mod 9)</th></tr>
<tr>
<td>

$$
\begin{aligned}
7x &\equiv 5 \pmod{11} \quad (\times 3)\\
(22 - 1)x &\equiv 15 \pmod{11}\\
x &\equiv -15 \pmod{11}\\
x &\equiv \mathbf{7} \pmod{11}
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
4x &\equiv 3 \pmod 9 \quad (\times 2)\\
(9 - 1)x &\equiv 6 \pmod 9\\
x &\equiv -6 \pmod 9\\
x &\equiv \mathbf{3} \pmod 9
\end{aligned}
$$

</td>
</tr>
</table>

Con el TCR: $\ x \equiv 84 \pmod{99}$, es decir $x = 99p + 84$.

$$
\boxed{\text{Llave } k = 84 \qquad \text{Módulo } N = 99}
$$

## 2️⃣ Tabla de letras

| A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | **20** | 21 | 22 | 23 | 24 | 25 |

## 3️⃣ Cifrar la letra **U** ($M = 20$)

$$
C \equiv (M + k) \bmod N = (20 + 84) \bmod 99 = 104 \bmod 99 = \boxed{5}
$$

## 4️⃣ Descifrar $C = 5$

$M \equiv (C - k) \bmod N$, pero lo hacemos **por partes**, usando la llave reducida en cada módulo ($k \equiv 7 \pmod{11}$ y $k \equiv 3 \pmod 9$):

<table>
<tr><th>Módulo 11</th><th>Módulo 9</th></tr>
<tr>
<td>

$$
\begin{aligned}
M &\equiv (5 - 7) \pmod{11}\\
M &\equiv -2 \pmod{11}\\
M &\equiv \mathbf{9} \pmod{11}
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
M &\equiv (5 - 3) \pmod 9\\
M &\equiv \mathbf{2} \pmod 9
\end{aligned}
$$

</td>
</tr>
</table>

Ahora recombinamos con el **TCR**:

$$
\begin{cases}
M \equiv 9 \pmod{11} \\
M \equiv 2 \pmod 9
\end{cases}
$$

$$
\begin{aligned}
M &= 11k + 9 \\
11k + 9 &\equiv 2 \pmod 9 \\
2k &\equiv 2 - 9 \equiv 2 \pmod 9 \qquad (11 \equiv 2,\ 9 \equiv 0)\\
k &\equiv 1 \pmod 9 \ \Rightarrow \ k = 9l + 1 \\
M &= 11(9l + 1) + 9 = 99l + 20
\end{aligned}
$$

$$
\boxed{M \equiv 20 \pmod{99} \ \Rightarrow \ \text{U}} \ ✅
$$

> [!NOTE]
> Valores como $119, 218, 317, \dots$ también cumplen ambas congruencias, pero todos son $\equiv 20 \pmod{99}$: el TCR garantiza **una única** solución módulo $N$.

> [!TIP]
> **¿Por qué descifrar por partes?** Porque es exactamente la idea que usa **RSA-CRT** para descifrar ~4 veces más rápido: trabajar con módulos pequeños y recombinar. → [RSA con TCR](../03-rsa/04-rsa-con-tcr.md)

## 🐍 En Python

```bash
python 04-python/cifrado_congruencias.py
```

```
🔑 Llave k = 84,  módulo N = 99
Cifrar 'U' (M = 20):  C = (20 + 84) mod 99 = 5
   M ≡ (5 − 7) mod 11 = 9
   M ≡ (5 − 3) mod 9 = 2
   TCR → M = 20 → 'U'  ✅
'CRIPTO' → [86, 2, 92, 0, 4, 98] → 'CRIPTO'
```

---

[⬅️ Anterior: Potencias modulares](04-potencias-modulares.md) · [Menú](README.md) · [Ejercicios ✍️](06-ejercicios.md)
