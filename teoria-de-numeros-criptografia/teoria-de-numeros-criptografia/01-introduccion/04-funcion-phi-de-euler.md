# φ Función φ de Euler

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# PHI DE EULER

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Aritmética modular](03-aritmetica-modular.md) · [Menú](README.md) · [Siguiente: Complejidad ➡️](05-complejidad-y-seguridad.md)

---

## 💡 Definición

$\varphi(n)$ = **cuántos enteros entre 1 y $n$ son coprimos con $n$.**

**Ejemplo:** $\varphi(9)$ → los coprimos con 9 son {1, 2, 4, 5, 7, 8} → $\varphi(9) = 6$.

## 📋 Fórmulas

| Caso | Fórmula | Ejemplo |
|:--|:--|:--|
| $p$ primo | $\varphi(p) = p - 1$ | $\varphi(13) = 12$ |
| Potencia de primo | $\varphi(p^k) = p^k - p^{k-1}$ | $\varphi(27) = 27 - 9 = 18$ |
| Producto de coprimos | $\varphi(m \cdot n) = \varphi(m)\,\varphi(n)$ | $\varphi(15) = 2 \cdot 4 = 8$ |
| **RSA:** $n = p \cdot q$ | $\varphi(n) = (p-1)(q-1)$ | $\varphi(187) = 10 \cdot 16 = 160$ |

### Fórmula general

$$
\varphi(n) = n \left(1 - \frac{1}{p_1}\right)\left(1 - \frac{1}{p_2}\right)\cdots\left(1 - \frac{1}{p_k}\right)
$$

donde $p_1, \dots, p_k$ son los primos **distintos** que dividen a $n$.

**Ejemplo:** $15 = 3 \cdot 5$

$$
\varphi(15) = 15 \left(1 - \tfrac{1}{3}\right)\left(1 - \tfrac{1}{5}\right) = 15 \cdot \tfrac{2}{3} \cdot \tfrac{4}{5} = 8
$$

## 🔐 ¿Por qué importa?

- En el **cifrado afín** mod 27 hay exactamente $\varphi(27) = 18$ valores válidos de $a$.
- En **RSA** la clave privada se calcula como $d \equiv e^{-1} \pmod{\varphi(n)}$.

> [!CAUTION]
> Para $n = p \cdot q$, **conocer $\varphi(n)$ equivale a factorizar $n$**. Por eso $\varphi(n)$ se mantiene **secreto** en RSA: quien lo conozca puede calcular la clave privada.

## 🐍 En Python

```python
def phi(n):
    resultado, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            resultado -= resultado // p
        p += 1
    if m > 1:
        resultado -= resultado // m
    return resultado

phi(187)  # 160
```

👉 [`04-python/potencia_modular.py`](../04-python/potencia_modular.py)

---

[⬅️ Anterior: Aritmética modular](03-aritmetica-modular.md) · [Menú](README.md) · [Siguiente: Complejidad ➡️](05-complejidad-y-seguridad.md)
