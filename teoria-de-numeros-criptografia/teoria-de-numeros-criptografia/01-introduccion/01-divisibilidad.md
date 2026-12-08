# ➗ Divisibilidad

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# DIVISIBILIDAD

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Menú Introducción](README.md) · [Siguiente: MCD y Euclides ➡️](02-mcd-y-euclides.md)

---

## 💡 La idea

Un entero $b$ es **divisible** entre $a$ (con $a \neq 0$) si al dividir $b$ entre $a$ **el resto es cero**.

$$
b \bmod a = 0
$$

Se escribe así:

$$
a \mid b \quad \Longleftrightarrow \quad \exists\, k \in \mathbb{Z} \ \text{ tal que } \ b = a \cdot k
$$

y se lee **"a divide a b"** o **"a es divisor de b"**.

## 🔍 Ejemplos

| Pregunta | ¿Existe $k$? | Conclusión |
|:--|:--|:--|
| ¿$3 \mid 6$? | $6 = 3 \cdot 2$ → $k = 2$ ✅ | 6 es divisible entre 3 |
| ¿$4 \mid 6$? | $4 \cdot k = 6$ no tiene solución entera ❌ | $6 \bmod 4 = 2 \neq 0$ |
| ¿$7 \mid 91$? | $91 = 7 \cdot 13$ ✅ | 91 **no** es primo |

> [!NOTE]
> En Python la divisibilidad se comprueba con el operador `%`:
> ```python
> 91 % 7 == 0   # True
> ```

## 🧱 Conceptos que salen de aquí

- **Número primo:** solo es divisible entre 1 y sí mismo (2, 3, 5, 7, 11, 13…).
- **Número compuesto:** tiene otros divisores (ej. $221 = 13 \cdot 17$).
- **Teorema fundamental de la aritmética:** todo entero $> 1$ se escribe de forma única como producto de primos.

$$
240 = 2^4 \cdot 3 \cdot 5 \qquad 72 = 2^3 \cdot 3^2
$$

## 🔐 ¿Y esto qué tiene que ver con criptografía?

La seguridad de **RSA** depende de que, dado $n = p \cdot q$, sea muy difícil encontrar los divisores $p$ y $q$. Encontrar divisores de un número pequeño es trivial… pero para un número de 600 cifras no se conoce un método eficiente.

---

[⬅️ Menú Introducción](README.md) · [Siguiente: MCD y Euclides ➡️](02-mcd-y-euclides.md)
