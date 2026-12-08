# 📘 1. Introducción
<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# INTRODUCCION

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[🏠 Inicio](../README.md) · **📘 Introducción** · [🧮 Cálculos](../02-calculos/README.md) · [🔐 RSA](../03-rsa/README.md) · [🐍 Python](../04-python/README.md) · [✍️ Ejercicios](../05-ejercicios/README.md)

---

Antes de cifrar nada necesitamos un "idioma" común: **¿qué significa dividir, qué es un residuo y por qué algunos problemas son fáciles y otros casi imposibles?**

## 📑 Contenido

| # | Tema | Idea clave | Código |
|:-:|:--|:--|:--|
| 1 | [Divisibilidad](01-divisibilidad.md) | $a \mid b \iff b \bmod a = 0$ | [`mcd_euclides.py`](../04-python/mcd_euclides.py) |
| 2 | [MCD y algoritmo de Euclides](02-mcd-y-euclides.md) | $\gcd(a,b) = \gcd(b,\ a \bmod b)$ | [`mcd_euclides.py`](../04-python/mcd_euclides.py) |
| 3 | [Aritmética modular](03-aritmetica-modular.md) | $a \equiv b \pmod n$ | [`cifrado_afin.py`](../04-python/cifrado_afin.py) |
| 4 | [Función φ de Euler](04-funcion-phi-de-euler.md) | $\varphi(pq) = (p-1)(q-1)$ | [`potencia_modular.py`](../04-python/potencia_modular.py) |
| 5 | [Complejidad y seguridad](05-complejidad-y-seguridad.md) | Multiplicar es fácil, factorizar es difícil | [`rsa/rsa_real.py`](../04-python/rsa/rsa_real.py) |
| ✍️ | [Ejercicios](ejercicios.md) | Práctica con soluciones | — |

## ✅ Al terminar esta sección podrás…

- [ ] Explicar qué significa que $a$ divida a $b$.
- [ ] Calcular el mcd con Euclides sin factorizar.
- [ ] Decidir si dos números son **coprimos**.
- [ ] Leer y escribir congruencias $a \equiv b \pmod n$.
- [ ] Calcular $\varphi(n)$ y explicar por qué es secreto en RSA.

---

[➡️ Empezar: Divisibilidad](01-divisibilidad.md)
