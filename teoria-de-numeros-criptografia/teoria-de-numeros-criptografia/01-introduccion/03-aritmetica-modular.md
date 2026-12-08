# 🕐 Aritmética modular

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# ARITMETICA MODULAR

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: MCD y Euclides](02-mcd-y-euclides.md) · [Menú](README.md) · [Siguiente: Función φ ➡️](04-funcion-phi-de-euler.md)

---

## 💡 La idea: la aritmética del reloj

En un reloj, 3 horas después de las 11 son las **2**, no las 14. Eso es aritmética **módulo 12**: solo importa el **residuo**.

$$
11 + 3 = 14 \equiv 2 \pmod{12}
$$

## 📏 Congruencia

Dos enteros son **congruentes módulo $n$** si dejan el **mismo residuo** al dividirlos entre $n$:

$$
a \equiv b \pmod n \quad \Longleftrightarrow \quad n \mid (a - b)
$$

**Ejemplo:** $17 \equiv 5 \pmod 6$ porque $17 - 5 = 12$ y $6 \mid 12$. (Ambos dejan residuo 5.)

## 🗂️ Clase residual

Es el conjunto de **todos** los enteros con el mismo residuo:

$$
[a] = \{\, x \in \mathbb{Z} : x \equiv a \pmod n \,\}
$$

Ejemplo en módulo 5:

| Clase | Elementos |
|:-:|:--|
| $[0]$ | …, −10, −5, 0, 5, 10, … |
| $[1]$ | …, −9, −4, 1, 6, 11, … |
| $[2]$ | …, −8, −3, 2, 7, 12, … |
| $[3]$ | …, −7, −2, 3, 8, 13, … |
| $[4]$ | …, −6, −1, 4, 9, 14, … |

> [!TIP]
> **Truco para negativos:** $-2 \bmod 11 = 11 - 2 = 9$. Suma el módulo hasta que quede positivo. Lo usarás muchísimo al calcular inversos.

## 🧮 Reglas de oro

Si $a \equiv b$ y $c \equiv d \pmod n$:

| Operación | Resultado |
|:--|:--|
| Suma | $a + c \equiv b + d \pmod n$ |
| Resta | $a - c \equiv b - d \pmod n$ |
| Multiplicación | $a \cdot c \equiv b \cdot d \pmod n$ |
| Potencia | $a^k \equiv b^k \pmod n$ |
| **División** | ❌ **No existe** → se usa el **[inverso modular](../02-calculos/01-inverso-modular.md)** |

Esto permite **reducir en cada paso** y trabajar siempre con números pequeños.

---

## 🔐 Aplicación: cifrado César

Cada letra se desplaza $k$ posiciones:

$$
C \equiv (P + k) \pmod{26}
$$

| Letra | A | B | C | … | X | Y | Z |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $P$ | 0 | 1 | 2 | … | 23 | 24 | 25 |
| $C$ con $k=3$ | D | E | F | … | A | B | C |

Con $k = 3$: `HOLA` → `KROD`. Para descifrar: $P \equiv (C - k) \pmod{26}$.

Su versión mejorada es el **cifrado afín** $c = (a \cdot m + b) \bmod n$, que ya necesita inversos → ver [`cifrado_afin.py`](../04-python/cifrado_afin.py).

## 🌍 Dónde más aparece

- **RSA:** potencias modulares con números enormes.
- **Diffie-Hellman:** acordar una clave secreta con $g^x \bmod p$.
- **Curvas elípticas:** operaciones sobre estructuras finitas.

---

[⬅️ Anterior: MCD y Euclides](02-mcd-y-euclides.md) · [Menú](README.md) · [Siguiente: Función φ ➡️](04-funcion-phi-de-euler.md)
