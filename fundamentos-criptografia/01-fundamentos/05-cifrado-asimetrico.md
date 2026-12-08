# 🔐 Cifrado asimétrico (clave pública)

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Cifrado simétrico](04-cifrado-simetrico.md) · [Menú](README.md) · [Siguiente: Fernet en Python ➡️](06-fernet-en-python.md)

---

## 💡 La idea

Cada persona tiene un **par de claves**:

| Clave | ¿Se comparte? |
|:--|:--|
| 🔓 **Pública** | Sí, con todo el mundo |
| 🔒 **Privada** | Nunca |

Lo que cifra una, solo lo descifra la otra. Y la privada **no se puede calcular** a partir de la pública en un tiempo razonable.

---

## 🔒 Uso 1: Confidencialidad

$$
\text{Clave pública (cifrar)} + \text{Clave privada (descifrar)} = \textbf{Confidencialidad}
$$

```mermaid
sequenceDiagram
    participant A as 👩 Alice
    participant B as 👨 Bob
    A->>B: ¿Me das tu clave pública?
    B->>A: 🔓 Clave pública de Bob
    Note over A: Cifra con la PÚBLICA de Bob
    A->>B: 📨 Mensaje cifrado
    Note over B: Descifra con su PRIVADA 🔒
    Note over A,B: Solo Bob tiene su privada → solo Bob puede leerlo
```

> [!WARNING]
> Si la clave privada se ve comprometida, hay que **generar un nuevo par** y reemplazarlo.

## 🪪 Uso 2: Autenticación

$$
\text{Clave privada (cifrar)} + \text{Clave pública (descifrar)} = \textbf{Autenticación}
$$

```mermaid
sequenceDiagram
    participant A as 👩 Alice
    participant B as 👨 Bob
    Note over A: Cifra con SU PRIVADA 🔒
    A->>B: 📨 Mensaje firmado
    Note over B: Descifra con la PÚBLICA de Alice 🔓
    Note over B: Si funciona → solo Alice pudo haberlo hecho
```

Como solo Alice tiene su privada, el mensaje **solo pudo venir de ella** → autenticación (y base de la **firma digital** y del **no repudio**).

---

## 🧭 ¿Qué clave uso?

| Quiero… | Cifro con… | Descifra con… |
|:--|:--|:--|
| Que **solo Bob** lo lea | 🔓 pública **de Bob** | 🔒 privada de Bob |
| Demostrar que **yo** lo envié | 🔒 **mi** privada | 🔓 mi pública |

---

## 📋 Algoritmos

| Algoritmo | Longitud de clave | Se basa en… |
|:--|:--|:--|
| **Diffie-Hellman** | 512 – 4096 | Difícil hallar el exponente (logaritmo discreto). Sirve para **acordar** una clave. |
| **DSA / DSS** | 512 – 1024 | Firmas digitales. Verificación 10-40 veces más lenta que RSA. |
| **RSA** | 512 – 2048 (hoy ≥ 2048) | Dificultad de **factorizar** números enormes. |
| **ElGamal** | 512 – 1024 | Basado en DH. El cifrado ocupa ~el **doble** que el mensaje. |
| **Curvas elípticas** | 224 o más | Misma seguridad con claves mucho más cortas. |

> [!IMPORTANT]
> Claves **≥ 2048 bits** se consideran confiables; **1024 o menos**, insuficientes.

**Protocolos que lo usan:** IKE (VPN con IPsec) · TLS (antes SSL) · SSH.

---

## ⚖️ Simétrico vs. asimétrico

| | 🔑 Simétrico | 🔐 Asimétrico |
|:--|:--|:--|
| Claves | Una, compartida | Par pública/privada |
| Velocidad | ⚡ Rápido | 🐢 Mucho más lento |
| Longitud típica | 128 – 256 bits | 2048 – 4096 bits |
| Distribución de claves | Difícil: $\frac{n(n-1)}{2}$ | Fácil: la pública se publica |
| Uso típico | Cifrar **grandes volúmenes** | Intercambio de claves y **firmas** |

> [!TIP]
> **En la práctica se combinan (cifrado híbrido):** el asimétrico intercambia una clave secreta y el simétrico cifra los datos. Así funciona HTTPS.

---

[⬅️ Anterior: Cifrado simétrico](04-cifrado-simetrico.md) · [Menú](README.md) · [Siguiente: Fernet en Python ➡️](06-fernet-en-python.md)
