# 🔒 02. DES – Data Encryption Standard

> **Guía de aprendizaje** · El primer algoritmo de esta ruta  
> Nivel: introductorio–intermedio

---

## 🎯 Objetivos de aprendizaje

Al terminar podrás:

- Explicar qué es DES y por qué fue importante.
- Identificar su tamaño de bloque y su clave.
- Describir la estructura de Feistel.
- Reconocer las 16 rondas de DES.
- Comprender la función de las permutaciones y de las subclaves.
- Ejecutar una demostración de DES en Python.

## 1. ¿Qué es DES?

DES (*Data Encryption Standard*) es un algoritmo de cifrado simétrico por bloques. Fue uno de los estándares de cifrado más influyentes en la historia de la informática.

DES trabaja con bloques de **64 bits** y utiliza una clave de 64 bits, de los cuales 56 son bits efectivos de seguridad y 8 se destinan a paridad.

> ⚠️ **Advertencia de seguridad:** DES ya no es seguro para proteger información actual. Su espacio de claves es demasiado pequeño frente a la capacidad de búsqueda exhaustiva moderna. Aquí lo estudiamos con fines históricos y didácticos.

## 2. Características principales

| Característica | DES |
|---|---|
| Tipo | Cifrado simétrico por bloques |
| Tamaño de bloque | 64 bits |
| Clave presentada | 64 bits |
| Clave efectiva | 56 bits |
| Estructura | Red de Feistel |
| Número de rondas | 16 |
| Estado actual | Obsoleto para nuevos sistemas |

## 3. Vista general del algoritmo

DES recibe un bloque de 64 bits. Primero realiza una permutación inicial, divide el bloque en dos mitades de 32 bits y procesa esas mitades mediante 16 rondas. Al final aplica una permutación final.

```mermaid
flowchart TD
    A["Entrada: 64 bits"] --> B["Permutación inicial (IP)"]
    B --> C["División: L0 y R0 (32 bits cada una)"]
    C --> D["16 rondas Feistel"]
    D --> E["Intercambio de mitades"]
    E --> F["Permutación final (IP⁻¹)"]
    F --> G["Salida: 64 bits cifrados"]
```

## 4. Permutación inicial (IP)

La permutación inicial reorganiza las posiciones de los 64 bits de entrada de acuerdo con una tabla definida por DES.

**¿Cambia el contenido de los bits?** No. Los bits se reordenan; no se sustituyen por otros valores.

Después de IP, el bloque se divide en:

- `L0`: mitad izquierda, 32 bits.
- `R0`: mitad derecha, 32 bits.

## 5. La estructura de Feistel

La red de Feistel es el corazón de DES. En cada ronda se generan dos nuevas mitades:

\[
L_i = R_{i-1}
\]

\[
R_i = L_{i-1} \oplus F(R_{i-1}, K_i)
\]

Donde:

- `L` = mitad izquierda.
- `R` = mitad derecha.
- `F` = función de ronda.
- `Kᵢ` = subclave de la ronda.
- `⊕` = XOR.

### Visualización de una ronda

```mermaid
flowchart LR
    L["L anterior"] --> X["XOR"] --> RN["R nueva"]
    R["R anterior"] --> FN["Función F"] --> X
    R --> LN["L nueva"]
    K["Subclave Ki"] --> FN
```

Observa que la mitad derecha anterior pasa a ser la mitad izquierda nueva. La otra mitad se obtiene combinando la izquierda anterior con el resultado de la función F mediante XOR.

## 6. ¿Qué hace la función F?

La función F recibe una mitad derecha de 32 bits y una subclave de 48 bits.

Sus pasos principales son:

1. **Expansión E:** amplía los 32 bits a 48 bits.
2. **XOR con la subclave:** combina los 48 bits expandidos con `Kᵢ`.
3. **Sustitución S:** divide el resultado en ocho grupos de 6 bits. Cada grupo pasa por una caja S (*S-box*) y produce 4 bits.
4. **Permutación P:** reorganiza los 32 bits obtenidos.

```mermaid
flowchart LR
    A["R: 32 bits"] --> B["Expansión E: 48 bits"]
    B --> C["XOR con Ki: 48 bits"]
    K["Subclave Ki: 48 bits"] --> C
    C --> D["8 cajas S: 48 → 32 bits"]
    D --> E["Permutación P"]
    E --> F["Resultado: 32 bits"]
```

### ¿Por qué son importantes las cajas S?

Las cajas S sustituyen grupos de bits por otros valores. Son una parte fundamental de la no linealidad de DES.

**Recuerda:** la expansión y la permutación reorganizan o repiten posiciones; las cajas S realizan sustituciones.

## 7. Las 16 rondas

DES repite la estructura de Feistel **16 veces**. En cada ronda se utiliza una subclave diferente:

`K1, K2, K3, ... K16`

| Ronda | Subclave |
|---:|---|
| 1 | K1 |
| 2 | K2 |
| 3 | K3 |
| ... | ... |
| 16 | K16 |

No necesitas memorizar todas las tablas de permutación para comprender la idea principal. Primero entiende qué entra y qué sale de cada etapa.

## 8. Generación de subclaves

La clave inicial se procesa para producir 16 subclaves de 48 bits.

De forma resumida:

1. Se aplica la selección de permutación PC-1, que selecciona 56 bits.
2. Se divide en dos mitades de 28 bits.
3. Se realizan desplazamientos circulares a la izquierda según la ronda.
4. Se aplica PC-2 para seleccionar 48 bits y formar cada subclave.

```mermaid
flowchart TD
    A["Clave de 64 bits"] --> B["PC-1: selección de 56 bits"]
    B --> C["C y D: 28 bits cada una"]
    C --> D["Desplazamientos por ronda"]
    D --> E["PC-2: selección de 48 bits"]
    E --> F["Subclaves K1 ... K16"]
```

## 9. ¿Cómo se descifra con DES?

La estructura de Feistel permite descifrar utilizando el mismo diseño general, pero aplicando las subclaves en orden inverso:

`K16, K15, ... K2, K1`

Esto es una propiedad importante de la construcción Feistel.

## 10. Demostración en Python

### Instalar la biblioteca

```bash
python -m pip install pycryptodome
```

### Código comentado

Este ejemplo utiliza DES en modo ECB únicamente para demostrar el funcionamiento básico del algoritmo. **ECB no debe utilizarse para proteger datos reales**, porque revela patrones cuando se cifran bloques iguales.

```python
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# DES requiere una clave de 8 bytes (64 bits presentados).
clave = b"8bytekey"

# Mensaje de ejemplo.
mensaje = "Hola, estamos estudiando DES"

# DES trabaja con bloques de 8 bytes.
# PKCS#7 agrega bytes si el mensaje no completa un bloque.
datos = mensaje.encode("utf-8")
datos_rellenados = pad(datos, DES.block_size)

# Crear el objeto de cifrado.
cifrador = DES.new(clave, DES.MODE_ECB)

# Cifrar.
texto_cifrado = cifrador.encrypt(datos_rellenados)
print("Texto cifrado (hex):", texto_cifrado.hex())

# Para descifrar, se crea el objeto correspondiente.
descifrador = DES.new(clave, DES.MODE_ECB)
datos_descifrados = descifrador.decrypt(texto_cifrado)

# Retirar el relleno y convertir los bytes a texto.
mensaje_recuperado = unpad(datos_descifrados, DES.block_size)
print("Mensaje recuperado:", mensaje_recuperado.decode("utf-8"))
```

### ¿Qué debes observar?

- La clave tiene 8 bytes.
- El mensaje se convierte a bytes mediante `encode`.
- `pad` completa el último bloque cuando hace falta.
- `encrypt` realiza el cifrado.
- `decrypt` recupera los bytes rellenados.
- `unpad` elimina el relleno.

## 11. Errores frecuentes

| Error | Cómo evitarlo |
|---|---|
| Usar una clave de longitud incorrecta | DES requiere 8 bytes. |
| Olvidar el relleno | El mensaje debe tener una longitud múltiplo del bloque cuando se usa este ejemplo. |
| Confundir bits con bytes | 8 bits forman 1 byte. |
| Pensar que DES sigue siendo seguro | DES es obsoleto para nuevos sistemas. |
| Usar ECB en producción | Elegir un modo moderno y autenticado, como AES-GCM. |

## 12. Comprueba lo aprendido

**1. ¿Cuál es el tamaño de bloque de DES?**

A) 32 bits · B) 56 bits · C) 64 bits · D) 128 bits

<details><summary>Ver respuesta</summary>**C) 64 bits.**</details>

**2. ¿Cuántas rondas tiene DES?**

A) 8 · B) 10 · C) 16 · D) 32

<details><summary>Ver respuesta</summary>**C) 16 rondas.**</details>

**3. ¿Qué estructura utiliza DES?**

A) Red de Feistel · B) RSA · C) Árbol binario · D) Red neuronal

<details><summary>Ver respuesta</summary>**A) Red de Feistel.**</details>

**4. ¿Qué tamaño tiene la clave efectiva de DES?**

A) 32 bits · B) 56 bits · C) 64 bytes · D) 128 bits

<details><summary>Ver respuesta</summary>**B) 56 bits.**</details>

**5. ¿En qué orden se aplican las subclaves durante el descifrado?**

A) En orden aleatorio · B) K1 a K16 · C) K16 a K1 · D) No se usan subclaves

<details><summary>Ver respuesta</summary>**C) K16 a K1.**</details>

## 🧠 Actividad de aprendizaje

1. Dibuja el flujo completo de DES.
2. Explica con tus palabras la función de una ronda Feistel.
3. Identifica las cuatro etapas de la función F.
4. Ejecuta el programa y cambia el mensaje.
5. Explica por qué DES ya no es apropiado para proteger información actual.

---

## 📌 Resumen

DES es un cifrador simétrico por bloques de 64 bits que utiliza 16 rondas Feistel. Su clave efectiva es de 56 bits. Su importancia es histórica y educativa, pero ya no es seguro para nuevos sistemas.

**Siguiente capítulo:** [03 – 3DES: Triple DES](03_3DES.md)
