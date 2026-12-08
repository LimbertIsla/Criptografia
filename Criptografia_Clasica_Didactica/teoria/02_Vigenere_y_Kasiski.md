# 🔑 02. Cifrado Vigenère y prueba de Kasiski

**Autor: Limbert M. Isla · Área: Ciberseguridad**

## 1. ¿Qué problema intenta mejorar Vigenère?

César utiliza el mismo desplazamiento para todas las letras. Vigenère utiliza una palabra clave y cambia el desplazamiento de una posición a otra.

Por eso se conoce como cifrado polialfabético: no usa una única sustitución fija para todo el mensaje.

## 2. Alfabeto y fórmula

En este capítulo usaremos el alfabeto inglés de 26 letras:

`ABCDEFGHIJKLMNOPQRSTUVWXYZ`

$A=0,\ B=1,\ \dots,\ Z=25$

$$
C_i=(M_i+K_i)\bmod26
$$

$$
M_i=(C_i-K_i)\bmod26
$$

La clave se repite hasta tener una letra por cada letra del mensaje. Los espacios se conservan solo para facilitar la lectura y no consumen una posición de clave.

## 3. Ejercicio resuelto: HOLA con clave SOL

**Paso 1.** Repetimos la clave para que tenga la longitud del mensaje.

| Texto | H | O | L | A |
|---|---:|---:|---:|---:|
| Clave repetida | S | O | L | S |

**Paso 2.** Convertimos letras en números.

| Letra | H | O | L | A |
|---|---:|---:|---:|---:|
| M | 7 | 14 | 11 | 0 |
| Clave | S | O | L | S |
| K | 18 | 14 | 11 | 18 |

**Paso 3.** Sumamos y aplicamos módulo 26.

| Posición | Operación | C | Letra |
|---|---|---:|---|
| 1 | (7+18) mod 26 | 25 | Z |
| 2 | (14+14) mod 26 | 2 | C |
| 3 | (11+11) mod 26 | 22 | W |
| 4 | (0+18) mod 26 | 18 | S |

✅ **Resultado:** `HOLA` → `ZCWS`.

### Ejemplo que aparece en las diapositivas

Con alfabeto A–Z:

- Texto: `HOLA MUNDO`
- Clave: `PYTHON`
- La clave se repite sobre las nueve letras: `PYTHONPYT`
- Resultado: `WMEHAHCBH`, que puede presentarse agrupado como `WMEH AHCBH`.

Los espacios se muestran para facilitar la lectura; no participan en el cálculo.

## 4. Descifrado paso a paso

Usamos la misma clave SOL:

| Cifrado | C | Clave | K | Operación | M |
|---|---:|---|---:|---|---:|
| Z | 25 | S | 18 | (25−18) mod 26 | 7 = H |
| C | 2 | O | 14 | (2−14) mod 26 | 14 = O |
| W | 22 | L | 11 | (22−11) mod 26 | 11 = L |
| S | 18 | S | 18 | (18−18) mod 26 | 0 = A |

Recuperamos `HOLA`.

## 5. ¿Qué es la prueba de Kasiski?

Si una misma secuencia del texto original aparece dos veces y ambas apariciones coinciden con la misma posición de la clave, puede producir el mismo fragmento cifrado. La distancia entre esas apariciones suele ser múltiplo de la longitud de la clave.

Kasiski busca fragmentos repetidos en el criptograma y mide las distancias entre ellos.

### Ejercicio ilustrativo resuelto

Supongamos que encontramos una secuencia repetida en las posiciones 5 y 17.

Distancia:

$$
d = 17-5=12
$$

Los divisores de 12 son 1, 2, 3, 4, 6 y 12. Si otras repeticiones producen distancias 18 y 30, los divisores comunes mayores que 1 incluyen 2, 3 y 6. El valor 6 sería un candidato razonable para la longitud de la clave, pero hay que comprobarlo con más evidencia.

**Atención:** una distancia por sí sola no demuestra la longitud de clave. Se buscan varias repeticiones y se comparan sus divisores.

## 6. Código Python

```python
ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def limpiar(texto):
    return "".join(c for c in texto.upper() if c in ALFABETO)

def vigenere_cifrar(texto, clave):
    mensaje = limpiar(texto)
    clave = limpiar(clave)
    if not clave:
        raise ValueError("La clave no puede estar vacía")

    salida = ""
    for i, letra in enumerate(mensaje):
        m = ALFABETO.index(letra)
        k = ALFABETO.index(clave[i % len(clave)])
        salida += ALFABETO[(m + k) % 26]
    return salida

def vigenere_descifrar(texto, clave):
    cifrado = limpiar(texto)
    clave = limpiar(clave)
    if not clave:
        raise ValueError("La clave no puede estar vacía")

    salida = ""
    for i, letra in enumerate(cifrado):
        c = ALFABETO.index(letra)
        k = ALFABETO.index(clave[i % len(clave)])
        salida += ALFABETO[(c - k) % 26]
    return salida

c = vigenere_cifrar("HOLA", "SOL")
print(c)                         # ZCWS
print(vigenere_descifrar(c, "SOL"))  # HOLA
```

## 7. Debilidad estructural

La clave repetida crea periodicidad. Kasiski ayuda a estimar su longitud. Después, las letras que ocupan posiciones equivalentes respecto de la clave pueden analizarse como grupos de sustitución César.

## 🧠 Practica

1. Cifra `CASA` con clave `MAR`.
2. Descifra el resultado.
3. Si dos fragmentos repetidos están separados por 24 posiciones, ¿qué longitudes de clave podrían ser divisores de esa distancia?
4. ¿Por qué Kasiski no debe usarse con una sola repetición?

<details><summary>Ver soluciones</summary>

1. Texto CASA; clave repetida MARM. Valores: C=2,A=0,S=18,A=0; M=12,A=0,R=17,M=12. Sumas módulo 26: O,A,J,M. Resultado `OAJM`.
2. `OAJM` con `MAR` recupera `CASA`.
3. Divisores de 24: 1, 2, 3, 4, 6, 8, 12 y 24.
4. Una coincidencia puede ser casual; varias distancias ayudan a encontrar un divisor común plausible.

</details>

**Siguiente:** [Playfair](03_Playfair.md)
