# ✍️ Ejercicios · Fundamentos

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Menú Fundamentos](README.md) · [🏠 Inicio](../README.md)

> [!TIP]
> Resuelve primero y luego compara con la columna **Resultado**. Verifica los cálculos con los scripts de [`03-python`](../03-python/README.md).

---

## 🧠 A. Conceptos

| # | Pregunta | Resultado |
|:-:|:--|:--|
| 1 | Un compañero dice que la contraseña `Y3JpcHRv` está "cifrada". ¿Tiene razón? | ❌ No. Es **Base64** (codificación) de `cripto`; se revierte sin clave. |
| 2 | Comparar el SHA-256 de un instalador con el publicado en la web oficial. ¿Qué servicio se protege? | **Integridad** |
| 3 | HTTPS impide que alguien en el WiFi lea tu contraseña. ¿Qué servicio? | **Confidencialidad** |
| 4 | Un contrato firmado digitalmente: el firmante no puede negar que lo firmó. ¿Qué servicio? | **No repudio** |
| 5 | Una API verifica un HMAC con clave compartida. ¿Qué servicios obtiene? ¿Obtiene no repudio? | **Integridad y autenticidad.** No hay no repudio: ambas partes conocen la clave. |
| 6 | Alice quiere que **solo Bob** lea su mensaje. ¿Con qué clave cifra? | Con la **clave pública de Bob** |
| 7 | Alice quiere demostrar que **ella** escribió el mensaje. ¿Con qué clave cifra? | Con **su clave privada** |
| 8 | Una empresa mantiene en secreto su algoritmo "propio" en lugar de usar AES. ¿Qué principio viola? | **Kerckhoffs**: la seguridad debe depender solo de la clave |
| 9 | ¿Por qué ECB es peligroso para cifrar una imagen? | Bloques iguales → criptogramas iguales: se **ven los patrones** |
| 10 | ¿El IV de CBC debe ser secreto? | **No.** Debe ser **aleatorio, impredecible y no repetirse** con la misma clave |
| 11 | ¿Para qué sirven el salt y las iteraciones en PBKDF2? | Salt: impide **tablas precalculadas**. Iteraciones: encarecen cada intento (**key stretching**) |
| 12 | ¿Qué cosas **no** oculta Fernet? | El **tamaño** del mensaje y el **momento** en que se cifró |

---

## 🔢 B. Cifrados clásicos

**César con alfabeto español de 27 letras** (`ABCDEFGHIJKLMNÑOPQRSTUVWXYZ`, A = 0):

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 13 | Cifra `ESCITALA` con $k = 5$ | `JXHNYFPF` |
| 14 | Descifra `LYURFRK` con $k = 10$ | `BOLIVIA` |
| 15 | Cifra `ZORRO` con $k = 4$ (¡cuidado con la vuelta!) | `DSVVS` |
| 16 | Un desplazamiento de 800 en el alfabeto de 27 letras, ¿a qué desplazamiento pequeño equivale? | $800 \bmod 27 = 17$ |

**Vigenère con alfabeto inglés de 26 letras** (A = 0):

| # | Ejercicio | Resultado |
|:-:|:--|:-:|
| 17 | Cifra `SEGURIDAD` con la clave `CLAVE` | `UPGPVKOAY` |
| 18 | Descifra `TMEVV` con la clave `RED` | `CIBER` |
| 19 | Cifra `CRIPTOGRAFIA` con la clave `PYTHON` | `RPBWHBVPTMWN` |

---

## 🔑 C. Cifrado simétrico y Fernet

| # | Ejercicio | Resultado |
|:-:|:--|:--|
| 20 | ¿Cuántas claves simétricas se necesitan para que **25** personas se comuniquen en pares? | $\frac{25 \cdot 24}{2} = 300$ |
| 21 | ¿Y para **50** personas? | $\frac{50 \cdot 49}{2} = 1225$ |
| 22 | Con PKCS#7 y bloques de 16 bytes, ¿qué relleno recibe un mensaje de **13** bytes? | 3 bytes `03 03 03` |
| 23 | ¿Y el texto `CRIPTOGRAFIA I` (14 bytes)? | 2 bytes `02 02` |
| 24 | ¿Y un mensaje de exactamente **16** bytes? | Un bloque completo: 16 bytes `10` (= 16) |
| 25 | El criptograma de un token Fernet mide **48 bytes**. ¿Entre qué tamaños estaba el texto plano? | Entre **32 y 47** bytes |
| 26 | El timestamp de un token Fernet es `1788349676`. ¿Qué fecha es? (`datetime.fromtimestamp`) | **2 de septiembre de 2026**, 11:47:56 UTC |
| 27 | ¿Cuántos caracteres hexadecimales tiene un hash SHA-256? | **64** (32 bytes) |

---

## 💻 D. Programación

| # | Reto | Resultado esperado |
|:-:|:--|:--|
| 28 | Usa `cifrado_cesar.py` para romper por fuerza bruta `KROD` (alfabeto inglés). | `HOLA` con $k = 3$ |
| 29 | Cifra un archivo con `fernet_archivos.py`, cambia **un byte** del `.cifrado` con un editor hexadecimal e intenta descifrarlo. | `InvalidToken` (el HMAC detecta la alteración) |
| 30 | Cifra el mismo archivo dos veces con la misma contraseña y compara con `anatomia_fernet.py`. | Salt, IV, timestamp y criptograma **distintos** |

---

[⬅️ Menú Fundamentos](README.md) · [Siguiente sección: 🔣 Codificación y XOR ➡️](../02-codificacion-y-xor/README.md)
