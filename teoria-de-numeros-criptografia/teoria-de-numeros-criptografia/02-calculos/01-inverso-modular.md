# 🔁 Inverso modular

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# INVERSO MODULAR

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Menú Cálculos](README.md) · [Siguiente: Congruencias lineales ➡️](02-congruencias-lineales.md)

---

## 💡 ¿Qué es?

En $\mathbb{Z}_m$ **no existe la división**. Para "deshacer" una multiplicación usamos el **inverso modular**:

$$
a \cdot x \equiv 1 \pmod m \qquad \Rightarrow \qquad x = a^{-1} \bmod m
$$

> [!IMPORTANT]
> **Existe solo si $\gcd(a, m) = 1$.** Si no son coprimos, el inverso **no existe**.
> Ejemplo: $6^{-1} \bmod 9$ no existe porque $\gcd(6, 9) = 3$.

## 🧠 ¿De dónde sale? Identidad de Bézout

Siempre existen enteros $x, y$ tales que:

$$
a \cdot x + m \cdot y = \gcd(a, m)
$$

Si $\gcd(a, m) = 1$, al tomar módulo $m$ el término $m \cdot y$ desaparece y queda $a \cdot x \equiv 1$. **Ese $x$ es el inverso.** El **algoritmo de Euclides extendido** encuentra $x$ e $y$.

---

## 🪜 Método en 2 pasos

```mermaid
flowchart LR
    A["Paso 1<br>Euclides ↓<br>(dividir)"] --> B["Paso 2<br>Despejar residuos ↑<br>(sustituir hacia atrás)"] --> C["x = coeficiente de a<br>(llevar a positivo)"]
```

### 📝 Ejemplo 1: $9x \equiv 1 \pmod{23}$

<table>
<tr><th>Paso 1 · Euclides (mcd = 1)</th><th>Paso 2 · Hacia atrás</th></tr>
<tr>
<td>

$$
\begin{aligned}
23 &= 2 \cdot 9 + 5 \\
9 &= 1 \cdot 5 + 4 \\
5 &= 1 \cdot 4 + \mathbf{1} \\
4 &= 4 \cdot 1 + 0
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
1 &= 5 - 1 \cdot 4 \\
1 &= 5 - 1 \cdot (9 - 1 \cdot 5) \\
1 &= 2 \cdot 5 - 1 \cdot 9 \\
1 &= 2 \cdot (23 - 2 \cdot 9) - 1 \cdot 9 \\
1 &= 2 \cdot 23 - \mathbf{5} \cdot 9
\end{aligned}
$$

</td>
</tr>
</table>

El coeficiente de 9 es $-5$:

$$
x = -5 \equiv -5 + 23 = \boxed{18} \pmod{23}
$$

✅ **Comprobación:** $9 \cdot 18 = 162 = 7 \cdot 23 + 1$ ✔

### 📝 Ejemplo 2: $9x \equiv 1 \pmod{25}$

<table>
<tr><th>Paso 1 · Euclides</th><th>Paso 2 · Hacia atrás</th></tr>
<tr>
<td>

$$
\begin{aligned}
25 &= 2 \cdot 9 + 7 \\
9 &= 1 \cdot 7 + 2 \\
7 &= 3 \cdot 2 + \mathbf{1} \\
2 &= 2 \cdot 1 + 0
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
1 &= 7 - 3 \cdot 2 \\
1 &= 7 - 3 \cdot (9 - 7) = 4 \cdot 7 - 3 \cdot 9 \\
1 &= 4 \cdot (25 - 2 \cdot 9) - 3 \cdot 9 \\
1 &= 4 \cdot 25 - \mathbf{11} \cdot 9
\end{aligned}
$$

</td>
</tr>
</table>

$$
x = -11 \equiv -11 + 25 = \boxed{14} \pmod{25}
$$

✅ $9 \cdot 14 = 126 = 5 \cdot 25 + 1$ ✔

---

## 📊 Método alternativo: la tabla (más ordenado)

Cada fila cumple $r = s \cdot m + t \cdot a$. Se calcula: $\text{nuevo} = \text{anterior} - q \cdot \text{actual}$.

**Ejemplo:** $5^{-1} \bmod 27$

| $q$ | $r$ | $s$ | $t$ |
|:-:|:-:|:-:|:-:|
| | 27 | 1 | 0 |
| | 5 | 0 | 1 |
| 5 | 2 | 1 | −5 |
| 2 | **1** | −2 | **11** |
| 2 | 0 | | |

Cuando $r = 1$, el valor de $t$ es el inverso: $5^{-1} \equiv \boxed{11} \pmod{27}$ ✅ ($5 \cdot 11 = 55 = 2 \cdot 27 + 1$)

---

## ⚡ Atajo con Euler / Fermat

Si $\gcd(a, m) = 1$:

$$
a^{-1} \equiv a^{\varphi(m) - 1} \pmod m
$$

Si $m = p$ es primo: $a^{-1} \equiv a^{p-2} \pmod p$. Ejemplo: $9^{-1} \equiv 9^{21} \equiv 18 \pmod{23}$.

---

## 🔐 ¿Dónde se usa?

| Algoritmo | Uso del inverso |
|:--|:--|
| **Cifrado afín** | Descifrar: $m = a^{-1}(c - b) \bmod n$ |
| **RSA** | Clave privada: $d \equiv e^{-1} \pmod{\varphi(n)}$. Ej.: $7^{-1} \bmod 160 = 23$ |
| **Curvas elípticas** | Cada suma de puntos: $\lambda = (y_2 - y_1)(x_2 - x_1)^{-1} \bmod p$ |

## 🐍 En Python

```python
def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def inverso(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("no son coprimos")
    return x % m          # lo deja en [0, m-1]

inverso(9, 23)   # 18
pow(9, -1, 23)   # 18  ← atajo de Python 3.8+
```

👉 Versión con la tabla impresa paso a paso: [`04-python/inverso_modular.py`](../04-python/inverso_modular.py)

---

[⬅️ Menú Cálculos](README.md) · [Siguiente: Congruencias lineales ➡️](02-congruencias-lineales.md) · [✍️ Practicar este tema](../05-ejercicios/01-inverso-modular/README.md)
