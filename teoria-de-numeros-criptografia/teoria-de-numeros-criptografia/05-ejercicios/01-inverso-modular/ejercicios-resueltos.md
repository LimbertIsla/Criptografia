# ✅ Inverso modular · Ejercicios resueltos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS RESUELTO DE INVERSO MODULAR

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)

---

## 📌 Recordatorio del método

| Paso | Qué hacemos |
|:--|:--|
| **Paso 1** · Cálculo del mcd | Algoritmo de Euclides: dividimos hasta que el residuo sea 0. Si el último residuo distinto de cero es **1**, el inverso existe. |
| **Paso 2** · Cálculo de $x$ | Despejamos los residuos y **reemplazamos hacia atrás** hasta escribir $1 = (\dots)\cdot m + x \cdot a$. |
| **Paso 3** · Ajuste | Si $x$ es negativo, le **sumamos el módulo**. |
| **Paso 4** · Comprobación | Verificamos que $a \cdot x = k \cdot m + 1$. |

---

## 🔹 Ejercicio 1 · Caso básico (el resultado sale negativo)

> Calcular el inverso de $7x \equiv 1 \pmod{26}$

**Paso 1: Cálculo del mcd(7, 26)**

$$
\begin{aligned}
26 &= 3 \cdot 7 + 5 && \text{(despejamos 5)} \\
7 &= 1 \cdot 5 + 2 && \text{(despejamos 2)} \\
5 &= 2 \cdot 2 + 1 && \text{(despejamos 1)} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
$$

El último residuo distinto de cero es **1** → $\gcd(7, 26) = 1$ ✔ El inverso existe.

**Paso 2: Cálculo de $x$**

Partimos de la penúltima división y vamos subiendo:

$$
\begin{aligned}
1 &= 5 - 2 \cdot 2 \\
1 &= 5 - 2 \cdot (7 - 1 \cdot 5) && \text{(reemplazamos 2)} \\
1 &= 5 - 2 \cdot 7 + 2 \cdot 5 = 3 \cdot 5 - 2 \cdot 7 && \text{(agrupamos)} \\
1 &= 3 \cdot (26 - 3 \cdot 7) - 2 \cdot 7 && \text{(reemplazamos 5)} \\
1 &= 3 \cdot 26 - 9 \cdot 7 - 2 \cdot 7 \\
1 &= 3 \cdot 26 - \mathbf{11} \cdot 7
\end{aligned}
$$

El coeficiente que acompaña al 7 es $x = -11$.

**Paso 3: Ajuste** — es negativo, sumamos el módulo:

$$
x = -11 + 26 = \boxed{15}
$$

**Paso 4: Comprobación** ✅ $\ 7 \cdot 15 = 105 = 4 \cdot 26 + 1$

> [!TIP]
> **Lo que aprendimos:** al reemplazar, **nunca multipliques los números**: deja los residuos y el módulo como números "intocables" y solo agrupa sus coeficientes.

---

## 🔹 Ejercicio 2 · El resultado sale positivo directo

> Calcular el inverso de $8x \equiv 1 \pmod{21}$

**Paso 1: Cálculo del mcd(8, 21)**

$$
\begin{aligned}
21 &= 2 \cdot 8 + 5 && \text{(despejamos 5)} \\
8 &= 1 \cdot 5 + 3 && \text{(despejamos 3)} \\
5 &= 1 \cdot 3 + 2 && \text{(despejamos 2)} \\
3 &= 1 \cdot 2 + 1 && \text{(despejamos 1)} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
$$

$\gcd(8, 21) = 1$ ✔

**Paso 2: Cálculo de $x$**

$$
\begin{aligned}
1 &= 3 - 1 \cdot 2 \\
1 &= 3 - (5 - 1 \cdot 3) = 2 \cdot 3 - 5 && \text{(reemplazamos 2)} \\
1 &= 2 \cdot (8 - 1 \cdot 5) - 5 = 2 \cdot 8 - 3 \cdot 5 && \text{(reemplazamos 3)} \\
1 &= 2 \cdot 8 - 3 \cdot (21 - 2 \cdot 8) && \text{(reemplazamos 5)} \\
1 &= 2 \cdot 8 - 3 \cdot 21 + 6 \cdot 8 \\
1 &= \mathbf{8} \cdot 8 - 3 \cdot 21
\end{aligned}
$$

$x = 8$ ya es positivo → $\boxed{x = 8}$ (¡8 es su **propio inverso** módulo 21!)

**Comprobación** ✅ $\ 8 \cdot 8 = 64 = 3 \cdot 21 + 1$

> [!TIP]
> **Lo que aprendimos:** con más divisiones hay más reemplazos, pero el procedimiento es el mismo. Ve con orden: cada línea reemplaza **un solo** residuo.

---

## 🔹 Ejercicio 3 · La base es mayor que el módulo

> Calcular el inverso de $100x \equiv 1 \pmod 7$

**Paso 0: Reducimos la base** (siempre conviene hacerlo primero)

$$
100 = 14 \cdot 7 + 2 \quad \Rightarrow \quad 100 \equiv 2 \pmod 7
$$

El problema se convierte en: $2x \equiv 1 \pmod 7$

**Paso 1: Cálculo del mcd(2, 7)**

$$
\begin{aligned}
7 &= 3 \cdot 2 + 1 && \text{(despejamos 1)} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
$$

**Paso 2: Cálculo de $x$**

$$
1 = 7 - \mathbf{3} \cdot 2 \quad \Rightarrow \quad x = -3
$$

**Paso 3: Ajuste:** $\ x = -3 + 7 = \boxed{4}$

**Comprobación** ✅ con la base **original**: $\ 100 \cdot 4 = 400 = 57 \cdot 7 + 1$

> [!TIP]
> **Lo que aprendimos:** $a$ y $a \bmod m$ tienen el **mismo inverso**. Reducir primero ahorra mucho trabajo.

---

## 🔹 Ejercicio 4 · La base es negativa

> Calcular el inverso de $-5x \equiv 1 \pmod{17}$

**Paso 0: Convertimos la base a positivo** sumando el módulo:

$$
-5 + 17 = 12 \quad \Rightarrow \quad 12x \equiv 1 \pmod{17}
$$

**Paso 1: Cálculo del mcd(12, 17)**

$$
\begin{aligned}
17 &= 1 \cdot 12 + 5 && \text{(despejamos 5)} \\
12 &= 2 \cdot 5 + 2 && \text{(despejamos 2)} \\
5 &= 2 \cdot 2 + 1 && \text{(despejamos 1)} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
$$

**Paso 2: Cálculo de $x$**

$$
\begin{aligned}
1 &= 5 - 2 \cdot 2 \\
1 &= 5 - 2 \cdot (12 - 2 \cdot 5) = 5 \cdot 5 - 2 \cdot 12 && \text{(reemplazamos 2)} \\
1 &= 5 \cdot (17 - 1 \cdot 12) - 2 \cdot 12 && \text{(reemplazamos 5)} \\
1 &= 5 \cdot 17 - \mathbf{7} \cdot 12
\end{aligned}
$$

**Paso 3: Ajuste:** $\ x = -7 + 17 = \boxed{10}$

**Comprobación** ✅ $\ (-5) \cdot 10 = -50$, y $-50 + 3 \cdot 17 = 1$ → $-50 \equiv 1 \pmod{17}$

---

## 🔹 Ejercicio 5 · No son coprimos → el inverso NO existe

> Calcular el inverso de $12x \equiv 1 \pmod{18}$

**Paso 1: Cálculo del mcd(12, 18)**

$$
\begin{aligned}
18 &= 1 \cdot 12 + 6 \\
12 &= 2 \cdot 6 + 0
\end{aligned}
$$

El último residuo distinto de cero es **6** → $\gcd(12, 18) = 6 \neq 1$

$$
\boxed{\text{❌ No existe el inverso de 12 módulo 18}}
$$

**¿Por qué?** $12x$ siempre es múltiplo de 6, y al dividirlo entre 18 (que también es múltiplo de 6) el residuo también es múltiplo de 6. Nunca puede dar 1:

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | … |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $12x \bmod 18$ | 0 | 12 | 6 | 0 | 12 | 6 | 0 | … |

Solo aparecen 0, 6 y 12. ¡El 1 nunca sale!

> [!CAUTION]
> **Siempre verifica el mcd primero.** Si haces Euclides y el último residuo no es 1, **detente**: no hay inverso. En RSA esto significa que el $e$ elegido no sirve.

---

## 🔹 Ejercicio 6 · Módulo primo → Pequeño Teorema de Fermat

> Calcular el inverso de $3x \equiv 1 \pmod{11}$ **usando Fermat**

**Análisis:** 11 es **primo** y $11 \nmid 3$ → se cumple Fermat: $3^{10} \equiv 1 \pmod{11}$

Separamos una potencia: $3^{10} = 3 \cdot 3^9 \equiv 1$, así que:

$$
3^{-1} \equiv 3^{\,p-2} = 3^{9} \pmod{11}
$$

**Tabla de potencias:**

| Potencia | Cálculo | mod 11 |
|:--|:--|:-:|
| $3^1$ | | 3 |
| $3^2$ | $9$ | 9 |
| $3^4$ | $9^2 = 81 = 7 \cdot 11 + 4$ | 4 |
| $3^8$ | $4^2 = 16 = 1 \cdot 11 + 5$ | 5 |

Como $9 = 8 + 1$:

$$
3^9 = 3^8 \cdot 3^1 \equiv 5 \cdot 3 = 15 \equiv \boxed{4} \pmod{11}
$$

**Comprobación** ✅ $\ 3 \cdot 4 = 12 = 1 \cdot 11 + 1$

**Comprobación con Euclides:** $11 = 3 \cdot 3 + 2$, $3 = 1 \cdot 2 + 1$ → $1 = 3 - (11 - 3 \cdot 3) = 4 \cdot 3 - 11$ → $x = 4$ ✔

---

## 🔹 Ejercicio 7 · Módulo compuesto → Teorema de Euler

> Calcular el inverso de $7x \equiv 1 \pmod{40}$ **usando Euler**

**Análisis:** 40 **no es primo**, así que Fermat no sirve. Pero $\gcd(7, 40) = 1$ → se cumple Euler: $7^{\varphi(40)} \equiv 1$

**Calculamos φ(40):** $\ 40 = 2^3 \cdot 5$

$$
\varphi(40) = 40 \left(1 - \frac{1}{2}\right)\left(1 - \frac{1}{5}\right) = 40 \cdot \frac{1}{2} \cdot \frac{4}{5} = 16
$$

Entonces:

$$
7^{-1} \equiv 7^{\,\varphi(40) - 1} = 7^{15} \pmod{40}
$$

**Tabla de potencias:**

| Potencia | Cálculo | mod 40 |
|:--|:--|:-:|
| $7^1$ | | 7 |
| $7^2$ | $49 = 1 \cdot 40 + 9$ | 9 |
| $7^4$ | $9^2 = 81 = 2 \cdot 40 + 1$ | **1** 🎉 |

Como $7^4 \equiv 1$ y $15 = 3 \cdot 4 + 3$:

$$
7^{15} = (7^4)^3 \cdot 7^2 \cdot 7^1 \equiv 1 \cdot 9 \cdot 7 = 63 \equiv \boxed{23} \pmod{40}
$$

**Comprobación** ✅ $\ 7 \cdot 23 = 161 = 4 \cdot 40 + 1$

> [!TIP]
> **Lo que aprendimos:** cuando en la tabla aparece un **1**, aprovéchalo: todo lo que sea múltiplo de ese exponente desaparece.

---

## 🔹 Ejercicio 8 · Clave privada de RSA

> Con $p = 61$, $q = 53$, $e = 17$, calcular $d \equiv e^{-1} \pmod{\varphi(n)}$

$$
\varphi(n) = (61 - 1)(53 - 1) = 60 \cdot 52 = 3120 \qquad \Rightarrow \qquad 17x \equiv 1 \pmod{3120}
$$

**Paso 1: Cálculo del mcd(17, 3120)**

$$
\begin{aligned}
3120 &= 183 \cdot 17 + 9 && \text{(despejamos 9)} \\
17 &= 1 \cdot 9 + 8 && \text{(despejamos 8)} \\
9 &= 1 \cdot 8 + 1 && \text{(despejamos 1)} \\
8 &= 8 \cdot 1 + 0
\end{aligned}
$$

**Paso 2: Cálculo de $x$**

$$
\begin{aligned}
1 &= 9 - 1 \cdot 8 \\
1 &= 9 - (17 - 1 \cdot 9) = 2 \cdot 9 - 17 && \text{(reemplazamos 8)} \\
1 &= 2 \cdot (3120 - 183 \cdot 17) - 17 && \text{(reemplazamos 9)} \\
1 &= 2 \cdot 3120 - 366 \cdot 17 - 1 \cdot 17 \\
1 &= 2 \cdot 3120 - \mathbf{367} \cdot 17
\end{aligned}
$$

**Paso 3: Ajuste:** $\ x = -367 + 3120 = \boxed{d = 2753}$

**Comprobación** ✅ $\ 17 \cdot 2753 = 46801 = 15 \cdot 3120 + 1$

> [!NOTE]
> Aunque los números son grandes, **solo hubo 3 divisiones**. Euclides es rápido incluso con números de 600 cifras: por eso RSA puede calcular $d$ al instante.

---

## 🔹 Ejercicio 9 · Usar el inverso para resolver $ax \equiv b$

> Resolver $9x \equiv 7 \pmod{25}$

**Idea:** multiplicamos ambos lados por $9^{-1}$ para "despejar" $x$.

**Paso 1: Inverso de 9 mod 25**

$$
\begin{aligned}
25 &= 2 \cdot 9 + 7 && \text{(despejamos 7)} \\
9 &= 1 \cdot 7 + 2 && \text{(despejamos 2)} \\
7 &= 3 \cdot 2 + 1 && \text{(despejamos 1)} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
\qquad\qquad
\begin{aligned}
1 &= 7 - 3 \cdot 2 \\
1 &= 7 - 3 \cdot (9 - 1 \cdot 7) = 4 \cdot 7 - 3 \cdot 9 \\
1 &= 4 \cdot (25 - 2 \cdot 9) - 3 \cdot 9 \\
1 &= 4 \cdot 25 - 11 \cdot 9
\end{aligned}
$$

$9^{-1} \equiv -11 + 25 = 14 \pmod{25}$

**Paso 2: Multiplicamos la congruencia por 14**

$$
\begin{aligned}
14 \cdot 9x &\equiv 14 \cdot 7 \pmod{25} \\
1 \cdot x &\equiv 98 \pmod{25} \\
x &\equiv 98 - 3 \cdot 25 = \boxed{23} \pmod{25}
\end{aligned}
$$

**Comprobación** ✅ $\ 9 \cdot 23 = 207 = 8 \cdot 25 + 7$

---

## 🔹 Ejercicio 10 · $ax \equiv b$ cuando $a$ NO tiene inverso

> Resolver $6x \equiv 4 \pmod{10}$

**Análisis:** $\gcd(6, 10) = 2$ → **6 no tiene inverso** módulo 10. Pero eso no significa que no haya solución:

| Si… | Entonces… |
|:--|:--|
| $\gcd(a, n)$ **no divide** a $b$ | ❌ No hay solución |
| $\gcd(a, n) = g$ **divide** a $b$ | ✅ Hay exactamente $g$ soluciones |

Aquí $g = 2$ y $2 \mid 4$ ✔ → hay **2 soluciones**.

**Paso 1: Dividimos todo entre $g = 2$**

$$
6x \equiv 4 \pmod{10} \quad \xrightarrow{\ \div 2\ } \quad 3x \equiv 2 \pmod 5
$$

**Paso 2: Ahora 3 sí tiene inverso módulo 5**

$5 = 1 \cdot 3 + 2$, $\ 3 = 1 \cdot 2 + 1$ → $1 = 3 - (5 - 3) = 2 \cdot 3 - 5$ → $3^{-1} \equiv 2 \pmod 5$

$$
x \equiv 2 \cdot 2 = 4 \pmod 5
$$

**Paso 3: Volvemos a módulo 10** sumando el nuevo módulo (5) hasta completar $g = 2$ soluciones:

$$
x = 4 \qquad x = 4 + 5 = 9 \qquad \Rightarrow \qquad \boxed{x \in \{4,\ 9\} \pmod{10}}
$$

**Comprobación** ✅ $\ 6 \cdot 4 = 24 \equiv 4$ · $\ 6 \cdot 9 = 54 \equiv 4 \pmod{10}$

> [!TIP]
> **Lo que aprendimos:** "no tiene inverso" ≠ "no tiene solución". Si el mcd divide al lado derecho, se **simplifica** y se resuelve.

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)
