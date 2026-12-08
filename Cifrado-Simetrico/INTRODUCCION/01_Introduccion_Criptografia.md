# 🔐 01. Introducción a la criptografía

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# 01. INTRODUCCION

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Criptografía simétrica  

---

*Material didáctico de estudio*

</div>

---

> **Guía de aprendizaje** · Fundamentos para estudiar DES, 3DES y AES  
> Nivel: introductorio · Idioma: español

---

## 🎯 Objetivos de aprendizaje

Al terminar este capítulo podrás:

- Explicar con tus propias palabras qué es la criptografía.
- Diferenciar texto plano, texto cifrado, cifrado y descifrado.
- Reconocer la diferencia entre criptografía simétrica y asimétrica.
- Comprender qué son una clave, un bit, un byte y un bloque.
- Realizar operaciones XOR sencillas.
- Preparar Python para ejecutar los ejemplos de los siguientes capítulos.

## 1. ¿Qué es la criptografía?

La **criptografía** es el conjunto de técnicas matemáticas y computacionales que permiten proteger información. Su propósito es que los datos solo puedan ser comprendidos o verificados por quienes tienen autorización.

Piensa en un mensaje que deseas enviar a otra persona. Si alguien lo intercepta, no debería poder entender su contenido. La criptografía permite transformar ese mensaje mediante un algoritmo y una clave.

### Un ejemplo cotidiano

Imagina que Ana quiere enviar a Luis el mensaje:

`LA CLAVE ES 1234`

Antes de enviarlo, utiliza un algoritmo y una clave secreta para transformarlo en una secuencia que no sea comprensible a simple vista. Luis utiliza el procedimiento correspondiente y la clave adecuada para recuperar el mensaje.

## 2. Conceptos esenciales

| Concepto | Significado |
|---|---|
| Texto plano (*plaintext*) | Información original que se desea proteger. |
| Texto cifrado (*ciphertext*) | Resultado ilegible producido por el cifrado. |
| Cifrado (*encryption*) | Transformación del texto plano en texto cifrado. |
| Descifrado (*decryption*) | Proceso que recupera el texto original. |
| Algoritmo | Conjunto definido de operaciones matemáticas. |
| Clave (*key*) | Valor que controla el funcionamiento del algoritmo. |

## 3. ¿Cómo funciona el cifrado?

```mermaid
flowchart LR
    A["📝 Texto plano"] --> B["🔒 Algoritmo de cifrado"]
    K["🗝️ Clave"] --> B
    B --> C["📦 Texto cifrado"]
    C --> D["🔓 Algoritmo de descifrado"]
    K2["🗝️ Clave correcta"] --> D
    D --> E["📝 Texto recuperado"]
```

**Idea importante:** el algoritmo puede ser conocido públicamente. La seguridad debe depender de mantener protegida la clave, no de ocultar cómo funciona el algoritmo.

## 4. Tipos de criptografía

### 4.1 Criptografía simétrica

Utiliza una misma clave secreta para cifrar y descifrar (o claves relacionadas que permiten ambas operaciones).

```mermaid
flowchart LR
    A["Mensaje original"] --> B["Cifrado"]
    K["Una clave secreta"] --> B
    B --> C["Mensaje cifrado"]
    C --> D["Descifrado"]
    K --> D
    D --> E["Mensaje original"]
```

**Ejemplo:** DES, 3DES y AES son algoritmos de cifrado simétrico.

**Ventaja:** suele ser rápida y adecuada para proteger grandes cantidades de datos.

**Desafío:** emisor y receptor necesitan compartir la clave de forma segura.

### 4.2 Criptografía asimétrica

Utiliza un par de claves matemáticamente relacionadas:

- **Clave pública:** puede compartirse.
- **Clave privada:** debe mantenerse secreta.

Se utiliza, entre otras cosas, para intercambio de claves y firmas digitales. No es el tipo de cifrado que estudiaremos en detalle en los capítulos DES, 3DES y AES.

## 5. Conceptos de datos: bit, byte y bloque

### Bit

Es la unidad mínima de información digital. Solo puede tomar dos valores: `0` o `1`.

### Byte

Un byte está formado por **8 bits**.

Ejemplo:

`01000001` = 8 bits = 1 byte.

### Bloque

Un cifrador por bloques procesa la información en grupos de tamaño fijo. Si el mensaje no completa un bloque, algunos modos de operación requieren un mecanismo de relleno (*padding*).

| Algoritmo | Tamaño de bloque |
|---|---:|
| DES | 64 bits |
| 3DES | 64 bits |
| AES | 128 bits |

**Atención:** el tamaño de bloque no es lo mismo que el tamaño de la clave.

## 6. La operación XOR

XOR (OR exclusivo) es una operación lógica fundamental en muchos algoritmos criptográficos.

| A | B | A XOR B |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Regla fácil de recordar:

- Si los bits son iguales, el resultado es `0`.
- Si los bits son diferentes, el resultado es `1`.

### Ejemplo paso a paso

```text
  10110100
XOR 01101100
  --------
  11011000
```

Una propiedad importante es:

`A XOR B XOR B = A`

Por eso XOR aparece en diferentes operaciones de cifrado y descifrado.

## 7. ¿Qué necesitamos para las prácticas?

Para ejecutar los ejemplos de los siguientes capítulos se recomienda:

1. Python 3 instalado.
2. Un editor como Visual Studio Code, PyCharm o IDLE.
3. La biblioteca **PyCryptodome**.
4. Una terminal o consola para ejecutar los programas.

Instalación:

```bash
python -m pip install pycryptodome
```

Comprobar la instalación:

```bash
python -c "from Crypto.Cipher import AES, DES, DES3; print('PyCryptodome instalado correctamente')"
```

> 💡 **Consejo:** si el comando `python` no funciona en tu equipo, prueba `py` en Windows o `python3` en Linux/macOS.

## 8. Seguridad: una diferencia importante

DES y 3DES se estudian por su valor histórico y educativo, pero ya no deben elegirse para nuevos sistemas. DES tiene una clave efectiva demasiado corta y 3DES también está retirado para usos modernos.

AES es una opción moderna y ampliamente utilizada. En aplicaciones reales, además del algoritmo, hay que elegir correctamente el modo de operación, proteger las claves y verificar la autenticidad de los datos. Para muchos usos nuevos se prefiere un modo autenticado como AES-GCM.

## 9. Comprueba lo aprendido

**1. ¿Qué es el texto plano?**

A) El resultado del cifrado  
B) El mensaje original  
C) La clave secreta  
D) El algoritmo

<details>
<summary>Ver respuesta</summary>

**B) El mensaje original.**
</details>

**2. ¿Qué tipo de criptografía utiliza DES?**

A) Asimétrica  
B) Simétrica  
C) De clave pública  
D) Ninguna

<details>
<summary>Ver respuesta</summary>

**B) Simétrica.**
</details>

**3. ¿Cuántos bits tiene un byte?**

A) 4  
B) 8  
C) 16  
D) 64

<details>
<summary>Ver respuesta</summary>

**B) 8 bits.**
</details>

**4. ¿Qué resultado produce XOR cuando los dos bits son iguales?**

A) 1  
B) 0  
C) 2  
D) Depende de la clave

<details>
<summary>Ver respuesta</summary>

**B) 0.**
</details>

## 10. Actividad práctica

1. Escribe un mensaje corto que quieras proteger.
2. Identifica cuál sería el texto plano.
3. Explica qué significa cifrarlo.
4. Dibuja el proceso de cifrado y descifrado.
5. Resuelve manualmente: `11001010 XOR 10101100`.

**Solución del ejercicio XOR:**

```text
  11001010
XOR 10101100
  --------
  01100110
```

---

## 📌 Resumen del capítulo

- La criptografía protege información mediante técnicas matemáticas y computacionales.
- El cifrado transforma texto plano en texto cifrado.
- El descifrado recupera el mensaje.
- DES, 3DES y AES son algoritmos simétricos.
- Un byte tiene 8 bits.
- DES y 3DES están obsoletos para nuevos sistemas; AES es la alternativa moderna de esta comparación.

**Siguiente capítulo:** [02 – DES: Data Encryption Standard](02_DES.md)
