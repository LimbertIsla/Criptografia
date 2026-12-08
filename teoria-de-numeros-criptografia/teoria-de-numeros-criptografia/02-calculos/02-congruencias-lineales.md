# 📐 Congruencias lineales: $ax \equiv b \pmod n$

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# CONGRUENCIAS LINEALES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Inverso modular](01-inverso-modular.md) · [Menú](README.md) · [Siguiente: Sistemas · TCR ➡️](03-sistemas-de-congruencias.md)

---

## 🚦 Primero: ¿tiene solución?

Sea $g = \gcd(a, n)$.

```mermaid
flowchart TD
    A["ax ≡ b (mod n)"] --> B{"g = mcd(a, n)"}
    B -- "g = 1" --> C["✅ Una solución única<br>x ≡ a⁻¹·b (mod n)"]
    B -- "g > 1 y g | b" --> D["✅ g soluciones<br>dividir todo entre g"]
    B -- "g ∤ b" --> E["❌ Sin solución"]
```

---

## 🛠️ Método 1: con el inverso

$$
ax \equiv b \pmod n \quad \Rightarrow \quad x \equiv a^{-1} \cdot b \pmod n
$$

**Ejemplo:** $7x \equiv 5 \pmod{11}$ → $7^{-1} \equiv 8$ (porque $7 \cdot 8 = 56 = 5 \cdot 11 + 1$)

$$
x \equiv 8 \cdot 5 = 40 \equiv \boxed{7} \pmod{11}
$$

## 🎯 Método 2: el "truco del múltiplo cercano" (a mano)

Multiplica ambos lados por un número que haga que el coeficiente quede **justo al lado de un múltiplo de $n$** (es decir, $\equiv 1$ o $\equiv -1$).

**Ejemplo A:** $7x \equiv 5 \pmod{11}$ — multiplicamos por **3**:

$$
\begin{aligned}
21x &\equiv 15 \pmod{11} \\
(22 - 1)x &\equiv 15 \pmod{11} \qquad \leftarrow\ 22 \equiv 0 \\
-x &\equiv 15 \pmod{11} \\
x &\equiv -15 \equiv -15 + 22 = \boxed{7} \pmod{11}
\end{aligned}
$$

**Ejemplo B:** $3x \equiv 5 \pmod 7$ — multiplicamos por **5**:

$$
\begin{aligned}
15x &\equiv 25 \pmod 7 \\
(14 + 1)x &\equiv 25 \pmod 7 \qquad \leftarrow\ 14 \equiv 0 \\
x &\equiv 25 \equiv \boxed{4} \pmod 7
\end{aligned}
$$

**Ejemplo C:** $4x \equiv 3 \pmod 9$ — multiplicamos por **2**:

$$
8x \equiv 6 \ \Rightarrow\ (9 - 1)x \equiv 6 \ \Rightarrow\ -x \equiv 6 \ \Rightarrow\ x \equiv -6 \equiv \boxed{3} \pmod 9
$$

> [!TIP]
> Busca $k$ tal que $a \cdot k$ sea **múltiplo de $n$ ± 1**. Si da $+1$ → $x \equiv b \cdot k$. Si da $-1$ → $x \equiv -b \cdot k$. ¡Ese $k$ (o $-k$) es justamente el inverso!

---

## 🧪 Casos especiales

| Congruencia | $g = \gcd(a,n)$ | ¿$g \mid b$? | Resultado |
|:--|:-:|:-:|:--|
| $3x \equiv 1 \pmod 3$ | 3 | ❌ | Sin solución ($3x$ siempre es $\equiv 0$) |
| $6x \equiv 5 \pmod 9$ | 3 | ❌ | Sin solución |
| $4x \equiv 6 \pmod{10}$ | 2 | ✅ | 2 soluciones (ver abajo) |

**Resolviendo** $4x \equiv 6 \pmod{10}$: dividimos todo entre $g = 2$:

$$
2x \equiv 3 \pmod 5 \ \Rightarrow\ x \equiv 3 \cdot 2^{-1} = 3 \cdot 3 = 9 \equiv 4 \pmod 5
$$

En módulo 10 las soluciones son $\boxed{x \in \{4,\ 9\}}$. ✅ $4 \cdot 4 = 16 \equiv 6$ y $4 \cdot 9 = 36 \equiv 6 \pmod{10}$.

## 🐍 En Python

```python
from congruencias import resolver_lineal
resolver_lineal(4, 6, 10)   # [4, 9]
resolver_lineal(6, 5, 9)    # []  → sin solución
```

👉 [`04-python/congruencias.py`](../04-python/congruencias.py)

---

[⬅️ Anterior: Inverso modular](01-inverso-modular.md) · [Menú](README.md) · [Siguiente: Sistemas · TCR ➡️](03-sistemas-de-congruencias.md)
