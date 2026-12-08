# 🔤 01. Cifrado César y sustitución afín

**Autor: Limbert M. Isla · Área: Ciberseguridad**

## 1. Sustitución monoalfabética

Una sustitución monoalfabética reemplaza cada letra por otra siguiendo siempre la misma correspondencia. Si E se convierte en H, cada E del mensaje se convertirá en H.

La debilidad es que las frecuencias de las letras se conservan: aunque no sepamos qué letra representa cada símbolo, las letras más repetidas del idioma también serán las más repetidas del criptograma.

---

## 2. Cifrado César

César desplaza todas las letras una cantidad fija de posiciones.

### Alfabeto usado

Para coincidir con las diapositivas de este capítulo utilizaremos 27 letras:

`ABCDEFGHIJKLMNÑOPQRSTUVWXYZ`

Asignamos números desde cero:

| Letra | A | B | C | D | E | F | ... | Ñ | ... | Z |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Valor | 0 | 1 | 2 | 3 | 4 | 5 | ... | 14 | ... | 26 |

### Fórmula de cifrado

$$
C=(M+K)\bmod 27
$$

- $M$: número de la letra original.
- $K$: desplazamiento o clave.
- $C$: número de la letra cifrada.

### Fórmula de descifrado

$$
M=(C-K)\bmod 27
$$

### Ejercicio resuelto 1: cifrar CASA con clave 3

**Paso 1.** Convertimos las letras a números.

| Letra | C | A | S | A |
|---|---:|---:|---:|---:|
| M | 2 | 0 | 19 | 0 |

**Paso 2.** Sumamos la clave 3 y aplicamos módulo 27.

| Letra | Operación | Resultado numérico |
|---|---|---:|
| C | (2 + 3) mod 27 | 5 |
| A | (0 + 3) mod 27 | 3 |
| S | (19 + 3) mod 27 | 22 |
| A | (0 + 3) mod 27 | 3 |

**Paso 3.** Convertimos los resultados a letras: 5=F, 3=D, 22=V, 3=D.

✅ **Resultado:** `CASA` → `FDVD`

### Ejercicio resuelto 2: descifrar FDVD con clave 3

| Letra cifrada | C | Operación | M | Letra original |
|---|---:|---|---:|---|
| F | 5 | (5 − 3) mod 27 | 2 | C |
| D | 3 | (3 − 3) mod 27 | 0 | A |
| V | 22 | (22 − 3) mod 27 | 19 | S |
| D | 3 | (3 − 3) mod 27 | 0 | A |

Resultado: `CASA`.

### ¿Por qué César es débil?

Solo hay 27 desplazamientos posibles (uno deja el texto sin cambios). Un atacante puede probarlos todos. A eso se le llama fuerza bruta.

---

## 3. Cifrado afín

El cifrado afín combina multiplicación y desplazamiento. No mueve todas las letras con el mismo salto.

$$
C=(aM+b)\bmod n
$$

Para descifrar:

$$
M=a^{-1}(C-b)\bmod n
$$

- $a$: multiplicador.
- $b$: desplazamiento.
- $n$: cantidad de letras del alfabeto.
- $a^{-1}$: inverso multiplicativo de a módulo n.

### Condición fundamental

El inverso de a existe solamente si el máximo común divisor de a y n es 1:

$$
\operatorname{mcd}(a,n)=1
$$

En nuestro alfabeto $n=27=3^3$. Por eso $a$ no puede ser múltiplo de 3.

### Ejercicio resuelto 3: cifrar HOLA con a=5 y b=8

Usamos `ABCDEFGHIJKLMNÑOPQRSTUVWXYZ`, n=27.

La fórmula es:

$$
C=(5M+8)\bmod 27
$$

| Letra | M | Sustitución | C | Letra cifrada |
|---|---:|---|---:|---|
| H | 7 | (5×7+8) mod 27 = 43 mod 27 | 16 | P |
| O | 15 | (5×15+8) mod 27 = 83 mod 27 | 2 | C |
| L | 11 | (5×11+8) mod 27 = 63 mod 27 | 9 | J |
| A | 0 | (5×0+8) mod 27 | 8 | I |

✅ **Resultado:** `HOLA` → `PCJI`.

### Descifrado del ejemplo

Para n=27 y a=5, el inverso es 11, porque:

$$
5\times11=55=2\times27+1
$$

Por tanto:

$$
5^{-1}\equiv 11 \pmod{27}
$$

$$
M=11(C-8)\bmod27
$$

| Cifrada | C | Operación | Resultado M | Original |
|---|---:|---|---:|---|
| P | 16 | 11(16−8) mod 27 = 88 mod 27 | 7 | H |
| C | 2 | 11(2−8) mod 27 = −66 mod 27 = −66 + 81 | 15 | O |
| J | 9 | 11(9−8) mod 27 | 11 | L |
| I | 8 | 11(8−8) mod 27 | 0 | A |

Resultado recuperado: `HOLA`.

### Ejercicio resuelto 4: ¿sirve a=6?

No. Como $\operatorname{mcd}(6,27)=3$, no existe inverso multiplicativo. Varias letras terminarían colisionando en el mismo símbolo y no se podría recuperar el texto de forma única.

---

## 4. Código Python didáctico

El código implementa ambos cifrados y comprueba los ejemplos.

```python
ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
N = len(ALFABETO)

def limpiar(texto):
    return "".join(c for c in texto.upper() if c in ALFABETO)

def cesar_cifrar(texto, k):
    salida = ""
    for letra in limpiar(texto):
        m = ALFABETO.index(letra)
        c = (m + k) % N
        salida += ALFABETO[c]
    return salida

def cesar_descifrar(texto, k):
    return cesar_cifrar(texto, -k)

def inverso_modular(a, n):
    for x in range(1, n):
        if (a * x) % n == 1:
            return x
    raise ValueError("La clave a no tiene inverso modular")

def afin_cifrar(texto, a, b):
    if __import__("math").gcd(a, N) != 1:
        raise ValueError("a debe ser coprimo con 27")
    salida = ""
    for letra in limpiar(texto):
        m = ALFABETO.index(letra)
        c = (a * m + b) % N
        salida += ALFABETO[c]
    return salida

def afin_descifrar(texto, a, b):
    inv = inverso_modular(a, N)
    salida = ""
    for letra in limpiar(texto):
        c = ALFABETO.index(letra)
        m = (inv * (c - b)) % N
        salida += ALFABETO[m]
    return salida

print(cesar_cifrar("CASA", 3))       # FDVD
print(cesar_descifrar("FDVD", 3))    # CASA
print(afin_cifrar("HOLA", 5, 8))     # PCJI
print(afin_descifrar("PCJI", 5, 8))  # HOLA
```

## 5. Comparación y debilidad

| Cifrado | Qué lo debilita |
|---|---|
| César | Se prueban todos los desplazamientos |
| Afín | Búsqueda de parámetros y análisis de frecuencias |
| Sustitución general | La frecuencia de las letras del idioma se conserva |

## 🧠 Practica

1. Cifra `LUNA` con César, clave 4.
2. Descifra el resultado.
3. Cifra `CASA` con afín a=2, b=5.
4. Explica por qué a=9 no es válida módulo 27.

<details><summary>Ver soluciones</summary>

1. `LUNA` → `OYQE` (L=11→15=O, U=21→25=Y, N=13→17=Q, A=0→4=E).
2. `OYQE` con clave 4: (15−4, 25−4, 17−4, 4−4) = (11, 21, 13, 0) → `LUNA`.
3. $C=(2M+5) \bmod 27$: C=2→9=J, A=0→5=F, S=19→43 mod 27=16=P, A=0→5=F. Resultado `JFPF`.
4. $\operatorname{mcd}(9,27)=9 \neq 1$; no existe inverso.

</details>

**Siguiente:** [Vigenère y Kasiski](02_Vigenere_y_Kasiski.md)
