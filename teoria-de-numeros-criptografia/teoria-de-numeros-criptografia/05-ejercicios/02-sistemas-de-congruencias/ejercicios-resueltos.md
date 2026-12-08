# ✅ Sistemas de congruencias · Ejercicios resueltos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS RESUELTOS DE SISTEMA DE CONGRUENCIAS

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)

---

## 📌 Recordatorio del método (sustitución)

| Paso | Qué hacemos |
|:--|:--|
| **Verificar** | mcd de cada coeficiente con su módulo y mcd entre módulos. |
| **①** | Despejar $x$ de la primera congruencia → $x = n_1 k + r_1$ |
| **②** | **Reemplazar** en la segunda y despejar $k$ → $k = n_2 l + r_2$ |
| **③** | Reemplazar $k$ en $x$ y repetir con la siguiente congruencia. |
| **Solución** | $x = N t + r$ (solución general) |
| **Pruebas** | Dar un valor a $t$ y comprobar **todas** las congruencias. |

> [!TIP]
> **Truco para despejar:** multiplica por un número que deje el coeficiente **pegado a un múltiplo del módulo** (±1). Ej.: en mod 7, $3 \cdot 5 = 15 = 14 + 1$.

---

## 🔹 Ejercicio 1 · Caso básico

$$
\begin{cases}
x \equiv 2 \pmod 3 \\
x \equiv 3 \pmod 5 \\
x \equiv 2 \pmod 7
\end{cases}
$$

**Verificar:** $\gcd(3, 5) = \gcd(3, 7) = \gcd(5, 7) = 1$ ✔ → Teorema Chino del Resto → solución única mod $3 \cdot 5 \cdot 7 = 105$

**① Primera congruencia**

$$
x \equiv 2 \pmod 3 \quad \Rightarrow \quad \boxed{x = 3k + 2}
$$

**② Reemplazamos en la segunda**

$$
\begin{aligned}
3k + 2 &\equiv 3 \pmod 5 \\
3k &\equiv 1 \pmod 5 && (\times 2) \\
6k &\equiv 2 \pmod 5 \\
(5 + 1)k &\equiv 2 \pmod 5 \\
k &\equiv 2 \pmod 5 \quad \Rightarrow \quad k = 5l + 2
\end{aligned}
$$

**Reemplazamos $k$:** $\ x = 3(5l + 2) + 2 = 15l + 6 + 2 \ \Rightarrow \ \boxed{x = 15l + 8}$

**③ Reemplazamos en la tercera**

$$
\begin{aligned}
15l + 8 &\equiv 2 \pmod 7 \\
(14 + 1)\,l + (7 + 1) &\equiv 2 \pmod 7 \\
l + 1 &\equiv 2 \pmod 7 \\
l &\equiv 1 \pmod 7 \quad \Rightarrow \quad l = 7t + 1
\end{aligned}
$$

**Solución:**

$$
x = 15(7t + 1) + 8 = 105t + 15 + 8 \quad \Rightarrow \quad \boxed{x = 105t + 23 \ \equiv\ 23 \pmod{105}}
$$

**Pruebas** ($t = 1 \Rightarrow x = 128$)

| Congruencia | Cálculo | ✔ |
|:--|:--|:-:|
| $x \equiv 2 \pmod 3$ | $128 = 42 \cdot 3 + 2$ | ✅ |
| $x \equiv 3 \pmod 5$ | $128 = 25 \cdot 5 + 3$ | ✅ |
| $x \equiv 2 \pmod 7$ | $128 = 18 \cdot 7 + 2$ | ✅ |

---

## 🔹 Ejercicio 2 · Con coeficientes

$$
\begin{cases}
2x \equiv 3 \pmod 5 \\
3x \equiv 4 \pmod 7 \\
5x \equiv 2 \pmod 9
\end{cases}
$$

**Verificar:**

| Coeficiente y módulo | Entre módulos |
|:--|:--|
| $\gcd(2, 5) = 1$ ✔ | $\gcd(5, 7) = 1$ ✔ |
| $\gcd(3, 7) = 1$ ✔ | $\gcd(5, 9) = 1$ ✔ |
| $\gcd(5, 9) = 1$ ✔ | $\gcd(7, 9) = 1$ ✔ |

→ Solución única mod $5 \cdot 7 \cdot 9 = 315$

**① Primera congruencia**

$$
\begin{aligned}
2x &\equiv 3 \pmod 5 && (\times 3) \\
6x &\equiv 9 \pmod 5 \\
(5 + 1)x &\equiv 9 \pmod 5 \\
x &\equiv 9 \equiv 4 \pmod 5 \quad \Rightarrow \quad \boxed{x = 5k + 4}
\end{aligned}
$$

**② Reemplazamos en la segunda**

$$
\begin{aligned}
3(5k + 4) &\equiv 4 \pmod 7 \\
15k + 12 &\equiv 4 \pmod 7 \\
(14 + 1)k + (7 + 5) &\equiv 4 \pmod 7 \\
k + 5 &\equiv 4 \pmod 7 \\
k &\equiv -1 \equiv 6 \pmod 7 \quad \Rightarrow \quad k = 7l + 6
\end{aligned}
$$

**Reemplazamos $k$:** $\ x = 5(7l + 6) + 4 = 35l + 30 + 4 \ \Rightarrow \ \boxed{x = 35l + 34}$

**③ Reemplazamos en la tercera**

$$
\begin{aligned}
5(35l + 34) &\equiv 2 \pmod 9 \\
175l + 170 &\equiv 2 \pmod 9 \\
(171 + 4)\,l + (162 + 8) &\equiv 2 \pmod 9 \\
4l + 8 &\equiv 2 \pmod 9 \\
4l &\equiv -6 \equiv 3 \pmod 9 && (\times 7) \\
28l &\equiv 21 \pmod 9 \\
(27 + 1)\,l &\equiv 21 \pmod 9 \\
l &\equiv 21 \equiv 3 \pmod 9 \quad \Rightarrow \quad l = 9t + 3
\end{aligned}
$$

**Solución:**

$$
x = 35(9t + 3) + 34 = 315t + 105 + 34 \quad \Rightarrow \quad \boxed{x = 315t + 139 \ \equiv\ 139 \pmod{315}}
$$

**Pruebas** ($t = 1 \Rightarrow x = 454$)

| Congruencia | Cálculo | ✔ |
|:--|:--|:-:|
| $2x \equiv 3 \pmod 5$ | $2 \cdot 454 = 908 = 181 \cdot 5 + 3$ | ✅ |
| $3x \equiv 4 \pmod 7$ | $3 \cdot 454 = 1362 = 194 \cdot 7 + 4$ | ✅ |
| $5x \equiv 2 \pmod 9$ | $5 \cdot 454 = 2270 = 252 \cdot 9 + 2$ | ✅ |

> [!TIP]
> **Lo que aprendimos:** para reducir números grandes como $175$ en mod 9, búscale el múltiplo de 9 más cercano por debajo: $171 = 19 \cdot 9$ → $175 \equiv 4$.

---

## 🔹 Ejercicio 3 · Un coeficiente NO es coprimo con su módulo

$$
\begin{cases}
6x \equiv 4 \pmod{10} \\
x \equiv 2 \pmod 3
\end{cases}
$$

**Verificar:** $\gcd(6, 10) = 2 \neq 1$ ⚠️ → 6 no tiene inverso mod 10. Pero $2 \mid 4$ ✔ → la congruencia **sí tiene solución**: hay que **simplificar**.

**① Simplificamos la primera** dividiendo todo (coeficiente, lado derecho y módulo) entre 2:

$$
6x \equiv 4 \pmod{10} \quad \xrightarrow{\ \div 2\ } \quad 3x \equiv 2 \pmod 5
$$

$$
\begin{aligned}
3x &\equiv 2 \pmod 5 && (\times 2) \\
6x &\equiv 4 \pmod 5 \\
(5 + 1)x &\equiv 4 \pmod 5 \\
x &\equiv 4 \pmod 5 \quad \Rightarrow \quad \boxed{x = 5k + 4}
\end{aligned}
$$

Ahora los módulos son 5 y 3 → coprimos ✔

**② Reemplazamos en la segunda**

$$
\begin{aligned}
5k + 4 &\equiv 2 \pmod 3 \\
(3 + 2)k + (3 + 1) &\equiv 2 \pmod 3 \\
2k + 1 &\equiv 2 \pmod 3 \\
2k &\equiv 1 \pmod 3 && (\times 2) \\
4k &\equiv 2 \pmod 3 \\
(3 + 1)k &\equiv 2 \pmod 3 \\
k &\equiv 2 \pmod 3 \quad \Rightarrow \quad k = 3t + 2
\end{aligned}
$$

**Solución:**

$$
x = 5(3t + 2) + 4 = 15t + 14 \quad \Rightarrow \quad \boxed{x \equiv 14 \pmod{15}}
$$

**Pruebas** ($t = 0 \Rightarrow x = 14$)

| Congruencia | Cálculo | ✔ |
|:--|:--|:-:|
| $6x \equiv 4 \pmod{10}$ | $6 \cdot 14 = 84 = 8 \cdot 10 + 4$ | ✅ |
| $x \equiv 2 \pmod 3$ | $14 = 4 \cdot 3 + 2$ | ✅ |

> [!NOTE]
> La solución queda en mod **15** ($5 \cdot 3$) y no en mod 30 ($10 \cdot 3$), porque al simplificar el módulo 10 se convirtió en 5.

---

## 🔹 Ejercicio 4 · Módulos NO coprimos (con solución)

$$
\begin{cases}
x \equiv 3 \pmod 4 \\
x \equiv 5 \pmod 6
\end{cases}
$$

**Verificar:** $\gcd(4, 6) = 2 \neq 1$ ⚠️ → el Teorema Chino del Resto **no se puede aplicar directamente**.

**Criterio de compatibilidad:** con módulos no coprimos, hay solución **solo si** los restos son congruentes módulo el mcd de los módulos:

$$
a_1 \equiv a_2 \pmod{\gcd(n_1, n_2)} \quad\to\quad 3 \equiv 5 \pmod 2 \ ? \quad 3 - 5 = -2 \text{ es múltiplo de } 2 \ ✔
$$

(Ambos restos son impares.) → Hay solución, única módulo $\text{mcm}(4, 6) = 12$.

**① Primera congruencia:** $\ \boxed{x = 4k + 3}$

**② Reemplazamos en la segunda**

$$
\begin{aligned}
4k + 3 &\equiv 5 \pmod 6 \\
4k &\equiv 2 \pmod 6
\end{aligned}
$$

Aquí $\gcd(4, 6) = 2$ y $2 \mid 2$ ✔ → dividimos todo entre 2:

$$
\begin{aligned}
2k &\equiv 1 \pmod 3 && (\times 2) \\
4k &\equiv 2 \pmod 3 \\
(3 + 1)k &\equiv 2 \pmod 3 \\
k &\equiv 2 \pmod 3 \quad \Rightarrow \quad k = 3t + 2
\end{aligned}
$$

**Solución:**

$$
x = 4(3t + 2) + 3 = 12t + 11 \quad \Rightarrow \quad \boxed{x \equiv 11 \pmod{12}}
$$

**Pruebas** ($t = 0 \Rightarrow x = 11$): $\ 11 = 2 \cdot 4 + 3$ ✅ $\quad 11 = 1 \cdot 6 + 5$ ✅

<details>
<summary>💡 Método alternativo: descomponer los módulos</summary>

$x \equiv 5 \pmod 6$ equivale a $x \equiv 1 \pmod 2$ **y** $x \equiv 2 \pmod 3$.

Pero $x \equiv 1 \pmod 2$ ya está incluido en $x \equiv 3 \pmod 4$ (todo número que deja resto 3 al dividir entre 4 es impar). Queda el sistema con módulos coprimos:

$$
\begin{cases} x \equiv 3 \pmod 4 \\ x \equiv 2 \pmod 3 \end{cases} \quad \Rightarrow \quad x \equiv 11 \pmod{12}
$$

</details>

---

## 🔹 Ejercicio 5 · Módulos NO coprimos (SIN solución)

$$
\begin{cases}
x \equiv 1 \pmod 4 \\
x \equiv 2 \pmod 6
\end{cases}
$$

**Verificar:** $\gcd(4, 6) = 2$ ⚠️ → criterio de compatibilidad:

$$
1 \equiv 2 \pmod 2 \ ? \quad 1 - 2 = -1 \text{ NO es múltiplo de } 2 \ ❌
$$

**Si intentamos resolverlo igual:**

$$
\begin{aligned}
x &= 4k + 1 \\
4k + 1 &\equiv 2 \pmod 6 \\
4k &\equiv 1 \pmod 6 \quad \leftarrow \gcd(4, 6) = 2 \text{ no divide a } 1
\end{aligned}
$$

$$
\boxed{\text{❌ El sistema no tiene solución}}
$$

**¿Por qué?** $x \equiv 1 \pmod 4$ obliga a que $x$ sea **impar**, y $x \equiv 2 \pmod 6$ obliga a que sea **par**. ¡Contradicción!

> [!CAUTION]
> **Antes de resolver, revisa la compatibilidad.** Te ahorra hacer todo el procedimiento para llegar a una congruencia imposible.

---

## 🔹 Ejercicio 6 · Tres congruencias con módulos no coprimos

$$
\begin{cases}
x \equiv 2 \pmod 6 \\
x \equiv 8 \pmod{10} \\
x \equiv 5 \pmod 9
\end{cases}
$$

**Verificar compatibilidad por pares:**

| Par | $\gcd$ | ¿Restos congruentes? | |
|:--|:-:|:--|:-:|
| (6, 10) | 2 | $2 \equiv 8 \pmod 2$ → $8 - 2 = 6$ ✔ | ✅ |
| (6, 9) | 3 | $2 \equiv 5 \pmod 3$ → $5 - 2 = 3$ ✔ | ✅ |
| (10, 9) | 1 | coprimos | ✅ |

→ Hay solución, única mod $\text{mcm}(6, 10, 9) = 90$

**① Primera congruencia:** $\ \boxed{x = 6k + 2}$

**② Reemplazamos en la segunda**

$$
\begin{aligned}
6k + 2 &\equiv 8 \pmod{10} \\
6k &\equiv 6 \pmod{10} && (\div 2,\ \gcd(6,10) = 2) \\
3k &\equiv 3 \pmod 5 && (\div 3,\ \text{ya que } \gcd(3,5)=1) \\
k &\equiv 1 \pmod 5 \quad \Rightarrow \quad k = 5l + 1
\end{aligned}
$$

**Reemplazamos $k$:** $\ x = 6(5l + 1) + 2 \ \Rightarrow \ \boxed{x = 30l + 8}$

**③ Reemplazamos en la tercera**

$$
\begin{aligned}
30l + 8 &\equiv 5 \pmod 9 \\
(27 + 3)\,l + 8 &\equiv 5 \pmod 9 \\
3l &\equiv -3 \equiv 6 \pmod 9 && (\div 3,\ \gcd(3, 9) = 3 \mid 6) \\
l &\equiv 2 \pmod 3 \quad \Rightarrow \quad l = 3t + 2
\end{aligned}
$$

**Solución:**

$$
x = 30(3t + 2) + 8 = 90t + 68 \quad \Rightarrow \quad \boxed{x \equiv 68 \pmod{90}}
$$

**Pruebas** ($t = 1 \Rightarrow x = 158$)

| Congruencia | Cálculo | ✔ |
|:--|:--|:-:|
| $x \equiv 2 \pmod 6$ | $158 = 26 \cdot 6 + 2$ | ✅ |
| $x \equiv 8 \pmod{10}$ | $158 = 15 \cdot 10 + 8$ | ✅ |
| $x \equiv 5 \pmod 9$ | $158 = 17 \cdot 9 + 5$ | ✅ |

> [!NOTE]
> Fíjate: al **dividir** una congruencia entre un número que **no es coprimo** con el módulo, el módulo **también** se divide ($3l \equiv 6 \pmod 9 \to l \equiv 2 \pmod 3$).

---

## 🔹 Ejercicio 7 · Una congruencia imposible

$$
\begin{cases}
4x \equiv 3 \pmod 6 \\
x \equiv 1 \pmod 5
\end{cases}
$$

**Verificar:** $\gcd(4, 6) = 2$ y $2 \nmid 3$ ❌

$$
\boxed{\text{❌ La primera congruencia no tiene solución → el sistema tampoco}}
$$

**¿Por qué?** $4x$ siempre es **par** y $6$ es par, así que $4x \bmod 6$ siempre es par (0, 2 o 4). Nunca puede dar 3.

> [!TIP]
> **Lo que aprendimos:** basta con que **una sola** congruencia no tenga solución para que todo el sistema no la tenga. No hace falta revisar las demás.

---

## 🔹 Ejercicio 8 · Problema aplicado: la canasta de huevos 🥚

> Una vendedora no recuerda cuántos huevos tiene. Sabe que si los saca de **2 en 2** sobra 1; de **3 en 3** sobran 2; de **4 en 4** sobran 3; de **5 en 5** sobran 4; de **6 en 6** sobran 5; y de **7 en 7** no sobra ninguno. ¿Cuál es la menor cantidad de huevos?

**Planteamiento:**

$$
\begin{cases}
x \equiv 1 \pmod 2 \\
x \equiv 2 \pmod 3 \\
x \equiv 3 \pmod 4 \\
x \equiv 4 \pmod 5 \\
x \equiv 5 \pmod 6 \\
x \equiv 0 \pmod 7
\end{cases}
$$

**Observación clave:** en las cinco primeras ¡siempre **falta 1** para completar el grupo! Es decir, $x + 1$ es divisible entre 2, 3, 4, 5 y 6:

$$
x \equiv -1 \pmod{\text{mcm}(2, 3, 4, 5, 6)} = -1 \pmod{60}
$$

$$
x \equiv 59 \pmod{60} \quad \Rightarrow \quad \boxed{x = 60k + 59}
$$

**Reemplazamos en la última**

$$
\begin{aligned}
60k + 59 &\equiv 0 \pmod 7 \\
(56 + 4)k + (56 + 3) &\equiv 0 \pmod 7 \\
4k + 3 &\equiv 0 \pmod 7 \\
4k &\equiv -3 \equiv 4 \pmod 7 \\
k &\equiv 1 \pmod 7 \quad \Rightarrow \quad k = 7t + 1
\end{aligned}
$$

**Solución:**

$$
x = 60(7t + 1) + 59 = 420t + 119 \quad \Rightarrow \quad \boxed{\text{La menor cantidad es } 119 \text{ huevos}}
$$

**Pruebas:**

| De … en … | Cálculo | Sobran | ✔ |
|:--|:--|:-:|:-:|
| 2 | $119 = 59 \cdot 2 + 1$ | 1 | ✅ |
| 3 | $119 = 39 \cdot 3 + 2$ | 2 | ✅ |
| 4 | $119 = 29 \cdot 4 + 3$ | 3 | ✅ |
| 5 | $119 = 23 \cdot 5 + 4$ | 4 | ✅ |
| 6 | $119 = 19 \cdot 6 + 5$ | 5 | ✅ |
| 7 | $119 = 17 \cdot 7 + 0$ | 0 | ✅ |

> [!TIP]
> **Lo que aprendimos:** los módulos 2, 3, 4, 5 y 6 **no son coprimos**, pero son compatibles. Buscar un patrón (aquí, "siempre falta 1") simplifica muchísimo el sistema.

---

[⬅️ Volver](README.md) · [Ejercicios propuestos ➡️](ejercicios-propuestos.md)
