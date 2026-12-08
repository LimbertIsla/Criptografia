# 🔐 03. Cifrado Playfair

**Autor: Limbert M. Isla · Área: Ciberseguridad**

## 1. ¿Qué es Playfair?

Playfair es un cifrado de sustitución por pares de letras. A diferencia de César, que cifra una letra a la vez, Playfair toma dos letras juntas (un dígrafo) y las transforma mediante una matriz de 5 filas por 5 columnas.

Se atribuye su invención a Charles Wheatstone en 1854 y su difusión a Lord Playfair.

## 2. Preparar el alfabeto y la matriz

Playfair necesita 25 casillas. En este manual:

- I y J comparten una casilla; se escribe I en lugar de J.
- Se elimina la Ñ.
- Se escribe primero la palabra clave sin repetir letras.
- Luego se agregan las letras restantes en orden alfabético.

### Ejercicio resuelto 1: construir la matriz con la clave PYTHON

**Paso 1.** Escribimos la clave y quitamos letras repetidas.

`PYTHON` → P, Y, T, H, O, N

**Paso 2.** Completamos con las letras restantes del alfabeto de Playfair.

Alfabeto: `ABCDEFGHIKLMNOPQRSTUVWXYZ`

Quitando P, Y, T, H, O, N, quedan: A, B, C, D, E, F, G, I, K, L, M, Q, R, S, U, V, W, X, Z.

**Paso 3.** Llenamos la matriz por filas.

| | Columna 1 | Columna 2 | Columna 3 | Columna 4 | Columna 5 |
|---|---|---|---|---|---|
| Fila 1 | P | Y | T | H | O |
| Fila 2 | N | A | B | C | D |
| Fila 3 | E | F | G | I | K |
| Fila 4 | L | M | Q | R | S |
| Fila 5 | U | V | W | X | Z |

Esta matriz es la clave de cifrado.

## 3. Preparar el mensaje en pares

Reglas de preparación más comunes:

1. Quitar espacios, tildes y signos.
2. Convertir J en I.
3. Separar el texto en pares.
4. Si un par tiene dos letras iguales, insertar una X entre ellas y volver a formar pares.
5. Si queda una letra sola al final, añadir X.

### Ejercicio resuelto 2: preparar `BALLOON`

Texto sin espacios: `BALLOON`

- BA: letras diferentes, se conserva.
- LL: son iguales, se inserta X después de la primera L.
- Se continúa desde la segunda L.

Resultado preparado: `BA LX LO ON` → `BALXLOON`.

Pares: `BA | LX | LO | ON`.

## 4. Las tres reglas de cifrado

### Regla 1: misma fila

Si las dos letras están en la misma fila, cada una se reemplaza por la letra que está inmediatamente a su derecha. Si está en la última columna, se vuelve a la primera.

### Regla 2: misma columna

Si las dos letras están en la misma columna, cada una se reemplaza por la letra que está debajo. Si está en la última fila, se vuelve a la primera.

### Regla 3: rectángulo

Si las letras están en filas y columnas distintas, forman las esquinas de un rectángulo. Cada letra se reemplaza por la que está en su misma fila, pero en la columna de la otra letra.

**No se intercambian las filas:** cada símbolo conserva su fila y cambia a la columna de la otra letra.

## 5. Ejercicio resuelto 3: cifrar `BA LX LO ON`

Usamos la matriz PYTHON anterior.

### Par 1: BA

- B está en fila 2, columna 3.
- A está en fila 2, columna 2.
- Están en la misma fila.
- Nos movemos una casilla a la derecha: B→C y A→B.

`BA` → `CB`.

### Par 2: LX

- L está en fila 4, columna 1.
- X está en fila 5, columna 4.
- Forman un rectángulo.
- L toma la columna de X: fila 4, columna 4 = R.
- X toma la columna de L: fila 5, columna 1 = U.

`LX` → `RU`.

### Par 3: LO

- L está en fila 4, columna 1.
- O está en fila 1, columna 5.
- Forman un rectángulo.
- L toma columna 5 de su fila: S.
- O toma columna 1 de su fila: P.

`LO` → `SP`.

### Par 4: ON

- O está en fila 1, columna 5.
- N está en fila 2, columna 1.
- Forman un rectángulo.
- O toma columna 1 de su fila: P.
- N toma columna 5 de su fila: D.

`ON` → `PD`.

<badge color="success">Resultado</badge>

`BALXLOON` → `CBRUSPPD`

## 6. ¿Cómo se descifra?

Se aplican las reglas inversas:

- Misma fila: mover una casilla a la izquierda.
- Misma columna: mover una casilla hacia arriba.
- Rectángulo: se usa la misma regla del rectángulo, intercambiando las columnas.

Ejemplo: `CB` está en la misma fila. Retrocedemos:
- C→B
- B→A
Recuperamos `BA`.

## 7. Código Python completo

```python
ALFABETO = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def crear_matriz(clave):
    clave = "".join(c for c in clave.upper() if c.isalpha())
    clave = clave.replace("J", "I")
    letras = []
    for c in clave + ALFABETO:
        if c in ALFABETO and c not in letras:
            letras.append(c)
    return [letras[i:i+5] for i in range(0, 25, 5)]

def preparar(texto):
    t = "".join(c for c in texto.upper() if c.isalpha())
    t = t.replace("J", "I")
    pares = []
    i = 0
    while i < len(t):
        a = t[i]
        if i + 1 >= len(t):
            b = "X"
            i += 1
        elif t[i] == t[i+1]:
            b = "X"
            i += 1
        else:
            b = t[i+1]
            i += 2
        pares.append(a+b)
    return pares

def localizar(matriz, letra):
    for fila in range(5):
        for col in range(5):
            if matriz[fila][col] == letra:
                return fila, col
    raise ValueError("Letra no encontrada")

def playfair(texto, clave, descifrar=False):
    matriz = crear_matriz(clave)
    pares = preparar(texto) if not descifrar else [
        texto[i:i+2] for i in range(0, len(texto), 2)
    ]
    salida = ""
    for par in pares:
        a, b = par
        fa, ca = localizar(matriz, a)
        fb, cb = localizar(matriz, b)

        if fa == fb:  # misma fila
            paso = -1 if descifrar else 1
            salida += matriz[fa][(ca+paso) % 5]
            salida += matriz[fb][(cb+paso) % 5]
        elif ca == cb:  # misma columna
            paso = -1 if descifrar else 1
            salida += matriz[(fa+paso) % 5][ca]
            salida += matriz[(fb+paso) % 5][cb]
        else:  # rectángulo
            salida += matriz[fa][cb]
            salida += matriz[fb][ca]
    return salida

cifrado = playfair("BALLOON", "PYTHON")
print(cifrado)  # CBRUSPPD
print(playfair(cifrado, "PYTHON", descifrar=True))
```

> Nota: el descifrado recupera el texto preparado. Las X de relleno deben retirarse interpretando el contexto; no siempre se puede saber automáticamente si una X pertenecía al mensaje original.

## 8. Debilidad de Playfair

Como cifra pares de letras, el análisis se concentra en la frecuencia de dígrafos (pares), no solo en letras individuales. No es seguro para uso moderno.

## 🧠 Practica

Con la misma matriz PYTHON:

1. Cifra `HI`.
2. Cifra `NO`.
3. Explica qué regla se aplica a `BA`.
4. ¿Por qué I y J comparten casilla?

<details><summary>Ver soluciones</summary>

1. H está fila 1 col. 4; I fila 3 col. 4: misma columna. H baja a C; I baja a R. Resultado `CR`.
2. N fila 2 col. 1 y O fila 1 col. 5: rectángulo. Resultado `DP`.
3. Misma fila: se desplaza cada letra a la derecha.
4. La matriz tiene 25 casillas y el alfabeto latino sin Ñ tiene 26 letras; se combinan I/J.

</details>
