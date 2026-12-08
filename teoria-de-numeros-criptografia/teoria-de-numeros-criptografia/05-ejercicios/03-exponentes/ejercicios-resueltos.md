# ✅ Exponentes · Ejercicios resueltos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS RESUELTOS DE EXPONENTES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)

---

## 📌 Recordatorio

<table>
<tr><th>🟦 Teorema de Euler</th><th>🟩 Pequeño Teorema de Fermat</th></tr>
<tr>
<td>

Si $\gcd(a, n) = 1$:
$$a^{\varphi(n)} \equiv 1 \pmod n$$
$n$ puede ser **compuesto**.

</td>
<td>

Si $p$ es **primo** y $p \nmid a$:
$$a^{p-1} \equiv 1 \pmod p$$

</td>
</tr>
</table>

**Función φ:**

$$
\varphi(n) = n\left(1 - \frac{1}{p_1}\right)\left(1 - \frac{1}{p_2}\right)\cdots\left(1 - \frac{1}{p_k}\right) \qquad \text{(}p_i\text{ = primos que dividen a } n\text{)}
$$

| Paso | Qué hacemos |
|:--|:--|
| **1** | Verificar $\gcd(a, n)$ y si $n$ es primo o compuesto. |
| **2** | Calcular $\varphi(n)$ → $a^{\varphi(n)} \equiv 1$. |
| **3** | Tabla de potencias: $a^1, a^2, a^4, a^8, \dots$ (cada una es el **cuadrado** de la anterior). |
| **4** | Descomponer el exponente en sumas y **multiplicar** las potencias. |

> [!WARNING]
> Al descomponer el exponente, las potencias se **multiplican**: $a^{12+8+2+1} = a^{12} \cdot a^8 \cdot a^2 \cdot a^1$. ¡No se suman!

---

## 🔹 Ejercicio 1 · Módulo primo (Fermat)

> Calcular $7^{23} \bmod 13$

**Paso 1: Verificar:** $a = 7$, $n = 13$ **primo**, $\gcd(7, 13) = 1$ ✔

**Paso 2: Calcular φ(13)**

$$
\varphi(13) = 13 - 1 = 12 \qquad \Rightarrow \qquad 7^{12} \equiv 1 \pmod{13}
$$

**Paso 3: Tabla de potencias**

| Potencia | Cálculo | mod 13 |
|:--|:--|:-:|
| $7^1$ | | 7 |
| $7^2$ | $49 = 3 \cdot 13 + 10$ | 10 |
| $7^4$ | $10^2 = 100 = 7 \cdot 13 + 9$ | 9 |
| $7^8$ | $9^2 = 81 = 6 \cdot 13 + 3$ | 3 |

**Paso 4: Descomponer el exponente** usando el 12 que ya sabemos que vale 1:

$$
23 = 12 + 8 + 2 + 1
$$

$$
\begin{aligned}
7^{23} &= 7^{12} \cdot 7^{8} \cdot 7^{2} \cdot 7^{1} \\
&\equiv 1 \cdot 3 \cdot 10 \cdot 7 \pmod{13} \\
&\equiv 210 = 16 \cdot 13 + 2
\end{aligned}
$$

$$
\boxed{7^{23} \equiv 2 \pmod{13}}
$$

---

## 🔹 Ejercicio 2 · Módulo primo con exponente grande

> Calcular $3^{117} \bmod 19$

**Paso 1:** $n = 19$ **primo**, $\gcd(3, 19) = 1$ ✔

**Paso 2:** $\varphi(19) = 18$ → $3^{18} \equiv 1 \pmod{19}$

**Reducimos el exponente** dividiendo entre 18:

$$
117 = 6 \cdot 18 + 9 \qquad \Rightarrow \qquad 3^{117} = (3^{18})^6 \cdot 3^9 \equiv 1^6 \cdot 3^9 = 3^9
$$

**Paso 3: Tabla de potencias**

| Potencia | Cálculo | mod 19 |
|:--|:--|:-:|
| $3^1$ | | 3 |
| $3^2$ | $9$ | 9 |
| $3^4$ | $9^2 = 81 = 4 \cdot 19 + 5$ | 5 |
| $3^8$ | $5^2 = 25 = 1 \cdot 19 + 6$ | 6 |

**Paso 4:** $\ 9 = 8 + 1$

$$
3^9 = 3^8 \cdot 3^1 \equiv 6 \cdot 3 = 18 \pmod{19}
$$

$$
\boxed{3^{117} \equiv 18 \equiv -1 \pmod{19}}
$$

> [!TIP]
> **Lo que aprendimos:** con exponentes grandes, **primero divide el exponente entre φ(n)** y quédate con el residuo. Así nunca trabajas con exponentes mayores que φ(n).

---

## 🔹 Ejercicio 3 · Módulo compuesto (Euler)

> Calcular $11^{345} \bmod 36$

**Paso 1:** 36 **no es primo** → Fermat no sirve. Pero $\gcd(11, 36) = 1$ ✔ → usamos **Euler**.

**Paso 2: Calcular φ(36)** — descomponemos: $36 = 2^2 \cdot 3^2$ (primos distintos: 2 y 3)

$$
\varphi(36) = 36\left(1 - \frac{1}{2}\right)\left(1 - \frac{1}{3}\right) = 36 \cdot \frac{1}{2} \cdot \frac{2}{3} = 12
$$

$$
11^{12} \equiv 1 \pmod{36}
$$

**Reducimos el exponente:**

$$
345 = 28 \cdot 12 + 9 \qquad \Rightarrow \qquad 11^{345} \equiv 11^9 \pmod{36}
$$

**Paso 3: Tabla de potencias**

| Potencia | Cálculo | mod 36 |
|:--|:--|:-:|
| $11^1$ | | 11 |
| $11^2$ | $121 = 3 \cdot 36 + 13$ | 13 |
| $11^4$ | $13^2 = 169 = 4 \cdot 36 + 25$ | 25 |
| $11^8$ | $25^2 = 625 = 17 \cdot 36 + 13$ | 13 |

**Paso 4:** $\ 9 = 8 + 1$

$$
11^9 = 11^8 \cdot 11^1 \equiv 13 \cdot 11 = 143 = 3 \cdot 36 + 35
$$

$$
\boxed{11^{345} \equiv 35 \pmod{36}}
$$

> [!IMPORTANT]
> En la fórmula de φ solo se usan los primos **distintos**: en $36 = 2^2 \cdot 3^2$ se usa $(1 - \frac12)(1 - \frac13)$, **no** se repiten.

---

## 🔹 Ejercicio 4 · Los dos últimos dígitos

> ¿Cuáles son los dos últimos dígitos de $3^{2026}$?

**Idea:** los dos últimos dígitos de un número son su residuo al dividir entre **100** → calcular $3^{2026} \bmod 100$

**Paso 1:** $100 = 2^2 \cdot 5^2$ compuesto; $\gcd(3, 100) = 1$ ✔ → Euler

**Paso 2: Calcular φ(100)**

$$
\varphi(100) = 100\left(1 - \frac{1}{2}\right)\left(1 - \frac{1}{5}\right) = 100 \cdot \frac{1}{2} \cdot \frac{4}{5} = 40
$$

$$
2026 = 50 \cdot 40 + 26 \qquad \Rightarrow \qquad 3^{2026} \equiv 3^{26} \pmod{100}
$$

**Paso 3: Tabla de potencias**

| Potencia | Cálculo | mod 100 |
|:--|:--|:-:|
| $3^1$ | | 3 |
| $3^2$ | | 9 |
| $3^4$ | $81$ | 81 |
| $3^8$ | $81^2 = 6561$ | 61 |
| $3^{16}$ | $61^2 = 3721$ | 21 |

**Paso 4:** $\ 26 = 16 + 8 + 2$

$$
\begin{aligned}
3^{26} &= 3^{16} \cdot 3^{8} \cdot 3^{2} \equiv 21 \cdot 61 \cdot 9 \\
21 \cdot 61 &= 1281 \equiv 81 \\
81 \cdot 9 &= 729 \equiv 29
\end{aligned}
$$

$$
\boxed{3^{2026} \equiv 29 \pmod{100} \ \Rightarrow \ \text{termina en } \ldots 29}
$$

> [!TIP]
> Con módulo 100 reducir es facilísimo: solo te quedas con las **dos últimas cifras**.

---

## 🔹 Ejercicio 5 · El truco del −1

> Calcular $12^{50} \bmod 13$ y $12^{51} \bmod 13$

**Observación:** $12 = 13 - 1$ → $12 \equiv -1 \pmod{13}$

$$
12^{50} \equiv (-1)^{50} = 1 \qquad\qquad 12^{51} \equiv (-1)^{51} = -1 \equiv 12
$$

$$
\boxed{12^{50} \equiv 1 \pmod{13}} \qquad \boxed{12^{51} \equiv 12 \pmod{13}}
$$

| Si el exponente es… | $(-1)^e$ | Resultado |
|:--|:-:|:--|
| **par** | $+1$ | $1$ |
| **impar** | $-1$ | $n - 1$ |

> [!TIP]
> **Lo que aprendimos:** siempre que la base sea "$n - 1$" (o un número pequeño negativo), el cálculo es inmediato. También sirve en la tabla: si alguna potencia da $n - 1$, a partir de ahí todo alterna entre $-1$ y $1$.

---

## 🔹 Ejercicio 6 · Módulo primo, pero NO coprimos

> Calcular $26^{100} \bmod 13$

**Paso 1: Verificar:** $\gcd(26, 13) = 13 \neq 1$ ❌ → **Fermat NO se puede aplicar** (exige $p \nmid a$).

**Reducimos la base:**

$$
26 = 2 \cdot 13 + 0 \quad \Rightarrow \quad 26 \equiv 0 \pmod{13}
$$

$$
26^{100} \equiv 0^{100} = \boxed{0 \pmod{13}}
$$

> [!CAUTION]
> Si aplicamos Fermat sin verificar, diríamos que $26^{12} \equiv 1$… ¡pero $26^{12} \equiv 0$! Por eso el **Paso 1 (verificar el mcd)** nunca se salta.
>
> Si el módulo es primo y no son coprimos, la base es múltiplo del primo → el resultado siempre es **0**.

---

## 🔹 Ejercicio 7 · Módulo compuesto y NO coprimos (dos métodos)

> Calcular $6^{100} \bmod 15$

**Paso 1: Verificar:** $\gcd(6, 15) = 3 \neq 1$ ❌ → **Euler NO se puede aplicar**.

Comprobémoslo: $\varphi(15) = 8$, pero $6^8 \bmod 15 = 6 \neq 1$. El teorema no se cumple.

### 🅰️ Método A: buscar el ciclo

| Potencia | Cálculo | mod 15 |
|:--|:--|:-:|
| $6^1$ | | 6 |
| $6^2$ | $36 = 2 \cdot 15 + 6$ | **6** |
| $6^3$ | $6 \cdot 6 = 36$ | 6 |

¡Se repite! $6^2 \equiv 6$, entonces todas las potencias valen 6:

$$
\boxed{6^{100} \equiv 6 \pmod{15}}
$$

### 🅱️ Método B: separar el módulo y usar el TCR (funciona siempre)

**Separamos** $15 = 3 \cdot 5$ (factores coprimos) y calculamos en cada uno:

<table>
<tr><th>Módulo 3</th><th>Módulo 5</th></tr>
<tr>
<td>

$6 \equiv 0 \pmod 3$

$$6^{100} \equiv 0^{100} = 0 \pmod 3$$

</td>
<td>

$6 \equiv 1 \pmod 5$

$$6^{100} \equiv 1^{100} = 1 \pmod 5$$

</td>
</tr>
</table>

**Unimos con el Teorema Chino del Resto:**

$$
\begin{cases}
x \equiv 0 \pmod 3 \\
x \equiv 1 \pmod 5
\end{cases}
\qquad
\begin{aligned}
x &= 3k \\
3k &\equiv 1 \pmod 5 && (\times 2) \\
6k &\equiv 2 \pmod 5 \\
k &\equiv 2 \pmod 5 \ \Rightarrow \ k = 5t + 2 \\
x &= 3(5t + 2) = 15t + 6
\end{aligned}
$$

$$
\boxed{6^{100} \equiv 6 \pmod{15}} \ ✅
$$

---

## 🔹 Ejercicio 8 · Módulo compuesto y NO coprimos (con TCR)

> Calcular $2^{100} \bmod 12$

**Paso 1: Verificar:** $\gcd(2, 12) = 2 \neq 1$ ❌ → Euler no aplica ($\varphi(12) = 4$, pero $2^4 = 16 \equiv 4 \neq 1$).

**Separamos** $12 = 4 \cdot 3$ (coprimos; ojo: **no** $2 \cdot 6$, porque 2 y 6 no son coprimos).

<table>
<tr><th>Módulo 4</th><th>Módulo 3</th></tr>
<tr>
<td>

$2^2 = 4 \equiv 0 \pmod 4$, así que desde el exponente 2 todo es 0:

$$2^{100} = 2^2 \cdot 2^{98} \equiv 0 \pmod 4$$

</td>
<td>

$\gcd(2, 3) = 1$ ✔ y $2 \equiv -1 \pmod 3$:

$$2^{100} \equiv (-1)^{100} = 1 \pmod 3$$

</td>
</tr>
</table>

**Unimos con el TCR:**

$$
\begin{cases}
x \equiv 0 \pmod 4 \\
x \equiv 1 \pmod 3
\end{cases}
\qquad
\begin{aligned}
x &= 4k \\
4k &\equiv 1 \pmod 3 \\
(3 + 1)k &\equiv 1 \pmod 3 \\
k &\equiv 1 \pmod 3 \ \Rightarrow \ k = 3t + 1 \\
x &= 4(3t + 1) = 12t + 4
\end{aligned}
$$

$$
\boxed{2^{100} \equiv 4 \pmod{12}}
$$

**Comprobación con el ciclo:**

| $e$ | 1 | 2 | 3 | 4 | 5 | 6 | … |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $2^e \bmod 12$ | 2 | 4 | 8 | 4 | 8 | 4 | … |

Desde $e = 2$: exponente **par** → 4, **impar** → 8. Como 100 es par → **4** ✅

> [!TIP]
> **Lo que aprendimos:** cuando no son coprimos, se separa el módulo en factores **coprimos entre sí** (potencias de primos distintos), se resuelve cada parte y se une con el **Teorema Chino del Resto**. ¡Las tres herramientas del capítulo trabajando juntas!

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)
