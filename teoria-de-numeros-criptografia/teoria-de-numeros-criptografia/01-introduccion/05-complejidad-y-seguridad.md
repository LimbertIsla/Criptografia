# ⚖️ Complejidad computacional y seguridad

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# COMPLEJIDAD Y SEGURIDAD

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Función φ](04-funcion-phi-de-euler.md) · [Menú](README.md) · [Ejercicios ✍️](ejercicios.md)

---

## 💡 La asimetría que lo sostiene todo

```mermaid
flowchart LR
    P["p = 11<br>q = 17"] -- "multiplicar ⚡ fácil" --> N["n = 187"]
    N -. "factorizar 🐢 difícil" .-> P
    style P fill:#ddf4ff,stroke:#0969da
    style N fill:#ffebe9,stroke:#cf222e
```

Multiplicar $p \cdot q$ es inmediato. Recuperar $p$ y $q$ a partir de $n$ **no lo es** cuando los números son grandes.

## 📊 Fácil vs. difícil

| ⚡ Fácil (tiempo polinomial) | 🐢 Difícil (sin algoritmo polinomial conocido) |
|:--|:--|
| mcd y Euclides extendido | **Factorizar** $n = p \cdot q$ |
| Exponenciación modular | **Logaritmo discreto:** hallar $x$ con $g^x \equiv y \pmod p$ |
| Test de primalidad (Miller-Rabin) | |

| Esquema | Se apoya en la dificultad de… |
|:--|:--|
| **RSA** | factorizar |
| **Diffie-Hellman** | el logaritmo discreto |

## 📏 Tamaños de clave

| Clave RSA | Primos | Seguridad estimada |
|:--|:--|:--|
| RSA-2048 | 2 × 1024 bits | ≈ 112 bits |
| RSA-3072 | 2 × 1536 bits | ≈ 128 bits |

Entre los enteros de 1024 bits, aproximadamente **1 de cada 710 es primo** (1 de cada 355 entre los impares): por eso generar primos grandes es rápido.

> [!WARNING]
> «Difícil» es una **hipótesis**, no un teorema. El **algoritmo de Shor (1997)** resolvería ambos problemas en un computador cuántico suficientemente grande. Por eso existe la criptografía **post-cuántica**.

## 🧪 Pruébalo

```bash
python 04-python/rsa/rsa_real.py
```

Genera dos primos de 1024 bits en menos de un segundo… pero factorizar su producto está fuera del alcance de cualquier computadora actual.

---

[⬅️ Anterior: Función φ](04-funcion-phi-de-euler.md) · [Menú](README.md) · [Ejercicios ✍️](ejercicios.md)
