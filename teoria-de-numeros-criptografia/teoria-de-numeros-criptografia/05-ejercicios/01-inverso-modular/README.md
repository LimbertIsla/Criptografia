# 🔁 Ejercicios · Inverso modular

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

[⬅️ Menú Ejercicios](../README.md) · [🏠 Inicio](../../README.md) · [📖 Teoría](../../02-calculos/01-inverso-modular.md)

---

## 📑 Contenido

| | Archivo | Qué hay |
|:-:|:--|:--|
| ✅ | [Ejercicios resueltos](ejercicios-resueltos.md) | 10 ejercicios explicados paso a paso |
| ✍️ | [Ejercicios propuestos](ejercicios-propuestos.md) | 19 ejercicios con su resultado |

## 🗂️ Casos que se resuelven

| # | Caso | Ejemplo |
|:-:|:--|:--|
| 1 | Básico: el resultado sale **negativo** | $7x \equiv 1 \pmod{26}$ |
| 2 | El resultado sale **positivo** directo | $8x \equiv 1 \pmod{21}$ |
| 3 | La base es **mayor** que el módulo | $100x \equiv 1 \pmod 7$ |
| 4 | La base es **negativa** | $-5x \equiv 1 \pmod{17}$ |
| 5 | **No son coprimos** → no existe | $12x \equiv 1 \pmod{18}$ |
| 6 | Módulo **primo** → Fermat | $3x \equiv 1 \pmod{11}$ |
| 7 | Módulo **compuesto** → Euler | $7x \equiv 1 \pmod{40}$ |
| 8 | Clave privada de **RSA** | $17x \equiv 1 \pmod{3120}$ |
| 9 | Usar el inverso para resolver $ax \equiv b$ | $9x \equiv 7 \pmod{25}$ |
| 10 | $ax \equiv b$ con $a$ **sin inverso** | $6x \equiv 4 \pmod{10}$ |

## 🧭 ¿Qué hago primero?

```mermaid
flowchart TD
    A["a·x ≡ 1 (mod m)"] --> R["Reducir a: si es negativo o mayor que m,<br>dejarlo entre 0 y m−1"]
    R --> B{"mcd(a, m) = 1?"}
    B -- no --> N["❌ No existe inverso"]
    B -- sí --> C{"¿Qué método?"}
    C --> E1["Euclides extendido<br>(siempre funciona)"]
    C --> E2["m primo → Fermat<br>a⁻¹ ≡ a^(m−2)"]
    C --> E3["m compuesto → Euler<br>a⁻¹ ≡ a^(φ(m)−1)"]
    E1 --> P["Si x sale negativo:<br>x + m"]
```

---

[➡️ Empezar con los ejercicios resueltos](ejercicios-resueltos.md)
