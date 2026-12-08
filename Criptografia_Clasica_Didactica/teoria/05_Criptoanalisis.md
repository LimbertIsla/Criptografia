# 🕵️ 05. Criptoanálisis: frecuencias, IC, IF y Kasiski

**Autor: Limbert M. Isla · Área: Ciberseguridad**

## 1. ¿Qué es criptoanálisis?

Es el estudio de técnicas para obtener información del mensaje o de la clave a partir de un criptograma. En el enfoque de este capítulo se considera el ataque de solo texto cifrado: el analista solo observa el criptograma y aprovecha patrones estadísticos del idioma.

## 2. Análisis de frecuencias

En castellano, algunas letras aparecen mucho más que otras. E y A suelen ser frecuentes; F, Z, J, X, W y K suelen aparecer menos.

- César, afín y sustitución general cambian las letras, pero mantienen una correspondencia fija. Las frecuencias se desplazan a otros símbolos.
- Transposición no cambia las letras. Por eso mantiene exactamente el conteo de cada letra.
- Vigenère puede distribuir las frecuencias entre varios alfabetos, especialmente si la clave es larga.

## 3. Índice de coincidencia (IC), explicado sin saltos

El índice de coincidencia mide qué tan probable es que dos letras elegidas al azar de un texto sean iguales.

### Primero: ¿qué significan N y f?

- **N** es la cantidad total de letras analizadas. Se ignoran espacios, números y signos.
- **f** es la frecuencia de una letra: cuántas veces aparece.
- **$f(f-1)$** cuenta cuántos pares ordenados se pueden formar con las apariciones de esa letra.

### Fórmula escrita paso a paso

$$
IC=\frac{\displaystyle\sum_{\text{cada letra}} f\,(f-1)}{N\,(N-1)}
$$

En palabras:

$$
IC=\frac{\text{suma de } f(f-1) \text{ de cada letra}}{N(N-1)}
$$

La letra griega $\Sigma$ significa "sumar todos los resultados". No es una variable nueva.

Se lee así:

1. Cuenta cuántas veces aparece cada letra.
2. Para cada letra calcula: frecuencia × (frecuencia − 1).
3. Suma todos esos resultados.
4. Calcula N × (N − 1).
5. Divide la suma del paso 3 entre el resultado del paso 4.

### Ejercicio resuelto: texto `AAAAABBBCC`

Tiene 10 letras.

| Letra | Frecuencia f | Cálculo f × (f−1) | Resultado |
|---|---:|---:|---:|
| A | 5 | 5 × 4 | 20 |
| B | 3 | 3 × 2 | 6 |
| C | 2 | 2 × 1 | 2 |
| **Suma** | **10** | | **28** |

Ahora calculamos el denominador:

$$
N(N-1)=10(10-1)=10\times9=90
$$

Finalmente:

$$
IC=\frac{28}{90}=0{,}3111
$$

**Interpretación:** el IC es 0,3111, bastante alto porque el ejemplo repite muchas A. Es un texto artificial y corto, no una muestra normal de castellano.

### ¿Por qué aparece f−1?

Si una letra aparece 5 veces, al elegir una de esas apariciones quedan 4 apariciones iguales disponibles como segunda elección. Por eso se multiplica 5×4.

### ¿Por qué aparece N−1?

Si hay 10 letras, después de elegir la primera quedan 9 letras posibles para la segunda. Por eso el total de pares ordenados posibles es 10×9.

### Referencias aproximadas del material de clase

| Valor orientativo | Qué puede sugerir |
|---|---|
| IC ≈ 0,0775 | Texto castellano con frecuencias conservadas, como transposición o sustitución monoalfabética |
| IC ≈ 0,0380 | Puede sugerir cifrado polialfabético de clave larga |

Son orientaciones, no reglas infalibles. La longitud del texto y el idioma afectan el resultado.

## 4. Índice de frecuencias (IF)

En el material de clase, el IF es una puntuación entera de 0 a 12 que compara las letras más y menos frecuentes del criptograma con las letras esperadas en castellano.

La implementación dada en clase usa estas listas:

- Letras frecuentes: `EAOSRN`
- Letras poco frecuentes: `FZJXWK`

Procedimiento:
1. Ordenar las letras del criptograma desde la más frecuente hasta la menos frecuente.
2. Tomar las seis primeras.
3. Contar cuántas pertenecen a `EAOSRN`.
4. Tomar las seis últimas.
5. Contar cuántas pertenecen a `FZJXWK`.
6. Sumar ambos conteos.

Un IF alto puede sugerir que se conservó la distribución del castellano (transposición). Un IF bajo puede sugerir que las frecuencias fueron desplazadas (sustitución monoalfabética).

**Importante:** el IF es una heurística sencilla de la presentación; no demuestra por sí solo qué cifrado se utilizó.

## 5. Ejemplo de lectura del diagnóstico

| Resultado observado | Hipótesis inicial |
|---|---|
| IC alto e IF alto | Posible transposición |
| IC alto e IF bajo | Posible sustitución monoalfabética |
| IC bajo | Posible sustitución polialfabética con clave larga |

Luego se verifica la hipótesis con otras pruebas.

## 6. Prueba de Kasiski

En Vigenère, una misma secuencia del texto plano puede cifrarse igual si aparece en posiciones alineadas con la misma parte de la clave.

Ejemplo de distancias repetidas:
- Primera repetición: distancia 18.
- Segunda repetición: distancia 30.
- Tercera repetición: distancia 42.

$$
\operatorname{mcd}(18,30,42)=6
$$

El máximo común divisor es 6. Por tanto, 6 es un candidato para la longitud de la clave. No es una certeza: se debe comprobar con el IC y el análisis de los grupos.

## 7. Programa Python explicado

```python
from collections import Counter

def limpiar(texto):
    return [c for c in texto.upper() if c.isalpha()]

def indice_coincidencia(texto):
    letras = limpiar(texto)
    N = len(letras)

    if N < 2:
        raise ValueError("Se necesitan al menos dos letras")

    frecuencias = Counter(letras)

    # Numerador: sumar f*(f-1) para cada letra
    numerador = sum(f * (f - 1) for f in frecuencias.values())

    # Denominador: total de pares ordenados de posiciones
    denominador = N * (N - 1)

    return numerador / denominador

def indice_frecuencias(texto):
    letras = limpiar(texto)
    orden = [letra for letra, cantidad in
             Counter(letras).most_common()]

    seis_mas = orden[:6]
    seis_menos = orden[-6:]

    frecuentes = set("EAOSRN")
    raras = set("FZJXWK")

    puntos_mas = sum(letra in frecuentes for letra in seis_mas)
    puntos_menos = sum(letra in raras for letra in seis_menos)

    return puntos_mas + puntos_menos

texto = "AAAAABBBCC"
print("IC:", indice_coincidencia(texto))  # 0.311111...
print("IF:", indice_frecuencias(texto))
```

## 8. Ejercicio resuelto de IC con un texto algo más grande

Texto: `EEEEAAAAOOOSSSNN`

Frecuencias:
- E=4
- A=4
- O=3
- S=3
- N=2

Total N=16.

| Letra | $f$ | $f(f-1)$ | Resultado |
|---|---:|---:|---:|
| E | 4 | 4 × 3 | 12 |
| A | 4 | 4 × 3 | 12 |
| O | 3 | 3 × 2 | 6 |
| S | 3 | 3 × 2 | 6 |
| N | 2 | 2 × 1 | 2 |
| **Suma** | **16** | | **38** |

Denominador:

$$
N(N-1)=16(16-1)=16\times15=240
$$

$$
IC=\frac{38}{240}=0{,}1583
$$

El resultado sigue siendo alto porque el ejemplo fue construido con muchas repeticiones. Un texto real debe ser mucho más largo para obtener una comparación confiable.

## 🧠 Practica

1. Calcula el IC de `AAAABBCC`.
2. ¿Qué conserva la transposición: el orden o las frecuencias?
3. ¿Qué intenta estimar Kasiski?
4. Si las distancias entre repeticiones son 12, 18 y 30, calcula su máximo común divisor.

<details><summary>Ver soluciones</summary>

1. $N=8$; A=4, B=2, C=2. Numerador $=4\times3+2\times1+2\times1=16$. Denominador $=8\times7=56$. $IC=\frac{16}{56}=0{,}2857$.
2. Conserva las frecuencias y cambia el orden.
3. La longitud probable de la clave repetida de Vigenère.
4. $\operatorname{mcd}(12,18,30)=6$; longitud candidata 6.

</details>
