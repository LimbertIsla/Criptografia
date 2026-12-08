# 🧱 Bytes y ASCII: `ord()` y `chr()`

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Menú](README.md) · [Siguiente: Hexadecimal ➡️](02-hexadecimal.md)

---

## 1️⃣ Bit y byte

| Unidad | Qué es | Valores posibles |
|:--|:--|:--|
| **bit** | un 0 o un 1 | 2 |
| **byte** | 8 bits | $2^8 = 256$ → de **0 a 255** |

$$
01100011_2 = 0 \cdot 128 + 1 \cdot 64 + 1 \cdot 32 + 0 \cdot 16 + 0 \cdot 8 + 0 \cdot 4 + 1 \cdot 2 + 1 \cdot 1 = 99
$$

---

## 2️⃣ ASCII: cada carácter es un número

ASCII asigna a cada carácter un número de **0 a 127**. Los que más vas a usar:

| Carácter | Número | | Carácter | Número | | Carácter | Número |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| espacio | 32 | | `A` | 65 | | `a` | 97 |
| `0` | 48 | | `B` | 66 | | `b` | 98 |
| `9` | 57 | | `Z` | 90 | | `z` | 122 |
| `=` | 61 | | `_` | 95 | | `{` | **123** |
| `+` | 43 | | `/` | 47 | | `}` | **125** |

> [!TIP]
> **Trucos para memorizar:**
> - Minúscula = mayúscula + 32 (`A` = 65, `a` = 97).
> - Letras minúsculas: del 97 (`a`) al 122 (`z`).
> - Imprimibles: del **32 al 126**. Si ves números fuera de ese rango, no es texto (todavía).

### Las letras de `crypto{`

| `c` | `r` | `y` | `p` | `t` | `o` | `{` |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 99 | 114 | 121 | 112 | 116 | 111 | 123 |

¡Apréndelas! Si una lista empieza con `99, 114, 121…` ya sabes qué es.

---

## 3️⃣ `ord()` y `chr()`

```python
ord("c")      # 99   carácter → número
chr(99)       # 'c'  número → carácter

[ord(c) for c in "Hola"]          # [72, 111, 108, 97]
"".join(chr(n) for n in [72, 111, 108, 97])   # 'Hola'
```

---

## 4️⃣ `str` vs `bytes`

Python distingue **texto** (`str`) de **datos** (`bytes`). La criptografía **siempre trabaja con bytes**.

| | `str` | `bytes` |
|:--|:--|:--|
| Ejemplo | `"Hola"` | `b"Hola"` |
| Qué contiene | caracteres | números de 0 a 255 |
| `x[0]` | `'H'` | `72` |
| Conversión | `.encode("utf-8")` → | ← `.decode("utf-8")` |

```python
b = "Hola".encode("utf-8")   # b'Hola'
list(b)                       # [72, 111, 108, 97]
bytes([72, 111, 108, 97])     # b'Hola'
b.decode("utf-8")             # 'Hola'
```

> [!WARNING]
> **Tildes y ñ:** en UTF-8, `ñ` ocupa **2 bytes** (`c3 b1`). Por eso `len("Ñandú")` es 5 pero `len("Ñandú".encode())` es **7**.

---

## 📝 Ejemplo resuelto: listas separadas

> Los caracteres en posición **par** de `crypto{ok}` se guardaron en una lista y los de posición **impar** en otra.
> `pares = [99, 121, 116, 123, 107]` · `impares = [114, 112, 111, 111, 125]`

**Paso 1:** intercalar (la posición 0 es par):

| Posición | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Viene de | pares | impares | pares | impares | pares | impares | pares | impares | pares | impares |
| Número | 99 | 114 | 121 | 112 | 116 | 111 | 123 | 111 | 107 | 125 |
| `chr()` | c | r | y | p | t | o | { | o | k | } |

✅ **Resultado:** `crypto{ok}`

```python
pares   = [99, 121, 116, 123, 107]
impares = [114, 112, 111, 111, 125]

resultado = [None] * (len(pares) + len(impares))
resultado[0::2] = pares       # posiciones 0, 2, 4, ...
resultado[1::2] = impares     # posiciones 1, 3, 5, ...
print(bytes(resultado).decode())   # crypto{ok}
```

> [!TIP]
> `lista[inicio::paso]` toma un elemento cada `paso` posiciones. `[0::2]` = pares, `[1::2]` = impares, `[2::3]` = posiciones 2, 5, 8…

---

[⬅️ Menú](README.md) · [Siguiente: Hexadecimal ➡️](02-hexadecimal.md)
