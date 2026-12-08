# 🔀 04. Transposición simple y doble

**Autor: Limbert M. Isla · Área: Ciberseguridad**

## 1. ¿Qué es transposición?

En una sustitución cambiamos las letras. En una transposición conservamos exactamente las mismas letras, pero las colocamos en otro orden.

Ejemplo sencillo:

`ROMA` → `AMOR`

No se reemplazó ninguna letra: solamente cambiaron sus posiciones.

## 2. Transposición simple por columnas

El procedimiento de este capítulo:

1. Quitar espacios y signos.
2. Escribir el texto por filas en una tabla con k columnas.
3. Leer la tabla por columnas, de arriba hacia abajo.
4. Si la última fila queda incompleta, se leen solamente las casillas que existen. En este ejercicio no añadiremos relleno.

La clave puede ser el número de columnas k. En otras variantes, una palabra clave determina el orden de las columnas.

## 3. Ejercicio resuelto 1: clave de 4 columnas

Mensaje: `ATAQUEALAMANECER`

Clave: 4 columnas.

Tiene 16 letras, por lo tanto ocupa exactamente 4 filas de 4 columnas.

**Paso 1. Escribir por filas.**

| Columna 1 | Columna 2 | Columna 3 | Columna 4 |
|---|---|---|---|
| A | T | A | Q |
| U | E | A | L |
| A | M | A | N |
| E | C | E | R |

**Paso 2. Leer por columnas, de arriba hacia abajo.**

- Columna 1: A U A E → `AUAE`
- Columna 2: T E M C → `TEMC`
- Columna 3: A A A E → `AAAE`
- Columna 4: Q L N R → `QLNR`

**Paso 3. Unir las columnas.**

`AUAE` + `TEMC` + `AAAE` + `QLNR`

<badge color="success">Criptograma</badge>

`AUAETEMCAAAEQLNR`

## 4. Descifrado de transposición simple

Conocemos el número de columnas y la longitud del criptograma.

- Longitud del texto: 16.
- Número de columnas: 4.
- Filas: 16 / 4 = 4.
- Dividimos el criptograma en cuatro segmentos de cuatro letras.
- Colocamos cada segmento como una columna.
- Leemos por filas.

Así recuperamos `ATAQUEALAMANECER`.

## 5. Ejercicio resuelto 2: última fila incompleta

Mensaje: `MENSAJESECRETO` (14 letras), clave 4 columnas.

Se escribe:

| Columna 1 | Columna 2 | Columna 3 | Columna 4 |
|---|---|---|---|
| M | E | N | S |
| A | J | E | S |
| E | C | R | E |
| T | O | — | — |

Lectura por columnas:
- C1: `MAET`
- C2: `EJCO`
- C3: `NER`
- C4: `SSE`

Criptograma: `MAETEJCONE RSSE` sin espacios: `MAETEJCONERSSE`.

Para descifrar, sabemos que las primeras dos columnas tienen 4 letras y las últimas dos tienen 3. Se reparte el criptograma con esas longitudes y se reconstruye la tabla.

## 6. Doble transposición

Se aplica una transposición simple y después otra con una clave diferente.

```mermaid
flowchart LR
 A["Mensaje original"] --> B["Primera transposición · clave 4"]
 B --> C["Segunda transposición · clave 3"]
 C --> D["Criptograma final"]
```

### Ejercicio resuelto 3: doble transposición

Usamos `ATAQUEALAMANECER`.

**Primera transposición:** 4 columnas.

Tabla:

| | | | |
|---|---|---|---|
| A | T | A | Q |
| U | E | A | L |
| A | M | A | N |
| E | C | E | R |

Leemos columnas: `AUAETEMCAAAEQLNR`.

**Segunda transposición:** tomamos el resultado anterior y lo escribimos por filas en 3 columnas:

| Columna 1 | Columna 2 | Columna 3 |
|---|---|---|
| A | U | A |
| E | T | E |
| M | C | A |
| A | A | A |
| E | Q | L |
| N | R | — |

Leemos por columnas:
- C1: `AEM AEN` sin espacios = `AEM AEN` → `AEM AEN` (secuencia: A E M A E N)
- C2: `UTCAQR`
- C3: `AEAL`

Criptograma final: `AEMAENUTCAQRAEAL`.

## 7. Código Python completo: transposición simple

```python
def limpiar(texto):
    return "".join(c for c in texto.upper() if c.isalpha())

def transponer_cifrar(texto, columnas):
    texto = limpiar(texto)
    if columnas <= 0:
        raise ValueError("Las columnas deben ser positivas")

    salida = ""
    for col in range(columnas):
        for i in range(col, len(texto), columnas):
            salida += texto[i]
    return salida

def transponer_descifrar(cifrado, columnas):
    cifrado = limpiar(cifrado)
    n = len(cifrado)
    filas = (n + columnas - 1) // columnas
    resto = n % columnas

    # Longitud de cada columna al llenar la tabla por filas
    longitudes = [
        filas if resto == 0 or col < resto else filas - 1
        for col in range(columnas)
    ]

    columnas_texto = []
    inicio = 0
    for longitud in longitudes:
        columnas_texto.append(cifrado[inicio:inicio+longitud])
        inicio += longitud

    salida = ""
    for fila in range(filas):
        for col in range(columnas):
            if fila < len(columnas_texto[col]):
                salida += columnas_texto[col][fila]
    return salida

mensaje = "ATAQUEALAMANECER"
cifrado = transponer_cifrar(mensaje, 4)
print(cifrado)  # AUAETEMCAAAEQLNR
print(transponer_descifrar(cifrado, 4))  # ATAQUEALAMANECER
```

## 8. Debilidad estructural

La transposición conserva la frecuencia de cada letra. Si el texto original tenía muchas E, el criptograma seguirá teniendo la misma cantidad de E. Por eso, el análisis de frecuencias puede indicar que las letras se conservaron y que posiblemente se reordenaron.

La doble transposición complica la reconstrucción, pero no convierte el método en un cifrado moderno seguro.

## 🧠 Practica

1. Cifra `HOLAAMIGOS` con 3 columnas.
2. Descifra el resultado.
3. Explica por qué la frecuencia de las letras no cambia.
4. ¿Qué diferencia hay entre aplicar una transposición dos veces y sustituir las letras dos veces?

<details><summary>Ver soluciones</summary>

1. Escribir filas:
   H O L
   A A M
   I G O
   S
   Leer columnas: H A I S / O A G / L M O → `HAISOAGLMO`.
2. Al dividir el criptograma en columnas de longitudes 4, 3 y 3, reconstruir filas, se obtiene `HOLAAMIGOS`.
3. No se sustituye ni elimina ninguna letra; solo se cambia su ubicación.
4. La transposición mueve posiciones; la sustitución cambia los símbolos.

</details>
