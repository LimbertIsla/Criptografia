# ✍️ Exponentes · Ejercicios propuestos

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EJERCICIOS PROPUESTOS EXPONENTES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [Volver](README.md)

---

Antes de calcular, identifica el caso: **¿coprimos? ¿primo o compuesto?**

## 🟢 Nivel 1 · Módulo primo (Fermat)

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 1 | $5^{100} \bmod 7$ | $2$ |
| 2 | $3^{200} \bmod 13$ | $9$ |
| 3 | $2^{2026} \bmod 17$ | $4$ |
| 4 | $22^{2025} \bmod 23$ | $22$ |

## 🟡 Nivel 2 · Módulo compuesto y coprimos (Euler)

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 5 | $7^{1000} \bmod 24$ | $1$ |
| 6 | $13^{77} \bmod 20$ | $13$ |
| 7 | $9^{100} \bmod 28$ | $9$ |
| 8 | $2^{1000} \bmod 15$ | $1$ |
| 9 | $5^{123} \bmod 21$ | $20$ |
| 10 | Dos últimos dígitos de $7^{2026}$ | $49$ |

## 🔴 Nivel 3 · NO coprimos (Euler/Fermat no aplican)

| # | Ejercicio | Pista | Resultado |
|:-:|:--|:--|:-:|
| 11 | $39^{25} \bmod 13$ | ¿39 es múltiplo de 13? | $0$ |
| 12 | Última cifra de $4^{50}$ ($\bmod 10$) | Separa $10 = 2 \cdot 5$ | $6$ |
| 13 | $10^{99} \bmod 12$ | Separa $12 = 4 \cdot 3$ | $4$ |
| 14 | $15^{30} \bmod 21$ | Separa $21 = 3 \cdot 7$ | $15$ |

---

> [!TIP]
> Verifica en Python: `pow(5, 100, 7)` → `2`

[⬅️ Ejercicios resueltos](ejercicios-resueltos.md) · [⬅️ Menú Ejercicios](../README.md)
