# 🔑 Cifrado simétrico

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Cifrados clásicos](03-cifrados-clasicos.md) · [Menú](README.md) · [Siguiente: Cifrado asimétrico ➡️](05-cifrado-asimetrico.md)

---

## 💡 La idea

Se usa **la misma clave** (pre-compartida) para cifrar y descifrar.

```mermaid
flowchart LR
    A["👩 Alice<br>texto plano"] -- "🔑 clave K" --> C["🔒 criptograma"]
    C -- "🔑 misma clave K" --> B["👨 Bob<br>texto plano"]
```

| ✅ Ventajas | ❌ Desventajas |
|:--|:--|
| **Rápido**, poco uso de CPU (ideal para VPN, discos, TLS) | Ambos deben tener la **misma clave** antes de comunicarse |
| Claves cortas (128-256 bits) | Distribuir claves es difícil: $n$ personas necesitan $\frac{n(n-1)}{2}$ claves |

$$
n = 10 \Rightarrow 45 \text{ claves} \qquad n = 100 \Rightarrow 4950 \text{ claves}
$$

> [!IMPORTANT]
> Longitud mínima recomendada de clave: **128 bits**.

---

## 🧱 Bloque vs. flujo

| Tipo | Cómo cifra | Ejemplo |
|:--|:--|:--|
| **Por bloques** | Bloques de longitud fija (64 o 128 bits) | DES (64), **AES (128)** |
| **De flujo** | Un byte o un bit a la vez; suele ser más rápido | RC4 (inseguro), SEAL, ChaCha20 |

## 📋 Algoritmos conocidos

| Algoritmo | Estado | Comentario |
|:--|:-:|:--|
| **DES** | ❌ obsoleto | Clave demasiado corta |
| **3DES** | ⚠️ evitar | Repite DES tres veces; su retiro estaba previsto para 2023 |
| **AES** | ✅ recomendado | Claves de 128, 192 o 256 bits |
| **SEAL** | ✅ alternativa | Flujo, clave de 160 bits, poco uso de CPU |
| **RC4** | ❌ inseguro | Múltiples vulnerabilidades: **no usar** |

---

## 🧊 AES y los modos de operación

AES cifra **siempre 16 bytes (128 bits)**. Un mensaje real se divide en bloques… y **cómo** se encadenan importa mucho.

### ❌ ECB: cada bloque por separado

**Bloques iguales → criptogramas iguales.** Se filtran patrones (el famoso "pingüino" de Linux sigue viéndose cifrado).

### ✅ CBC: cada bloque depende del anterior

$$
C_i = E_K(P_i \oplus C_{i-1}) \qquad C_0 = IV
$$

- El primer bloque usa un **vector de inicialización (IV)** de 16 bytes aleatorios.
- El IV **no es secreto**, pero debe ser **impredecible** y **no repetirse** con la misma clave.
- Efecto: **el mismo mensaje produce criptogramas distintos** cada vez.

---

## 🧩 Relleno (padding) PKCS#7

Si faltan $N$ bytes para completar el bloque, se agregan **$N$ bytes con el valor $N$**.

**Ejemplo:** `HOLA CLASE` tiene 10 bytes → faltan 6 → se agregan seis bytes `06`:

```
48 4f 4c 41 20 43 4c 41 53 45 06 06 06 06 06 06
H  O  L  A     C  L  A  S  E  └──── relleno ────┘
```

> [!NOTE]
> Si el mensaje ya mide 16 bytes, se agrega un **bloque completo** de `10` (16 en hex). Así el receptor siempre sabe cuánto quitar. Por eso el criptograma **nunca es más corto** que el mensaje.

---

## ✅ Cifrar no basta: integridad con HMAC

El cifrado impide **leer**, pero no impide **modificar**. En CBC, cambiar un byte del IV cambia de forma **predecible** el descifrado (**maleabilidad**).

**Solución:** HMAC-SHA256 con una **clave independiente**.

```mermaid
flowchart LR
    M["mensaje"] --> E["cifrar (AES)"] --> C["criptograma"] --> H["HMAC-SHA256"] --> T["etiqueta"]
    C --> S["enviar criptograma + etiqueta"]
    T --> S
```

- **Cifrar primero, autenticar después** → el receptor **verifica la etiqueta antes de descifrar**.
- SHA-256 produce **32 bytes = 256 bits = 64 caracteres hexadecimales**.
- HMAC da **integridad + autenticidad** (solo quien tiene la clave genera etiquetas válidas), pero **no** no repudio.

---

## 🔐 De la contraseña a la clave: PBKDF2

Una **contraseña** no es una **clave**: la clave son bytes aleatorios de longitud exacta.

$$
\text{clave} = \text{PBKDF2}(\text{contraseña},\ \text{salt},\ \text{iteraciones})
$$

| Elemento | Para qué sirve |
|:--|:--|
| **Salt** (aleatorio, público, distinto por mensaje) | Impide tablas precalculadas: misma contraseña → claves distintas |
| **Iteraciones** (ej. 600 000) | Cada intento del atacante cuesta caro (*key stretching*) |

> Misma contraseña + mismo salt → **misma clave** (reproducible). Cambiar una sola letra → clave totalmente distinta.

---

## 📦 Fernet: todo junto

Fernet (librería `cryptography`) **no inventa criptografía**: empaqueta AES-128-CBC + PKCS#7 + HMAC-SHA256 + IV aleatorio + timestamp. Clave de **32 bytes**: 16 para HMAC y 16 para AES.

→ Práctica completa en [Fernet en Python](06-fernet-en-python.md).

### Límites de Fernet

- No oculta el **tamaño** del mensaje ni **cuándo** se cifró.
- Carga todo en memoria: no sirve para archivos enormes.
- Los diseños actuales usan **AEAD**: AES-GCM, ChaCha20-Poly1305.
- Sigue el problema de fondo: **ambos necesitan la misma clave** → motiva el [cifrado asimétrico](05-cifrado-asimetrico.md).

---

[⬅️ Anterior: Cifrados clásicos](03-cifrados-clasicos.md) · [Menú](README.md) · [Siguiente: Cifrado asimétrico ➡️](05-cifrado-asimetrico.md)
