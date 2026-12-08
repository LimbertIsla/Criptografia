# 🛡️ 04. AES – Advanced Encryption Standard

> **Guía de aprendizaje** · El estándar moderno de esta ruta  
> Nivel: introductorio–intermedio

---

## 🎯 Objetivos de aprendizaje

Al terminar podrás:

- Explicar qué es AES y por qué sustituyó a DES en numerosos usos.
- Diferenciar AES-128, AES-192 y AES-256.
- Comprender el estado interno de 4 × 4 bytes.
- Explicar SubBytes, ShiftRows, MixColumns y AddRoundKey.
- Reconocer cómo se organiza una ronda AES.
- Cifrar y descifrar un mensaje con Python.

## 1. ¿Qué es AES?

AES (*Advanced Encryption Standard*) es un estándar de cifrado simétrico por bloques. Fue seleccionado para reemplazar a DES como estándar moderno de cifrado.

A diferencia de DES y 3DES, AES utiliza bloques de **128 bits** y admite claves de 128, 192 o 256 bits.

## 2. Características principales

| Característica | AES |
|---|---|
| Tipo | Cifrado simétrico por bloques |
| Tamaño de bloque | 128 bits |
| Claves | 128, 192 o 256 bits |
| Estructura | Red de sustitución-permutación |
| Rondas | 10, 12 o 14 |
| Estado actual | Estándar moderno ampliamente utilizado |

### Versiones de AES

| Versión | Tamaño de clave | Número de rondas |
|---|---:|---:|
| AES-128 | 128 bits | 10 |
| AES-192 | 192 bits | 12 |
| AES-256 | 256 bits | 14 |

**Recuerda:** las tres versiones usan bloques de 128 bits. Lo que cambia es el tamaño de la clave y el número de rondas.

## 3. ¿Cómo organiza AES los datos?

AES recibe un bloque de 128 bits, equivalente a 16 bytes. Esos bytes se organizan en una matriz de 4 filas por 4 columnas llamada **estado** (*state*).

```text
| b0  | b4  | b8  | b12 |
| b1  | b5  | b9  | b13 |
| b2  | b6  | b10 | b14 |
| b3  | b7  | b11 | b15 |
```

Esta matriz permite aplicar las transformaciones de cada ronda.

## 4. Vista general del cifrado AES

```mermaid
flowchart TD
    A["Bloque de entrada: 128 bits"] --> B["AddRoundKey inicial"]
    B --> C["Rondas principales"]
    C --> D["SubBytes"]
    D --> E["ShiftRows"]
    E --> F["MixColumns"]
    F --> G["AddRoundKey"]
    G --> H{"¿Es la última ronda?"}
    H -->|No| C
    H -->|Sí| I["Ronda final: sin MixColumns"]
    I --> J["Bloque cifrado"]
```

La última ronda no incluye MixColumns. En AES-128 hay una operación inicial AddRoundKey, nueve rondas principales y una ronda final.

## 5. Las cuatro transformaciones principales

### 5.1 SubBytes – Sustitución de bytes

Cada byte del estado se sustituye por otro valor mediante una tabla de sustitución llamada **S-box**.

**¿Qué consigue?** Introduce una transformación no lineal. No se trata de cambiar letras por otras letras, sino de transformar valores de bytes.

### 5.2 ShiftRows – Desplazamiento de filas

Las filas del estado se desplazan cíclicamente hacia la izquierda:

- Fila 0: no se desplaza.
- Fila 1: se desplaza 1 posición.
- Fila 2: se desplaza 2 posiciones.
- Fila 3: se desplaza 3 posiciones.

```text
Antes                 Después

a0  a1  a2  a3        a0  a1  a2  a3
b0  b1  b2  b3        b1  b2  b3  b0
c0  c1  c2  c3        c2  c3  c0  c1
d0  d1  d2  d3        d3  d0  d1  d2
```

### 5.3 MixColumns – Mezcla de columnas

Cada columna se transforma mediante operaciones matemáticas en el campo finito GF(2⁸). Esta etapa mezcla los bytes de cada columna.

No es una simple suma de números decimales. Combina multiplicaciones y sumas definidas para el campo finito utilizado por AES.

**Idea intuitiva:** ayuda a difundir la influencia de los bytes de entrada dentro de cada columna.

### 5.4 AddRoundKey – Combinación con la clave

El estado se combina con una subclave de ronda mediante XOR, byte por byte.

\[
Estado\ nuevo = Estado \oplus Subclave
\]

Esta etapa conecta directamente el estado con el material de clave.

## 6. ¿Qué ocurre en una ronda AES?

```mermaid
flowchart TD
    A["Estado de 16 bytes"] --> B["SubBytes"]
    B --> C["ShiftRows"]
    C --> D["MixColumns"]
    D --> E["AddRoundKey"]
    E --> F["Estado para la siguiente ronda"]
```

La ronda final omite MixColumns:

```mermaid
flowchart TD
    A["Estado"] --> B["SubBytes"]
    B --> C["ShiftRows"]
    C --> D["AddRoundKey"]
    D --> E["Bloque cifrado"]
```

## 7. Expansión de claves (*Key Expansion*)

AES no utiliza exactamente la misma clave original en todas las rondas. A partir de la clave inicial genera un conjunto de subclaves denominado *key schedule*.

En términos generales:

1. Se introduce la clave original.
2. Se generan palabras derivadas de esa clave.
3. Se aplican operaciones como RotWord, SubWord y constantes de ronda (Rcon).
4. Se organizan las subclaves que necesita cada ronda.

La cantidad de material de clave generado depende de la versión AES utilizada.

## 8. Cifrado y descifrado

Durante el descifrado se aplican las transformaciones inversas, en el orden correspondiente:

- InvShiftRows.
- InvSubBytes.
- AddRoundKey.
- InvMixColumns.

La organización exacta de las operaciones incluye el tratamiento de la ronda inicial y final. Lo importante es que el descifrado utiliza las subclaves derivadas de la misma clave secreta.

## 9. Modos de operación y seguridad práctica

AES define el cifrador de bloques, pero para cifrar mensajes de longitud variable se utiliza un **modo de operación**.

Algunos nombres que encontrarás:

| Modo | Idea general | Observación |
|---|---|---|
| ECB | Cifra cada bloque independientemente | No recomendado para datos reales. |
| CBC | Encadena bloques mediante un IV | Requiere IV correcto y autenticación adicional. |
| CTR | Convierte el cifrador en un flujo mediante contador | No reutilizar nonce/contador con la misma clave. |
| GCM | Cifrado autenticado | Recomendado en muchos diseños modernos si se usa correctamente. |

> 🟢 **Recomendación práctica:** para aplicaciones nuevas suele preferirse AES-GCM, porque proporciona confidencialidad e integridad/autenticidad. Nunca reutilices un nonce con la misma clave en GCM.

## 10. Demostración en Python con AES-GCM

Este ejemplo utiliza AES-GCM, un modo autenticado. La biblioteca genera un nonce aleatorio y produce una etiqueta de autenticación que se verifica al descifrar.

```python
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# AES-256 utiliza una clave de 32 bytes.
clave = get_random_bytes(32)

mensaje = "Hola, estamos aprendiendo AES"
datos = mensaje.encode("utf-8")

# Crear el cifrador AES en modo GCM.
cifrador = AES.new(clave, AES.MODE_GCM)

# Cifrar y generar la etiqueta de autenticación.
texto_cifrado, etiqueta = cifrador.encrypt_and_digest(datos)

# Guardar el nonce: se necesita para descifrar.
nonce = cifrador.nonce

print("Texto cifrado (hex):", texto_cifrado.hex())
print("Nonce (hex):", nonce.hex())
print("Etiqueta (hex):", etiqueta.hex())

# Crear el descifrador con la misma clave y el mismo nonce.
descifrador = AES.new(clave, AES.MODE_GCM, nonce=nonce)

# Descifrar y verificar la autenticidad.
datos_recuperados = descifrador.decrypt_and_verify(
    texto_cifrado,
    etiqueta
)

print("Mensaje recuperado:", datos_recuperados.decode("utf-8"))
```

### Explicación de las partes

| Elemento | Función |
|---|---|
| `get_random_bytes(32)` | Genera una clave aleatoria de 32 bytes (256 bits). |
| `AES.MODE_GCM` | Selecciona el modo autenticado GCM. |
| `nonce` | Valor que acompaña al cifrado; debe ser único para cada uso de una misma clave. |
| `encrypt_and_digest()` | Cifra y calcula la etiqueta de autenticación. |
| `decrypt_and_verify()` | Descifra y comprueba la etiqueta. |

**¿Qué sucede si se altera el texto cifrado o la etiqueta?** La verificación falla y no se debe aceptar el mensaje como auténtico.

### Nota sobre la clave

En una aplicación real, la clave no debe generarse de nuevo en cada ejecución si se necesita recuperar información posteriormente. Debe almacenarse y protegerse mediante un mecanismo seguro de gestión de claves. Este ejemplo genera una clave temporal para que la práctica sea fácil de ejecutar.

## 11. Comparación DES, 3DES y AES

| Característica | DES | 3DES | AES |
|---|---:|---:|---:|
| Bloque | 64 bits | 64 bits | 128 bits |
| Clave | 56 bits efectivos | 2 o 3 componentes DES | 128/192/256 bits |
| Rondas/etapas | 16 rondas | 3 operaciones DES | 10/12/14 rondas |
| Diseño | Feistel | DES-EDE | Sustitución-permutación |
| Situación actual | Obsoleto | Retirado para nuevos usos | Uso moderno |

## 12. Errores frecuentes

- Confundir tamaño de bloque con tamaño de clave.
- Decir que AES-256 tiene bloques de 256 bits: siempre son de 128 bits.
- Olvidar conservar el nonce necesario para descifrar.
- Reutilizar un nonce con la misma clave en GCM.
- Ignorar la etiqueta de autenticación.
- Confundir AES (el algoritmo) con GCM (un modo de operación).

## 13. Comprueba lo aprendido

**1. ¿Cuál es el tamaño de bloque de AES?**

A) 64 bits · B) 128 bits · C) 192 bits · D) 256 bits

<details><summary>Ver respuesta</summary>**B) 128 bits.**</details>

**2. ¿Cuántas rondas tiene AES-128?**

A) 8 · B) 10 · C) 12 · D) 14

<details><summary>Ver respuesta</summary>**B) 10 rondas.**</details>

**3. ¿Qué transformación desplaza las filas?**

A) SubBytes · B) ShiftRows · C) MixColumns · D) AddRoundKey

<details><summary>Ver respuesta</summary>**B) ShiftRows.**</details>

**4. ¿Qué operación combina el estado con la subclave?**

A) XOR en AddRoundKey · B) División · C) Ordenamiento alfabético · D) Resta decimal

<details><summary>Ver respuesta</summary>**A) XOR en AddRoundKey.**</details>

**5. ¿Qué transformación no aparece en la ronda final estándar de AES?**

A) SubBytes · B) ShiftRows · C) MixColumns · D) AddRoundKey

<details><summary>Ver respuesta</summary>**C) MixColumns.**</details>

**6. ¿Qué proporciona AES-GCM además de confidencialidad?**

A) Compresión · B) Autenticación/integridad · C) Mayor tamaño de bloque · D) Eliminación de claves

<details><summary>Ver respuesta</summary>**B) Autenticación/integridad.**</details>

## 🧠 Actividad de aprendizaje

1. Dibuja el estado AES como una matriz de 4 × 4 bytes.
2. Explica con un ejemplo visual qué hace ShiftRows.
3. Describe la función de las cuatro transformaciones.
4. Ejecuta el programa y verifica que recuperas el mensaje original.
5. Cambia un byte del texto cifrado y observa qué sucede al verificar la etiqueta.
6. Compara AES-128, AES-192 y AES-256.

---

## 📌 Resumen

AES es un cifrador simétrico por bloques de 128 bits. Admite claves de 128, 192 y 256 bits, con 10, 12 y 14 rondas respectivamente. Sus transformaciones principales son SubBytes, ShiftRows, MixColumns y AddRoundKey. En aplicaciones nuevas se recomienda utilizar un modo autenticado, como AES-GCM, correctamente implementado.

**Has completado la ruta:** Introducción → DES → 3DES → AES.
