# 🧩 Sistemas de congruencias · Teorema Chino del Resto

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# SISTEMA DE CONGRUENCIAS

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Congruencias lineales](02-congruencias-lineales.md) · [Menú](README.md) · [Siguiente: Potencias modulares ➡️](04-potencias-modulares.md)

---

## 💡 El teorema

Si $n_1, n_2, \dots, n_k$ son **coprimos dos a dos**, el sistema

$$
\begin{cases}
x \equiv a_1 \pmod{n_1} \\
x \equiv a_2 \pmod{n_2} \\
\quad \vdots \\
x \equiv a_k \pmod{n_k}
\end{cases}
$$

tiene **solución única** módulo $N = n_1 \cdot n_2 \cdots n_k$.

```mermaid
flowchart LR
    A["x ≡ 2 (mod 3)"] --> M["Módulos coprimos<br>N = 3·5·7 = 105"]
    B["x ≡ 3 (mod 5)"] --> M
    C["x ≡ 2 (mod 7)"] --> M
    M --> R["x ≡ 23 (mod 105)"]
    style R fill:#2ea44f,color:#fff
```

Comprobación: $23 = 7 \cdot 3 + 2$, $\ 23 = 4 \cdot 5 + 3$, $\ 23 = 3 \cdot 7 + 2$ ✔

> [!NOTE]
> Si los coeficientes de $x$ no son 1 (por ejemplo $3x \equiv 5$), **primero** se despeja cada congruencia con lo visto en [Congruencias lineales](02-congruencias-lineales.md).

---

## 🛠️ Método 1: sustitución (paso a paso)

### 📝 Ejemplo resuelto

$$
\begin{cases}
3x \equiv 5 \pmod 7 \\
2x \equiv 6 \pmod{11} \\
4x \equiv 6 \pmod{13}
\end{cases}
$$

**✔ Verificamos:** $\gcd(3,7) = \gcd(2,11) = \gcd(4,13) = 1$ y los módulos $7, 11, 13$ son coprimos → el TCR aplica.

#### ① Primera congruencia → expresar $x$

$$
\begin{aligned}
3x &\equiv 5 \pmod 7 \qquad (\times 5) \\
15x &\equiv 25 \pmod 7 \\
(14 + 1)x &\equiv 25 \pmod 7 \\
x &\equiv 4 \pmod 7 \quad \Rightarrow \quad \boxed{x = 7k + 4}
\end{aligned}
$$

#### ② Sustituir en la segunda → hallar $k$

$$
\begin{aligned}
2(7k + 4) &\equiv 6 \pmod{11} \\
14k + 8 &\equiv 6 \pmod{11} \\
3k &\equiv -2 \equiv 9 \pmod{11} \\
k &\equiv 3 \pmod{11} \quad \Rightarrow \quad k = 11l + 3
\end{aligned}
$$

Reemplazamos $k$: $\ x = 7(11l + 3) + 4 \ \Rightarrow \ \boxed{x = 77l + 25}$

#### ③ Sustituir en la tercera → hallar $l$

$$
\begin{aligned}
4(77l + 25) &\equiv 6 \pmod{13} \\
308l + 100 &\equiv 6 \pmod{13} \\
9l + 9 &\equiv 6 \pmod{13} \\
9l &\equiv -3 \equiv 10 \pmod{13} \qquad (\times 3) \\
27l &\equiv 30 \pmod{13} \\
(26 + 1)\,l &\equiv 30 \pmod{13} \\
l &\equiv 4 \pmod{13} \quad \Rightarrow \quad l = 13t + 4
\end{aligned}
$$

#### ④ Solución general

$$
x = 77(13t + 4) + 25 = 1001t + 308 + 25
$$

$$
\boxed{x = 1001t + 333 \qquad \Longleftrightarrow \qquad x \equiv 333 \pmod{1001}}
$$

#### ✅ Pruebas (con $t = 2$ → $x = 2335$)

| Congruencia | Cálculo | ✔ |
|:--|:--|:-:|
| $3x \equiv 5 \pmod 7$ | $3 \cdot 2335 = 7005 = 1000 \cdot 7 + 5$ | ✅ |
| $2x \equiv 6 \pmod{11}$ | $2 \cdot 2335 = 4670 = 424 \cdot 11 + 6$ | ✅ |
| $4x \equiv 6 \pmod{13}$ | $4 \cdot 2335 = 9340 = 718 \cdot 13 + 6$ | ✅ |

---

## 📐 Método 2: fórmula de construcción

$$
x = \sum_{i} a_i \cdot N_i \cdot \left(N_i^{-1} \bmod n_i\right) \pmod N, \qquad N_i = \frac{N}{n_i}
$$

**Mismo ejemplo** (ya despejado: $x \equiv 4 \pmod 7$, $x \equiv 3 \pmod{11}$, $x \equiv 8 \pmod{13}$), $N = 1001$:

| $a_i$ | $n_i$ | $N_i = N/n_i$ | $N_i^{-1} \bmod n_i$ | $a_i \cdot N_i \cdot N_i^{-1}$ |
|:-:|:-:|:-:|:-:|--:|
| 4 | 7 | 143 | 5 | 2860 |
| 3 | 11 | 91 | 4 | 1092 |
| 8 | 13 | 77 | 12 | 7392 |
| | | | **Suma** | **11344** |

$$
x = 11344 \bmod 1001 = \boxed{333} \ ✅
$$

> [!TIP]
> **¿Cuál método uso?** La **sustitución** es más intuitiva para hacer a mano. La **fórmula** es más sistemática y es la que se programa.

---

## 🔐 Uso en RSA

Descifrar módulo $p$ y módulo $q$ **por separado** y recombinar con el TCR es **≈ 4 veces más rápido** que operar módulo $n$. → Ver [RSA con TCR](../03-rsa/04-rsa-con-tcr.md).

## 🐍 En Python

```python
from congruencias import resolver_sistema
resolver_sistema([(3, 5, 7), (2, 6, 11), (4, 6, 13)])   # x ≡ 333 (mod 1001)
```

👉 [`04-python/congruencias.py`](../04-python/congruencias.py) imprime ambos pasos y las comprobaciones.

---

[⬅️ Anterior: Congruencias lineales](02-congruencias-lineales.md) · [Menú](README.md) · [Siguiente: Potencias modulares ➡️](04-potencias-modulares.md) · [✍️ Practicar este tema](../05-ejercicios/02-sistemas-de-congruencias/README.md)
