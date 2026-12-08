# ✍️ Inverso modular · Ejercicios propuestos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS PROPUESTO DE INVERSO MODULAR

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [Volver](README.md)

---

Resuelve con el método de clase (Euclides + reemplazar hacia atrás) y compara con el resultado.

## 🟢 Nivel 1 · Básicos

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 1 | $17x \equiv 1 \pmod{43}$ | $x = 38$ |
| 2 | $11x \equiv 1 \pmod{37}$ | $x = 27$ |
| 3 | $15x \equiv 1 \pmod{26}$ | $x = 7$ |
| 4 | $27x \equiv 1 \pmod{40}$ | $x = 3$ |
| 5 | $10x \equiv 1 \pmod{63}$ | $x = 19$ |
| 6 | $19x \equiv 1 \pmod{100}$ | $x = 79$ |

## 🟡 Nivel 2 · Más divisiones

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 7 | $13x \equiv 1 \pmod{60}$ | $x = 37$ |
| 8 | $23x \equiv 1 \pmod{120}$ | $x = 47$ |
| 9 | $14x \equiv 1 \pmod{45}$ | $x = 29$ |
| 10 | $31x \equiv 1 \pmod{75}$ | $x = 46$ |
| 11 | $25x \equiv 1 \pmod{64}$ | $x = 41$ |

## 🟠 Nivel 3 · Casos especiales

| # | Ejercicio | Caso | Resultado |
|:-:|:--|:--|:-:|
| 12 | $50x \equiv 1 \pmod 7$ | Base mayor que el módulo | $x = 1$ |
| 13 | $-3x \equiv 1 \pmod{11}$ | Base negativa | $x = 7$ |
| 14 | $15x \equiv 1 \pmod{35}$ | ¿Son coprimos? | ❌ No existe ($\gcd = 5$) |
| 15 | $5^{-1} \bmod 13$ usando **Fermat** | Módulo primo | $x = 8$ |
| 16 | $7^{-1} \bmod 40$ usando **Euler** | Módulo compuesto | $x = 23$ |

## 🔴 Nivel 4 · Resolver $ax \equiv b$

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 17 | $5x \equiv 3 \pmod{12}$ | $x = 3$ |
| 18 | $4x \equiv 6 \pmod{14}$ | $x \in \{5,\ 12\}$ |
| 19 | $6x \equiv 5 \pmod 9$ | ❌ Sin solución ($\gcd = 3 \nmid 5$) |

---

> [!TIP]
> Verifica en Python: `pow(17, -1, 43)` → `38`

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [Siguiente tema: 🧩 Sistemas de congruencias ➡️](../02-sistemas-de-congruencias/README.md)
