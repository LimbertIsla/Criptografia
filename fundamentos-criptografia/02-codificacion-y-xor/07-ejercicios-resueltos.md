# ✅ Ejercicios resueltos · Codificación y XOR

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Menú](README.md) · [Ejercicios propuestos ➡️](08-ejercicios-propuestos.md)

---

Cada ejercicio sigue el mismo método:

| Paso | Pregunta |
|:-:|:--|
| 🔍 **1. Identificar** | ¿Qué formato tengo? (ver [Cómo reconocer](06-como-reconocer.md)) |
| 🧠 **2. Planear** | ¿Qué capas se aplicaron y en qué orden las quito? |
| ✍️ **3. Resolver a mano** | Al menos los primeros bytes, para entender |
| 🐍 **4. Programar** | El script completo |
| ✅ **5. Verificar** | ¿Empieza con `crypto{` y termina con `}`? |

> [!NOTE]
> Todos los ejemplos usan solo la librería estándar:
> ```python
> import base64
> ```

---

## 🔹 R1 · Intercalar dos listas de ordinales

> Los caracteres en posición par e impar de una bandera se guardaron en listas separadas:
> `pares = [99, 121, 116, 123, 107]` · `impares = [114, 112, 111, 111, 125]`

**🔍 Identificar:** números entre 32 y 126 → **ordinales ASCII**. `99` = `c` → huele a `crypto{`.

**✍️ A mano:** se alterna pares, impares, pares, impares…

| Posición | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Número | 99 | 114 | 121 | 112 | 116 | 111 | 123 | 111 | 107 | 125 |
| Carácter | c | r | y | p | t | o | { | o | k | } |

**🐍 Código:**

```python
pares   = [99, 121, 116, 123, 107]
impares = [114, 112, 111, 111, 125]

resultado = [0] * (len(pares) + len(impares))
resultado[0::2] = pares
resultado[1::2] = impares
print(bytes(resultado).decode())
```

✅ **Bandera:** `crypto{ok}`

---

## 🔹 R2 · Hexadecimal con los bytes al revés

> `7d69687b6f7470797263` — los bytes se escribieron en orden inverso.

**🔍 Identificar:** solo `0-9a-f`, longitud par → **hex**. Empieza con `7d` = `}` → confirma que está al revés.

**🧠 Plan:** hex → bytes → **invertir los bytes** (no la cadena).

**✍️ A mano:**

| Hex | `7d` | `69` | `68` | `7b` | `6f` | `74` | `70` | `79` | `72` | `63` |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Carácter | } | i | h | { | o | t | p | y | r | c |

Leyendo de derecha a izquierda: `crypto{hi}`

**🐍 Código:**

```python
datos = bytes.fromhex("7d69687b6f7470797263")
print(datos[::-1].decode())
```

✅ **Bandera:** `crypto{hi}`

> [!WARNING]
> `"7d69…"[::-1]` invierte **caracteres**: `7d` se volvería `d7` y saldría basura.

---

## 🔹 R3 · De Base64 a hexadecimal

> `Y3J5cHRve2I2NH0=` — entrega la bandera y su representación hexadecimal.

**🔍 Identificar:** mayúsculas, minúsculas, dígitos, termina en `=`, longitud 16 (múltiplo de 4) → **Base64**. Empieza con `Y3J5cHRv` → `crypto`.

**✍️ A mano (primer bloque `Y3J5`):**

| Carácter | `Y` | `3` | `J` | `5` |
|:--|:-:|:-:|:-:|:-:|
| Índice | 24 | 55 | 9 | 57 |
| 6 bits | `011000` | `110111` | `001001` | `111001` |

Reagrupando de 8 en 8: `01100011 01110010 01111001` = 99, 114, 121 = `c r y` ✔

**🐍 Código:**

```python
datos = base64.b64decode("Y3J5cHRve2I2NH0=")
print(datos.decode())     # bandera
print(datos.hex())        # hexadecimal
```

✅ **Bandera:** `crypto{b64}` · **Hex:** `63727970746f7b6236347d`

---

## 🔹 R4 · Dos capas: Base64 dentro de hex

> Una bandera se codificó primero en Base64 y ese resultado en hexadecimal:
> `59334a3563485276657a4a3466513d3d`

**🔍 Identificar:** parece **hex**. Pero `59 33 4a 35` = `Y 3 J 5`… ¡son caracteres Base64!

**🧠 Plan:** las capas se quitan **en orden inverso**:

```mermaid
flowchart LR
    F["crypto{2x}"] -- "1. Base64" --> B["Y3J5cHRvezJ4fQ=="] -- "2. hex" --> H["59334a35..."]
    H -. "deshacer hex" .-> B
    B -. "deshacer Base64" .-> F
```

**✍️ A mano:**

| Hex | `59` | `33` | `4a` | `35` | `63` | `48` | … | `3d` | `3d` |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Carácter | Y | 3 | J | 5 | c | H | … | = | = |

**🐍 Código:**

```python
capa1 = bytes.fromhex("59334a3563485276657a4a3466513d3d")
print(capa1)                          # b'Y3J5cHRvezJ4fQ=='  ← sigue siendo texto: falta una capa
print(base64.b64decode(capa1).decode())
```

✅ **Base64 intermedio:** `Y3J5cHRvezJ4fQ==` · **Bandera:** `crypto{2x}`

---

## 🔹 R5 · Un entero gigante

> `1834476411135140261501`

**🔍 Identificar:** solo dígitos, muy largo → **entero** formado con los bytes.

**✍️ A mano:** `hex(1834476411135140261501)` = `0x63727970746f7b6e7d` → `63 72 79 70 74 6f 7b 6e 7d` = `crypto{n}`

**🐍 Código:**

```python
n = 1834476411135140261501
print(n.to_bytes((n.bit_length() + 7) // 8, "big").decode())
```

✅ **Bandera:** `crypto{n}`

---

## 🔹 R6 · XOR con una máscara (dos codificaciones distintas)

> `cifrado = 4facaf530f41a2664d0f` (hex) · `mascara = LN7WI3su2R4/cg==` (Base64)

**🔍 Identificar:** cada valor está en una codificación distinta.

**🧠 Plan:** **unificar** (llevar ambos a bytes) y **después** operar: $P = C \oplus M$ (autoinverso).

**✍️ A mano (primer byte):**

$$
\texttt{4f} \oplus \texttt{2c} = 01001111 \oplus 00101100 = 01100011 = 99
$$

→ `c` ✔ (`LN7W…` decodificado empieza con el byte `2c`)

**🐍 Código:**

```python
c = bytes.fromhex("4facaf530f41a2664d0f")
m = base64.b64decode("LN7WI3su2R4/cg==")
print(bytes(x ^ y for x, y in zip(c, m)).decode())
```

✅ **Bandera:** `crypto{xr}`

---

## 🔹 R7 · Cada byte XOR su posición

> `63737b73706a7d6e6c7177` — cada byte se XORó con su índice (0, 1, 2…).

**🧠 Plan:** volver a hacer XOR con el mismo índice: $(P_i \oplus i) \oplus i = P_i$.

**✍️ A mano:**

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Cifrado | 99 | 115 | 123 | 115 | 112 | 106 | 125 | 110 | 108 | 113 | 119 |
| $\oplus\, i$ | 99 | 114 | 121 | 112 | 116 | 111 | 123 | 105 | 100 | 120 | 125 |
| Carácter | c | r | y | p | t | o | { | i | d | x | } |

(El primer byte no cambia: $A \oplus 0 = A$.)

**🐍 Código:**

```python
c = bytes.fromhex("63737b73706a7d6e6c7177")
print(bytes(b ^ i for i, b in enumerate(c)).decode())
```

✅ **Bandera:** `crypto{idx}`

---

## 🔹 R8 · Cadena de claves (análisis en papel)

> ```
> K1        = e7eee7615ef35f30e49b48
> K1 ^ K2   = c9fb2d860ef47f2ef6fa33
> K2 ^ K3   = 21f86d063470b6e1104a91
> F  ^ K3   = 6c9fde911018ed876d5997
> ```

**🧠 Análisis en papel:** necesito $K_3$ para limpiar la última línea.

| Valor | Contiene |
|:--|:--|
| $K_1$ | $K_1$ |
| $K_1 \oplus K_2$ | $K_1, K_2$ |
| $K_2 \oplus K_3$ | $K_2, K_3$ |
| **XOR de las tres** | $K_1$ (×2), $K_2$ (×2), $K_3$ (×1) → **solo queda $K_3$** |

$$
K_3 = K_1 \oplus (K_1 \oplus K_2) \oplus (K_2 \oplus K_3) \qquad F = (F \oplus K_3) \oplus K_3
$$

**✍️ A mano (primer byte):** $\texttt{e7} \oplus \texttt{c9} \oplus \texttt{21} = \texttt{0f}$ → $\texttt{6c} \oplus \texttt{0f} = \texttt{63}$ = `c` ✔

**🐍 Código:**

```python
x = lambda a, b: bytes(i ^ j for i, j in zip(a, b))
k1   = bytes.fromhex("e7eee7615ef35f30e49b48")
k12  = bytes.fromhex("c9fb2d860ef47f2ef6fa33")
k23  = bytes.fromhex("21f86d063470b6e1104a91")
fk3  = bytes.fromhex("6c9fde911018ed876d5997")

k3 = x(x(k1, k12), k23)
print(x(fk3, k3).decode())
```

✅ **Bandera:** `crypto{xor}`

---

## 🔹 R9 · Fuerza bruta de un byte sobre Base64

> La bandera se codificó en Base64 y luego **cada carácter** se XORó con un mismo byte secreto:
> `7319601f4962785c4f185e13`

**🧠 Plan:** solo hay **256** bytes posibles → probar todos. ¿Cómo saber cuál es el correcto? **Encadenando dos filtros:**

1. El resultado debe ser un **Base64 válido**.
2. Su decodificación debe **empezar con `crypto{` y terminar con `}`**.

**🐍 Código:**

```python
import base64, binascii

c = bytes.fromhex("7319601f4962785c4f185e13")
for k in range(256):
    candidato = bytes(b ^ k for b in c)
    try:
        texto = base64.b64decode(candidato, validate=True)   # filtro 1
    except binascii.Error:
        continue
    if texto.startswith(b"crypto{") and texto.endswith(b"}"):  # filtro 2
        print(k, hex(k), candidato, texto)
```

**🔎 ¿Por qué dos filtros?** Con solo el filtro 1 pasan **2 claves** (`0x2a` y `0x2b`): ambas producen Base64 válido. Solo `0x2a` da algo que empieza con `crypto{`.

✅ **Byte secreto:** `42` (`0x2a`) · **Base64:** `Y3J5cHRve2t9` · **Bandera:** `crypto{k}`

---

## 🔹 R10 · XOR con clave corta repetida

> `70453b63432d6845276352367a532d6e` — XOR con una clave corta repetida; no se conoce ni la clave ni su longitud.

**🧠 Plan:** **texto plano conocido**: los 7 primeros bytes son `crypto{`. Como $K = C \oplus P$:

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Cifrado | `70` | `45` | `3b` | `63` | `43` | `2d` | `68` |
| Plano | `c` `63` | `r` `72` | `y` `79` | `p` `70` | `t` `74` | `o` `6f` | `{` `7b` |
| **Clave** | **`13`** | **`37`** | **`42`** | **`13`** | **`37`** | **`42`** | **`13`** |

La clave `13 37 42` se **repite cada 3 posiciones** → longitud 3.

**🐍 Código:**

```python
c = bytes.fromhex("70453b63432d6845276352367a532d6e")
conocido = b"crypto{"
k7 = bytes(a ^ b for a, b in zip(c, conocido))
print(k7.hex())                    # 13374213374213 → periodo 3

clave = k7[:3]
print(bytes(b ^ clave[i % 3] for i, b in enumerate(c)).decode())
```

✅ **Clave:** `133742` · **Bandera:** `crypto{repetido}`

---

[⬅️ Menú](README.md) · [Ejercicios propuestos ➡️](08-ejercicios-propuestos.md)
