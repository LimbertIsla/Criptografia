# 🔐 3. RSA

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# RSA

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[🏠 Inicio](../README.md) · [📘 Introducción](../01-introduccion/README.md) · [🧮 Cálculos](../02-calculos/README.md) · **🔐 RSA** · [🐍 Python](../04-python/README.md) · [✍️ Ejercicios](../05-ejercicios/README.md)

---

**RSA** (Rivest, Shamir, Adleman · 1977) es el algoritmo de clave pública más conocido. Aquí se juntan **todas** las herramientas del capítulo:

| Herramienta | Papel en RSA |
|:--|:--|
| Primos + Miller-Rabin | Generar $p$ y $q$ |
| Función φ | $\varphi(n) = (p-1)(q-1)$ |
| mcd | Elegir $e$ con $\gcd(e, \varphi(n)) = 1$ |
| Inverso modular | Clave privada $d \equiv e^{-1} \pmod{\varphi(n)}$ |
| Potencia modular | Cifrar $C = M^e \bmod n$ y descifrar $M = C^d \bmod n$ |
| Teorema de Euler | Demostrar que el descifrado funciona |
| TCR | Descifrar ~4× más rápido |

## 📑 Contenido

| # | Tema | Código |
|:-:|:--|:--|
| 1 | [¿Cómo funciona RSA?](01-como-funciona-rsa.md) | — |
| 2 | [Ejemplo paso a paso (p = 11, q = 17)](02-ejemplo-paso-a-paso.md) | [`rsa_didactico.py`](../04-python/rsa/rsa_didactico.py) |
| 3 | [Primos: Fermat y Miller-Rabin](03-primos-y-miller-rabin.md) | [`miller_rabin.py`](../04-python/rsa/miller_rabin.py) |
| 4 | [Descifrado rápido con el TCR](04-rsa-con-tcr.md) | [`rsa_real.py`](../04-python/rsa/rsa_real.py) |
| ✍️ | [Ejercicios de RSA](05-ejercicios-rsa.md) | — |

## ✅ Al terminar esta sección podrás…

- [ ] Generar un par de claves RSA a mano con primos pequeños.
- [ ] Cifrar y descifrar un mensaje numérico.
- [ ] Explicar por qué RSA funciona (Euler) y por qué es seguro (factorización).
- [ ] Aplicar Miller-Rabin para decidir si un número es primo.
- [ ] Descifrar usando el Teorema Chino del Resto.

---

[➡️ Empezar: ¿Cómo funciona RSA?](01-como-funciona-rsa.md)
