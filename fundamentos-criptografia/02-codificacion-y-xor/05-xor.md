# ⊕ XOR: la operación de la criptografía

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Enteros ↔ bytes](04-enteros-y-bytes.md) · [Menú](README.md) · [Siguiente: Cómo reconocer formatos ➡️](06-como-reconocer.md)

---

## 💡 Tabla de verdad

**XOR ("o exclusivo")** da 1 cuando los bits son **distintos**.

| $A$ | $B$ | $A \oplus B$ |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

En Python el operador es `^`.

## 🧮 XOR de dos bytes (bit a bit)

$$
\texttt{c} \oplus \texttt{K} = 99 \oplus 75
$$

| | Bits | Hex |
|:--|:-:|:-:|
| `c` = 99 | `01100011` | `63` |
| `K` = 75 | `01001011` | `4b` |
| **XOR** | **`00101000`** | **`28`** |

```python
99 ^ 75          # 40 = 0x28
```

---

## 🔑 Las 4 propiedades (memorízalas)

| Propiedad | Fórmula | Significado |
|:--|:--|:--|
| **Conmutativa** | $A \oplus B = B \oplus A$ | El orden no importa |
| **Asociativa** | $A \oplus (B \oplus C) = (A \oplus B) \oplus C$ | Los paréntesis no importan |
| **Identidad** | $A \oplus 0 = A$ | XOR con cero no cambia nada |
| **Autoinverso** | $A \oplus A = 0$ | Algo con sí mismo se anula |

### 🎁 Consecuencia: cifrar y descifrar es lo mismo

$$
C = P \oplus K \quad\Longrightarrow\quad C \oplus K = P \oplus \underbrace{K \oplus K}_{0} = P
$$

Y si conoces texto plano y cifrado, obtienes la clave:

$$
C \oplus P = (P \oplus K) \oplus P = K
$$

> [!IMPORTANT]
> Esta última línea es el **ataque de texto plano conocido**: como toda bandera empieza con `crypto{`, siempre conoces los 7 primeros bytes del texto plano.

---

## 🧰 Las cuatro formas de usar XOR

### 1. Con una máscara de la misma longitud (one-time pad)

```python
cifrado = bytes(p ^ k for p, k in zip(texto, mascara))
```

Si la máscara es **aleatoria, tan larga como el mensaje y se usa una sola vez**, es irrompible. Si se reutiliza, cae.

### 2. Con un solo byte

```python
cifrado = bytes(b ^ 0x2a for b in texto)
```

Solo hay **256** claves posibles → **fuerza bruta**: probar todas y quedarse con la que da algo con sentido.

### 3. Con una clave corta repetida

```python
cifrado = bytes(b ^ clave[i % len(clave)] for i, b in enumerate(texto))
```

Es un Vigenère en binario. Con texto plano conocido (`crypto{`) se recupera la clave y se ve su **periodo**.

### 4. Con la posición

```python
cifrado = bytes(b ^ i for i, b in enumerate(texto))
```

No hay clave secreta: basta repetir la operación. `enumerate()` da a la vez el índice `i` y el byte `b`.

---

## 🔗 Cadenas de XOR (análisis en papel)

> Se publica: $K_1$, $\ K_1 \oplus K_2$, $\ K_2 \oplus K_3$ y $F \oplus K_3$. ¿Cómo obtener la bandera $F$?

**Paso 1 · Aislar $K_3$** combinando las tres primeras:

$$
K_1 \oplus (K_1 \oplus K_2) \oplus (K_2 \oplus K_3)
= \underbrace{K_1 \oplus K_1}_{0} \oplus \underbrace{K_2 \oplus K_2}_{0} \oplus K_3 = K_3
$$

**Paso 2 · Quitar $K_3$ a la bandera:**

$$
(F \oplus K_3) \oplus K_3 = F
$$

> [!TIP]
> **Método:** escribe qué claves contiene cada valor y combina hasta que cada clave aparezca un **número par** de veces (se anulan), salvo la que buscas.

---

## 🐍 Funciones listas

En [`03-python/herramientas.py`](../03-python/herramientas.py): `xor_bytes()`, `xor_un_byte()`, `xor_repetido()`.

---

[⬅️ Anterior: Enteros ↔ bytes](04-enteros-y-bytes.md) · [Menú](README.md) · [Siguiente: Cómo reconocer formatos ➡️](06-como-reconocer.md)
