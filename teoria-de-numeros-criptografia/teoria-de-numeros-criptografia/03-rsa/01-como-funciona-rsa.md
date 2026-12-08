# 🔑 ¿Cómo funciona RSA?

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

[⬅️ Menú RSA](README.md) · [Siguiente: Ejemplo paso a paso ➡️](02-ejemplo-paso-a-paso.md)

---

## 💡 La idea en una frase

> Cualquiera puede **cerrar** el candado 🔓 (clave pública), pero solo quien tiene la llave 🔑 (clave privada) puede **abrirlo**.

```mermaid
sequenceDiagram
    participant A as 👩 Alice
    participant B as 👨 Bob
    Note over A: Genera p, q, n, φ(n), e, d
    A->>B: 🔓 Clave pública (e, n)
    Note over B: C = M^e mod n
    B->>A: 📨 Mensaje cifrado C
    Note over A: M = C^d mod n 🔒
    Note over A,B: Un espía ve (e, n) y C,<br>pero sin d no puede descifrar
```

---

## 1️⃣ Generación de claves (Alice)

| Paso | Qué se hace | Condición |
|:-:|:--|:--|
| 1 | Elegir dos primos grandes $p$ y $q$ | $p \neq q$, secretos |
| 2 | Calcular $n = p \cdot q$ | público |
| 3 | Calcular $\varphi(n) = (p-1)(q-1)$ | **secreto** |
| 4 | Elegir el exponente público $e$ | $1 < e < \varphi(n)$ y $\gcd(e, \varphi(n)) = 1$ |
| 5 | Calcular $d \equiv e^{-1} \pmod{\varphi(n)}$ | con Euclides extendido |

$$
\boxed{\text{🔓 Pública: } (e, n)} \qquad \boxed{\text{🔒 Privada: } (d, n)}
$$

## 2️⃣ Cifrado (Bob, con la clave pública)

$$
C = M^e \bmod n \qquad (0 \le M < n)
$$

## 3️⃣ Descifrado (Alice, con la clave privada)

$$
M = C^d \bmod n
$$

---

## 🧠 ¿Por qué funciona? (Teorema de Euler)

Como $e \cdot d \equiv 1 \pmod{\varphi(n)}$, existe un entero $k$ con $e \cdot d = 1 + k\,\varphi(n)$. Entonces:

$$
C^d = (M^e)^d = M^{ed} = M^{1 + k\varphi(n)} = M \cdot \left(M^{\varphi(n)}\right)^k \equiv M \cdot 1^k = M \pmod n
$$

porque, por **Euler**, $M^{\varphi(n)} \equiv 1 \pmod n$ cuando $\gcd(M, n) = 1$. ✅

## 🛡️ ¿Por qué es seguro?

```mermaid
flowchart LR
    N["n (público)"] -- "factorizar 🐢" --> PQ["p, q"]
    PQ --> PHI["φ(n)"]
    PHI -- "inverso ⚡" --> D["d 🔒"]
    style N fill:#ddf4ff
    style D fill:#ffebe9
```

Para obtener $d$ hace falta $\varphi(n)$, y para $\varphi(n)$ hace falta **factorizar $n$**. Con $n$ de 2048 bits, eso es inviable hoy.

> [!CAUTION]
> **RSA "de libro de texto" no es seguro en la práctica.** En la vida real se usan esquemas de relleno (OAEP para cifrar, PSS para firmar) y librerías probadas. Nunca implementes tu propio RSA para producción.

---

[⬅️ Menú RSA](README.md) · [Siguiente: Ejemplo paso a paso ➡️](02-ejemplo-paso-a-paso.md)
