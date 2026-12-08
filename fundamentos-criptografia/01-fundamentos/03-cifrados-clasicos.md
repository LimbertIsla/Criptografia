# 🏛️ Cifrados clásicos

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Historia](02-historia.md) · [Menú](README.md) · [Siguiente: Cifrado simétrico ➡️](04-cifrado-simetrico.md)

---

## 1️⃣ Cifrado César

Cada letra se **desplaza** $k$ posiciones. Con el alfabeto español de **27 letras** (con Ñ):

| A | B | C | D | E | F | G | H | I | J | K | L | M | N | Ñ | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |

$$
C = (M + k) \bmod 27 \qquad\qquad M = (C - k) \bmod 27
$$

### 📝 Ejemplo: `CRIPTO` con $k = 3$

| Letra | C | R | I | P | T | O |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| $M$ | 2 | 18 | 8 | 16 | 20 | 15 |
| $M + 3$ | 5 | 21 | 11 | 19 | 23 | 18 |
| Cifrada | **F** | **U** | **L** | **S** | **W** | **R** |

✅ **Resultado:** `CRIPTO` → `FULSWR`

> [!NOTE]
> **¿Y un desplazamiento enorme?** Desplazar 800 es lo mismo que desplazar $800 \bmod 26 = 20$ (alfabeto inglés) o $800 \bmod 27 = 17$ (español). El módulo "da vueltas" al alfabeto.

**Debilidad:** solo hay 26 claves útiles → **fuerza bruta** en segundos.

---

## 2️⃣ Sustitución monoalfabética

Cada letra se reemplaza por otra (o un símbolo) según una regla fija, **siempre la misma**. César es un caso particular.

**Debilidad (Al-Kindi):** las **frecuencias** se conservan. Si la letra más repetida del criptograma es `X`, probablemente `X` = `E`.

---

## 3️⃣ Cifrado de Vigenère (polialfabético)

Usa una **palabra clave**: cada letra se desplaza según la letra de la clave que le toca. Alfabeto inglés (26 letras, A = 0 … Z = 25):

$$
C_i = (M_i + K_i) \bmod 26 \qquad\qquad M_i = (C_i - K_i) \bmod 26
$$

### 📝 Ejemplo: `HOLA MUNDO` con clave `PYTHON`

La clave se repite sobre las letras (los espacios no consumen clave):

| Texto | H | O | L | A | M | U | N | D | O |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $M$ | 7 | 14 | 11 | 0 | 12 | 20 | 13 | 3 | 14 |
| Clave | P | Y | T | H | O | N | P | Y | T |
| $K$ | 15 | 24 | 19 | 7 | 14 | 13 | 15 | 24 | 19 |
| $M + K$ | 22 | 38 | 30 | 7 | 26 | 33 | 28 | 27 | 33 |
| $\bmod 26$ | 22 | 12 | 4 | 7 | 0 | 7 | 2 | 1 | 7 |
| Cifrada | **W** | **M** | **E** | **H** | **A** | **H** | **C** | **B** | **H** |

✅ **Resultado:** `HOLA MUNDO` → `WMEH AHCBH`

> [!TIP]
> Observa: las dos **O** se cifraron distinto (**M** y **H**), y las **H** del criptograma vienen de letras diferentes. Eso **rompe el análisis de frecuencias simple**.

**Debilidad (Kasiski, 1863):** la clave se **repite**. Fragmentos repetidos en el criptograma están separados por múltiplos de la longitud de la clave → se averigua la longitud y se ataca cada columna como un César.

---

## 4️⃣ Escítala (transposición)

No cambia las letras, solo su **orden**: se escribe en filas alrededor del cilindro y se lee en columnas.

| | ¿Cambia letras? | ¿Cambia orden? | Frecuencias |
|:--|:-:|:-:|:--|
| Sustitución (César, Vigenère) | ✅ | ❌ | se desplazan a otras letras |
| Transposición (escítala) | ❌ | ✅ | **idénticas** al idioma |

---

## 🐍 En Python

```bash
python 03-python/cifrado_cesar.py
python 03-python/cifrado_vigenere.py
```

---

[⬅️ Anterior: Historia](02-historia.md) · [Menú](README.md) · [Siguiente: Cifrado simétrico ➡️](04-cifrado-simetrico.md)
