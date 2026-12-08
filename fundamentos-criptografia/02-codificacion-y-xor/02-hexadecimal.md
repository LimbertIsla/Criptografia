# 🟪 Hexadecimal (base 16)

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Bytes y ASCII](01-bytes-y-ascii.md) · [Menú](README.md) · [Siguiente: Base64 ➡️](03-base64.md)

---

## 💡 ¿Por qué hexadecimal?

Un byte (0-255) se escribe **siempre con 2 dígitos hex** (`00` a `ff`). Es la forma más cómoda de mostrar bytes que no son texto (claves, hashes, criptogramas).

| Decimal | 0 | 1 | … | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| **Hex** | 0 | 1 | … | 9 | **a** | **b** | **c** | **d** | **e** | **f** |

---

## 🔁 Conversión manual

### Hex → decimal

$$
\texttt{7d} = 7 \cdot 16 + 13 = 125
$$

→ `chr(125)` = `}`

$$
\texttt{63} = 6 \cdot 16 + 3 = 99
$$

→ `chr(99)` = `c`

### Decimal → hex

Dividir entre 16: el **cociente** es el primer dígito y el **residuo** el segundo.

$$
123 = 7 \cdot 16 + 11 \quad \to \quad \texttt{7b}
$$

→ `7b` es el carácter `{`

### Truco: cada dígito hex = 4 bits

| Hex | `6` | `3` |
|:--|:-:|:-:|
| Bits | `0110` | `0011` |

$$
\texttt{63} = 0110\,0011_2 = 99
$$

---

## 🐍 En Python

```python
"Hola".encode().hex()          # '486f6c61'      bytes → hex
bytes.fromhex("486f6c61")      # b'Hola'         hex → bytes
int("7d", 16)                  # 125             un número hex → entero
hex(125)                       # '0x7d'          entero → texto hex
f"{125:02x}"                   # '7d'            con 2 dígitos, sin '0x'
```

---

## ⚠️ Invertir: bytes sí, cadena hex no

Supón que los bytes de `crypto{hi}` se guardaron **en orden inverso**:

```
7d69687b6f7470797263
```

**✅ Forma correcta:** primero decodificar a bytes, **después** invertir.

| Hex (pares) | `7d` | `69` | `68` | `7b` | `6f` | `74` | `70` | `79` | `72` | `63` |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Decimal | 125 | 105 | 104 | 123 | 111 | 116 | 112 | 121 | 114 | 99 |
| Carácter | } | i | h | { | o | t | p | y | r | c |

Leído al revés: `crypto{hi}` ✅

```python
bytes.fromhex("7d69687b6f7470797263")[::-1]    # b'crypto{hi}'  ✅
```

**❌ Forma incorrecta:** invertir la **cadena** hex intercambia los dos dígitos de cada byte (`7d` → `d7`):

```python
bytes.fromhex("7d69687b6f7470797263"[::-1])    # b"6'\x97\x07G..."  ❌ basura
```

> [!IMPORTANT]
> Un byte son **dos** dígitos hex inseparables. Cualquier operación (invertir, dividir en bloques, XOR) se hace **sobre los bytes**, no sobre los caracteres del hex.

---

## 🔍 ¿Cómo reconocer hexadecimal?

- Solo contiene `0-9` y `a-f` (o `A-F`).
- Tiene **longitud par**.
- Si empieza con `63727970746f7b` → es `crypto{` 😉

---

[⬅️ Anterior: Bytes y ASCII](01-bytes-y-ascii.md) · [Menú](README.md) · [Siguiente: Base64 ➡️](03-base64.md)
