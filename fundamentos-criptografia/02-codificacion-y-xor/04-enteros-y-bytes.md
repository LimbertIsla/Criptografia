# 🔟 Enteros ↔ bytes

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Base64](03-base64.md) · [Menú](README.md) · [Siguiente: XOR ➡️](05-xor.md)

---

## 💡 ¿Por qué convertir texto en un número?

Algoritmos como **RSA** no cifran texto: cifran **números** ($C = M^e \bmod n$). Por eso un mensaje se convierte en un entero gigante.

## ⚙️ Cómo funciona

1. Se ponen los bytes **uno tras otro en hexadecimal**.
2. Ese hex se interpreta como **un solo número**.

### 📝 Ejemplo: `Hi`

| Carácter | `H` | `i` |
|:--|:-:|:-:|
| Hex | `48` | `69` |

$$
\texttt{0x4869} = 4 \cdot 16^3 + 8 \cdot 16^2 + 6 \cdot 16 + 9 = 16384 + 2048 + 96 + 9 = 18537
$$

Equivalente pensando en bytes (base 256):

$$
\texttt{H} \cdot 256 + \texttt{i} = 72 \cdot 256 + 105 = 18537
$$

> [!NOTE]
> Esto se llama **big-endian**: el **primer** byte es el **más significativo** (como al escribir números normales: el primer dígito vale más).

---

## 🐍 En Python

```python
# bytes → entero
n = int.from_bytes(b"Hi", "big")          # 18537
n = int(b"Hi".hex(), 16)                  # 18537  (otra forma: hex → base 10)

# entero → bytes
n.to_bytes(2, "big")                      # b'Hi'  (hay que indicar cuántos bytes)

# ¿cuántos bytes? Se calcula con los bits:
longitud = (n.bit_length() + 7) // 8      # redondea hacia arriba
n.to_bytes(longitud, "big")               # b'Hi'
```

> [!TIP]
> `long_to_bytes(n)` y `bytes_to_long(b)` de la librería **PyCryptodome** (`from Crypto.Util.number import ...`) hacen lo mismo y calculan la longitud solos. Sin instalar nada, usa la fórmula de `bit_length()`.

---

## 📝 Ejemplo resuelto

> El entero `1834476411135140261501` es una bandera. Recupérala.

**Paso 1 · Entero → hex**

```python
hex(1834476411135140261501)    # '0x63727970746f7b6e7d'
```

**Paso 2 · Hex → bytes (de 2 en 2)**

| `63` | `72` | `79` | `70` | `74` | `6f` | `7b` | `6e` | `7d` |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| c | r | y | p | t | o | { | n | } |

✅ **Resultado:** `crypto{n}`

```python
n = 1834476411135140261501
n.to_bytes((n.bit_length() + 7) // 8, "big")    # b'crypto{n}'
```

---

## 🔍 ¿Cómo reconocerlo?

Un número **muy largo**, solo dígitos `0-9`. Si su `hex()` empieza con `63727970746f`, es una bandera `crypto…`.

> [!WARNING]
> Si una bandera se partió en **dos mitades** convertidas por separado, convierte **cada mitad** a bytes y concaténalas. No sumes los enteros.

---

[⬅️ Anterior: Base64](03-base64.md) · [Menú](README.md) · [Siguiente: XOR ➡️](05-xor.md)
