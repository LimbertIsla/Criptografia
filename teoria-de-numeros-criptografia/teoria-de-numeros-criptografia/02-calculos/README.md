# 🧮 2. Cálculos

[🏠 Inicio](../README.md) · [📘 Introducción](../01-introduccion/README.md) · **🧮 Cálculos** · [🔐 RSA](../03-rsa/README.md) · [🐍 Python](../04-python/README.md) · [✍️ Ejercicios](../05-ejercicios/README.md)

---

Aquí está la **"caja de herramientas"** de la criptografía de clave pública. Cada tema tiene ejemplos resueltos **paso a paso**, tal como se hacen en la pizarra, y su script de Python.

## 📑 Contenido

| # | Tema | Pregunta que responde | Código |
|:-:|:--|:--|:--|
| 1 | [Inverso modular](01-inverso-modular.md) | ¿Cómo "divido" en módulo $n$? | [`inverso_modular.py`](../04-python/inverso_modular.py) |
| 2 | [Congruencias lineales](02-congruencias-lineales.md) | ¿Cómo despejo $x$ en $ax \equiv b \pmod n$? | [`congruencias.py`](../04-python/congruencias.py) |
| 3 | [Sistemas de congruencias · TCR](03-sistemas-de-congruencias.md) | ¿Qué $x$ cumple varias congruencias a la vez? | [`congruencias.py`](../04-python/congruencias.py) |
| 4 | [Potencias modulares · Euler y Fermat](04-potencias-modulares.md) | ¿Cómo calculo $7^{23} \bmod 13$ sin calculadora? | [`potencia_modular.py`](../04-python/potencia_modular.py) |
| 5 | [Cifrado con sistemas de congruencias](05-cifrado-con-congruencias.md) | ¿Cómo uso todo esto para cifrar? | [`cifrado_congruencias.py`](../04-python/cifrado_congruencias.py) |
| ✍️ | [Ejercicios](06-ejercicios.md) | Práctica con soluciones | — |

## 🔗 Cómo se conectan

```mermaid
flowchart TD
    E[Euclides] --> EE[Euclides extendido]
    EE --> INV[Inverso modular]
    INV --> CL["Congruencia ax ≡ b"]
    CL --> SIS["Sistemas · TCR"]
    PHI[φ de Euler] --> EF[Euler y Fermat]
    EF --> POT[Potencias modulares]
    INV --> RSA((RSA))
    POT --> RSA
    SIS --> RSA
    style RSA fill:#2ea44f,color:#fff
```

## ✅ Al terminar esta sección podrás…

- [ ] Calcular $a^{-1} \bmod m$ con Euclides extendido.
- [ ] Resolver $ax \equiv b \pmod n$ y saber cuándo no tiene solución.
- [ ] Resolver sistemas con el Teorema Chino del Resto (por sustitución y por fórmula).
- [ ] Calcular potencias enormes reduciendo con Euler/Fermat.
- [ ] Cifrar y descifrar un mensaje usando un sistema de congruencias.

> [!TIP]
> ¿Quieres más práctica? En **[✍️ 5. Ejercicios](../05-ejercicios/README.md)** hay una carpeta por tema con ejercicios resueltos de todos los casos y propuestos con resultados.

---

[➡️ Empezar: Inverso modular](01-inverso-modular.md)
