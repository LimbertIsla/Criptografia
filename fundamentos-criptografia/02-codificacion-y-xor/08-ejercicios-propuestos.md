# ✍️ Ejercicios propuestos · Codificación y XOR

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Ejercicios resueltos](07-ejercicios-resueltos.md) · [Menú](README.md)

---

> [!IMPORTANT]
> **Formato de bandera:** `crypto{texto_en_minusculas}`. Te sirve para comprobar tu solución y, en los retos de XOR, como **texto plano conocido**.
>
> Entrega un script de Python por ejercicio. Los resultados están al final, **intenta resolverlos antes de mirar**.

---

## 🟢 Nivel 1 · Codificación

### Ejercicio 1 · Tres listas

Al guardar una bandera, el carácter de la posición $i$ se guardó en la lista número $i \bmod 3$. Reconstruye la cadena.

```python
lista_0 = [99, 112, 123, 101, 108, 116, 95, 95, 99, 116]
lista_1 = [114, 116, 116, 115, 105, 97, 117, 115, 114, 111]
lista_2 = [121, 111, 114, 95, 115, 115, 110, 101, 101, 125]
```

> 💡 **Pista:** `lista_0` va en las posiciones 0, 3, 6…; `lista_1` en 1, 4, 7…; `lista_2` en 2, 5, 8… Usa `resultado[r::3]`.

### Ejercicio 2 · Bloques al revés

Los bytes de una bandera se dividieron en **bloques de 4 bytes** y se publicó el **orden de los bloques invertido** (el contenido de cada bloque está bien).

```
7665737d6c5f726565735f616c6f7175746f7b6263727970
```

> 💡 **Pista:** pasa a bytes, corta en bloques de 4 (`datos[i:i+4]`), invierte la **lista de bloques** y únelos con `b"".join(...)`. No inviertas byte por byte.

### Ejercicio 3 · De binario a Base64

Convierte el binario en la bandera y entrega también su representación en **Base64**.

```
01100011 01110010 01111001 01110000 01110100 01101111 01111011 01100010
01101001 01110100 01110011 01011111 01100001 01011111 01110100 01100101
01111000 01110100 01101111 01111101
```

> 💡 **Pista:** `int("01100011", 2)` → 99.

### Ejercicio 4 · Tres capas

Una bandera pasó por **tres** codificaciones: primero Base64, luego hexadecimal y al final otra vez Base64. Recupérala e indica las **dos cadenas intermedias**.

```
NTkzMzRhMzU2MzQ4NTI3NjY1MzM1Mjc5NWE1ODRlNjY1OTMyNDY3NzU5NTg0ZTY2NWE0NzU2NjY1OTMyMzk2YjYxNTc1YTcwNTkzMjQ2NmE2MTU3Mzk3NTY2NTEzZDNk
```

> 💡 **Pista:** después de cada paso, mira si el resultado sigue siendo texto imprimible: eso indica que falta otra capa.

### Ejercicio 5 · Un solo entero

La bandera completa se convirtió en un entero (bytes concatenados en hex e interpretados en base 10). Recupérala y entrega también su hexadecimal.

```
624239975241694161860829505275110502702693732785066408699261
```

---

## 🟡 Nivel 2 · XOR

### Ejercicio 6 · Máscara en hexadecimal

Una bandera se cifró con XOR usando una máscara aleatoria de su misma longitud. Esta vez el **cifrado está en Base64** y la **máscara en hexadecimal**.

```
cifrado = X9FNAqOUmhdgWlvyQIdans40o+XKyw==
mascara = 3ca33472d7fbe17a0129389332e605fba06bcb80b2b6
```

### Ejercicio 7 · Índice por tres

Cada byte de la bandera se XORó con **tres veces su posición**: el byte $i$ con $(3 \cdot i) \bmod 256$.

```
63717f797860697c767f774241785a42426c424b594c3f
```

> 💡 **Pista:** `bytes(b ^ (3 * i % 256) for i, b in enumerate(c))`

### Ejercicio 8 · Tres claves encadenadas

Se generaron tres claves aleatorias de la misma longitud que la bandera y se publicó:

```
K1 ^ K2    = 88d1db137c636a8503f971678b4ea7c8ef77330173e2520de28c9c08a0791a
K2 ^ K3    = 7a16f1d9b42975ed150a70ec0444c3e21763ea1d9203fbc5f877685e960211
K3         = 32e084e75dd9f52088ffbd3163d24ae6072f00e72a657e3d1689b64f02a0fb
BANDERA ^ K1 = a355d75de1fc913cec69cfe58fb44fba9a48869ea5e7b691691c237d55a88d
```

Haz primero el **análisis en papel**: ¿qué combinación aísla $K_1$? Después recupera la bandera.

---

## 🔴 Nivel 3 · Romper XOR

### Ejercicio 9 · Un byte sobre hexadecimal

La bandera se convirtió a **hexadecimal**; cada carácter de esa cadena hex se XORó con **un mismo byte secreto**, y el resultado se publicó en **Base64**.

```
h4KGg4aIhoGGhYfXhtOHiYeEhomE14eDh4CH0IfXhNeGhIfUhNeHg4aIhoWHhIbV
```

Prueba los 256 valores. **Criterio de parada:** el resultado debe ser una cadena hex válida (`0-9a-f`) **y** su decodificación debe empezar con `crypto{` y terminar con `}`. Indica el byte secreto.

### Ejercicio 10 · Clave corta repetida

La bandera se cifró con XOR usando una clave corta que se repite. El resultado se publicó en **Base64**. No conoces ni la clave ni su longitud.

```
JgCLM+AqCZEv9TMXrSD7NwaTHOYgApc3/SETjw==
```

> 💡 **Pista:** usa `crypto{` como texto plano conocido y busca a partir de qué posición se **repiten** los bytes de la clave.

---

## 🏁 Resultados

<details>
<summary>▶️ Mostrar resultados (¡resuelve primero!)</summary>

| # | Bandera | Datos adicionales |
|:-:|:--|:--|
| 1 | `crypto{tres_listas_un_secreto}` | — |
| 2 | `crypto{bloques_al_reves}` | 6 bloques de 4 bytes |
| 3 | `crypto{bits_a_texto}` | Base64: `Y3J5cHRve2JpdHNfYV90ZXh0b30=` |
| 4 | `crypto{tres_capas_de_codificacion}` | Hex intermedio: `59334a35…513d3d` · Base64 intermedio: `Y3J5cHRve3RyZXNfY2FwYXNfZGVfY29kaWZpY2FjaW9ufQ==` |
| 5 | `crypto{un_entero_gigante}` | Hex: `63727970746f7b756e5f656e7465726f5f676967616e74657d` |
| 6 | `crypto{mascara_en_hex}` | — |
| 7 | `crypto{indice_por_tres}` | — |
| 8 | `crypto{tres_claves_encadenadas}` | $K_1 = (K_1 \oplus K_2) \oplus (K_2 \oplus K_3) \oplus K_3$ |
| 9 | `crypto{hex_bajo_un_byte}` | Byte secreto: **177** (`0xb1`) |
| 10 | `crypto{clave_corta_repetida}` | Clave: `4572f24394` (5 bytes) |

</details>

---

> [!TIP]
> **Docente:** para generar una versión nueva de esta práctica, cambia las banderas en [`03-python/generar_ejercicios.py`](../03-python/generar_ejercicios.py) y ejecútalo.

[⬅️ Ejercicios resueltos](07-ejercicios-resueltos.md) · [Menú](README.md)
