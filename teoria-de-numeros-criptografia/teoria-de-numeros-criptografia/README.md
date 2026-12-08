<div align="center">

# 🔐 Teoría de Números aplicada a la Criptografía

### Capítulo 3 · Ingeniería en Ciberseguridad

*Las matemáticas que hacen posible RSA, Diffie-Hellman y las curvas elípticas*

![Nivel](https://img.shields.io/badge/nivel-pregrado-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Tema](https://img.shields.io/badge/tema-aritm%C3%A9tica%20modular-purple)
![Estado](https://img.shields.io/badge/estado-en%20construcci%C3%B3n-orange)

</div>

---

## 🎯 Objetivo del capítulo

Dominar las herramientas de la **aritmética modular** y la **teoría elemental de números** que sustentan los algoritmos criptográficos modernos y la generación de claves.

| # | Verbo | Qué vas a lograr |
|:-:|:--|:--|
| 1 | **Calcular** | Inversos modulares y potencias modulares, a mano y con código |
| 2 | **Aplicar** | Los teoremas de Euler y Fermat para simplificar cálculos |
| 3 | **Implementar** | Miller-Rabin y generar primos de tamaño criptográfico |
| 4 | **Relacionar** | La dificultad computacional de un problema con la seguridad del esquema |

---

## 📚 Menú principal

<table>
<tr>
<td width="50%" valign="top">

### 📘 [1. Introducción](01-introduccion/README.md)
Las bases: divisibilidad, mcd, Euclides, congruencias, función φ y por qué factorizar es difícil.

</td>
<td width="50%" valign="top">

### 🧮 [2. Cálculos](02-calculos/README.md)
Inverso modular, congruencias lineales, sistemas (Teorema Chino del Resto), potencias modulares y un cifrado con congruencias.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🔐 [3. RSA](03-rsa/README.md)
Cómo funciona, ejemplo paso a paso, primos y Miller-Rabin, descifrado con TCR y ejercicios resueltos.

</td>
<td width="50%" valign="top">

### 🐍 [4. Python](04-python/README.md)
Código explicado y listo para ejecutar de cada tema, con su carpeta [`rsa/`](04-python/rsa/).

</td>
</tr>
<tr>
<td colspan="2" valign="top" align="center">

### ✍️ [5. Ejercicios resueltos y propuestos](05-ejercicios/README.md)
Una carpeta por tema — **[Inverso modular](05-ejercicios/01-inverso-modular/README.md)** · **[Sistemas de congruencias](05-ejercicios/02-sistemas-de-congruencias/README.md)** · **[Exponentes](05-ejercicios/03-exponentes/README.md)** — con todos los casos: no coprimos, módulo primo o compuesto, sin solución…

</td>
</tr>
</table>

---

## 🗺️ Ruta de aprendizaje

```mermaid
flowchart LR
    A[Divisibilidad] --> B[MCD y Euclides]
    B --> C[Congruencias]
    C --> D[Inverso modular]
    D --> E[Sistemas · TCR]
    C --> F[Función φ]
    F --> G[Euler y Fermat]
    G --> H[Potencias modulares]
    D --> I((RSA))
    H --> I
    E --> I
    J[Miller-Rabin] --> I
    style I fill:#2ea44f,color:#fff,stroke:#1a7f37
```

> [!TIP]
> Sigue el orden **1 → 2 → 3** y en cada tema abre el script de Python correspondiente para ver el cálculo "en vivo".

---

## 🧰 Resumen: herramientas y dónde se usan

| Herramienta | Qué resuelve | Dónde se usa |
|:--|:--|:--|
| Euclides extendido | mcd e inversos modulares | Cifrado afín, clave privada RSA |
| Exponenciación rápida | $a^e \bmod n$ eficiente | RSA, Diffie-Hellman |
| Euler y Fermat | Simplificar potencias; corrección de RSA | RSA, pruebas de primalidad |
| Teorema Chino del Resto | Recombinar módulos coprimos | RSA acelerado |
| Miller-Rabin | Decidir si $n$ es primo probable | Generación de claves |
| Complejidad | Justificar tamaños de clave | Seguridad de RSA y DH |

---

## 🚀 Cómo usar este repositorio

```bash
git clone https://https://github.com/LimbertIsla/Criptografia/tree/main/<este-repo>.git
cd <este-repo>/04-python
python inverso_modular.py        # ejemplo: inverso de 9 mod 23 paso a paso
python rsa/rsa_didactico.py      # RSA con p = 11, q = 17
```

Solo necesitas **Python 3.8 o superior**. No hay librerías externas que instalar.

---

## 📖 Bibliografía

- Paar, C. y Pelzl, J. (2010). *Understanding Cryptography*. Springer.
- Rosen, K. (2011). *Elementary Number Theory*. Pearson.
- Menezes, A. et al. (1996). *Handbook of Applied Cryptography*. CRC Press.
- Katz, J. y Lindell, Y. (2020). *Introduction to Modern Cryptography*. CRC Press.

<div align="center">

---

Basado en el material del **Cap. 3 – Teoría de números aplicada a la criptografía**
⭐ Si te sirvió, deja una estrella al repositorio

</div>
