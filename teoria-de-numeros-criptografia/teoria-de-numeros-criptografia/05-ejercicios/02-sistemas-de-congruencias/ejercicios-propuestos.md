# ✍️ Sistemas de congruencias · Ejercicios propuestos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS PROPUESTOS DE SISTEMA DE CONGRUENCIAS

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [Volver](README.md)

---

Resuelve por sustitución, haz las **pruebas** y compara con el resultado.

## 🟢 Nivel 1 · Módulos coprimos, sin coeficientes

| # | Sistema | Resultado |
|:-:|:--|:-:|
| 1 | $x \equiv 1 \pmod 2,\quad x \equiv 2 \pmod 3,\quad x \equiv 3 \pmod 5$ | $x \equiv 23 \pmod{30}$ |
| 2 | $x \equiv 2 \pmod 5,\quad x \equiv 3 \pmod 7,\quad x \equiv 4 \pmod{11}$ | $x \equiv 367 \pmod{385}$ |

## 🟡 Nivel 2 · Con coeficientes

| # | Sistema | Resultado |
|:-:|:--|:-:|
| 3 | $3x \equiv 2 \pmod 5,\quad 2x \equiv 1 \pmod 7$ | $x \equiv 4 \pmod{35}$ |
| 4 | $7x \equiv 5 \pmod{11},\quad 4x \equiv 3 \pmod 9$ | $x \equiv 84 \pmod{99}$ |
| 5 | $5x \equiv 3 \pmod 7,\quad 3x \equiv 2 \pmod 5,\quad 4x \equiv 1 \pmod 9$ | $x \equiv 79 \pmod{315}$ |
| 6 | $3x \equiv 5 \pmod 7,\quad 2x \equiv 6 \pmod{11},\quad 4x \equiv 6 \pmod{13}$ | $x \equiv 333 \pmod{1001}$ |

## 🟠 Nivel 3 · Coeficiente no coprimo con su módulo

| # | Sistema | Resultado |
|:-:|:--|:-:|
| 7 | $4x \equiv 2 \pmod 6,\quad x \equiv 3 \pmod 5$ | $x \equiv 8 \pmod{15}$ |
| 8 | $9x \equiv 6 \pmod{15},\quad 2x \equiv 3 \pmod 7$ | $x \equiv 19 \pmod{35}$ |
| 9 | $6x \equiv 5 \pmod 9,\quad x \equiv 1 \pmod 4$ | ❌ Sin solución |

## 🔴 Nivel 4 · Módulos no coprimos

| # | Sistema | Resultado |
|:-:|:--|:-:|
| 10 | $x \equiv 5 \pmod 6,\quad x \equiv 3 \pmod 8$ | $x \equiv 11 \pmod{24}$ |
| 11 | $x \equiv 1 \pmod 6,\quad x \equiv 4 \pmod 9$ | $x \equiv 13 \pmod{18}$ |
| 12 | $x \equiv 2 \pmod 4,\quad x \equiv 3 \pmod 6$ | ❌ Sin solución |
| 13 | $x \equiv 3 \pmod{10},\quad x \equiv 8 \pmod{15},\quad x \equiv 5 \pmod{84}$ | $x \equiv 173 \pmod{420}$ |

## 🧠 Problema aplicado

| # | Problema | Resultado |
|:-:|:--|:-:|
| 14 | Halla el menor número que al dividirlo entre 3, 5 y 7 deja restos 1, 2 y 3 respectivamente. | $52$ |

---

> [!TIP]
> Verifica con el script: `python 04-python/congruencias.py` (función `resolver_sistema`, para módulos coprimos).

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [Siguiente tema: ⚡ Exponentes ➡️](../03-exponentes/README.md)
