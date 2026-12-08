# 🤝 Máximo Común Divisor y algoritmo de Euclides

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# MCD-EUCLIDES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Divisibilidad](01-divisibilidad.md) · [Menú](README.md) · [Siguiente: Aritmética modular ➡️](03-aritmetica-modular.md)

---

## 💡 Definición

$\gcd(a, b)$ — o **mcd(a, b)** — es el **mayor entero que divide a ambos** de forma exacta.

> [!IMPORTANT]
> Si $\gcd(a, b) = 1$ decimos que $a$ y $b$ son **coprimos** (primos entre sí).
> Esta condición aparece en **todo** el capítulo: inversos, TCR, RSA…

---

## 🐢 Método tradicional: factorizando

**Ejemplo:** $\gcd(240, 72)$

| 240 | ÷ | | 72 | ÷ |
|--:|:--|--|--:|:--|
| 240 | 2 | | 72 | 2 |
| 120 | 2 | | 36 | 2 |
| 60 | 2 | | 18 | 2 |
| 30 | 2 | | 9 | 3 |
| 15 | 3 | | 3 | 3 |
| 5 | 5 | | 1 | |
| 1 | | | | |

$$
240 = 2^4 \cdot 3 \cdot 5 \qquad 72 = 2^3 \cdot 3^2 \qquad \Rightarrow \qquad \gcd = 2^3 \cdot 3 = \boxed{24}
$$

> [!WARNING]
> **¿Cuál es el problema?** Factorizar es **extremadamente difícil** para números grandes. No existe un algoritmo eficiente conocido para factorizar cualquier número; uno de 240 cifras puede tardar miles de años.

---

## 🚀 Método de Euclides: sin factorizar

$$
\gcd(a, b) = \gcd(b,\ a \bmod b)
$$

Se divide, se toma el residuo y se repite **hasta que el residuo sea 0**. El mcd es el **último residuo distinto de cero**.

```mermaid
flowchart LR
    A["a = q·b + r"] --> B{"¿r = 0?"}
    B -- no --> C["a ← b , b ← r"] --> A
    B -- sí --> D["mcd = b ✅"]
```

**Ejemplo:** $\gcd(240, 72)$

$$
\begin{aligned}
240 &= 3 \cdot 72 + \mathbf{24} \\
72 &= 3 \cdot 24 + 0
\end{aligned}
\qquad \Rightarrow \qquad \gcd(240, 72) = \boxed{24}
$$

¡Solo **2 divisiones**!

---

## ⚖️ Comparación

| | Factorización | Euclides |
|:--|:--|:--|
| Necesita conocer los primos | Sí | No |
| Velocidad con números de 600 cifras | 🐢 inviable | ⚡ instantáneo |
| Usado en criptografía | ❌ | ✅ |

## 🐍 En Python

```python
def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

mcd(240, 72)   # 24
```

👉 Versión explicada paso a paso: [`04-python/mcd_euclides.py`](../04-python/mcd_euclides.py) · También existe `math.gcd`.

---

[⬅️ Anterior: Divisibilidad](01-divisibilidad.md) · [Menú](README.md) · [Siguiente: Aritmética modular ➡️](03-aritmetica-modular.md)
