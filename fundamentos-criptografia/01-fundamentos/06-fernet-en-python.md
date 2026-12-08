# 📦 Fernet en Python

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: Cifrado asimétrico](05-cifrado-asimetrico.md) · [Menú](README.md) · [Ejercicios ✍️](ejercicios.md)

---

## 🧰 Instalación

```bash
pip install cryptography
```

## 1️⃣ Lo mínimo: cifrar y descifrar un texto

```python
from cryptography.fernet import Fernet

clave = Fernet.generate_key()          # 32 bytes aleatorios en Base64 url-safe
f = Fernet(clave)

token = f.encrypt("Hola clase".encode("utf-8"))    # str → bytes → token
mensaje = f.decrypt(token).decode("utf-8")         # token → bytes → str
```

> [!IMPORTANT]
> **Se cifran bytes, no texto.** Por eso son obligatorios `.encode()` (str → bytes) y `.decode()` (bytes → str). → Ver [Bytes y ASCII](../02-codificacion-y-xor/01-bytes-y-ascii.md).

### Experimentos para clase

| Experimento | Resultado | ¿Por qué? |
|:--|:--|:--|
| Cifrar 2 veces el mismo mensaje | Tokens **distintos** | IV aleatorio + timestamp |
| Descifrar con otra clave | `InvalidToken` | El HMAC no coincide: no existe "casi correcto" |
| Cambiar un carácter del token | `InvalidToken` | Integridad: se verifica antes de descifrar |
| `f.decrypt(token, ttl=60)` con un token viejo | `InvalidToken` | El timestamp permite rechazar tokens **vencidos** |

---

## 2️⃣ Cifrar archivos con contraseña

Una contraseña **no** sirve directamente como clave → se deriva con **PBKDF2**:

```mermaid
flowchart LR
    P["🔤 contraseña"] --> K["PBKDF2-HMAC-SHA256<br>600 000 iteraciones"]
    S["🧂 salt (16 B aleatorios)"] --> K
    K --> C["🔑 clave 32 B<br>→ Base64 url-safe"]
    C --> F["Fernet"]
    A["📄 archivo"] --> F
    F --> T["token"]
    S --> O["📁 archivo.cifrado =<br>salt + token"]
    T --> O
```

```python
kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=600_000)
clave = base64.urlsafe_b64encode(kdf.derive(password.encode("utf-8")))
```

El **salt se guarda al inicio del archivo** (no es secreto): para descifrar se leen primero esos 16 bytes y se vuelve a derivar la misma clave.

👉 Script completo: [`03-python/fernet_archivos.py`](../03-python/fernet_archivos.py)

```bash
python fernet_archivos.py cifrar    datos.txt
python fernet_archivos.py descifrar datos.txt.cifrado
python fernet_archivos.py hash      datos.txt
```

---

## 3️⃣ Anatomía de un token Fernet

Un token decodificado de Base64 url-safe tiene esta estructura:

| Versión | Timestamp | IV | Criptograma | HMAC |
|:-:|:-:|:-:|:-:|:-:|
| 1 byte | 8 bytes | 16 bytes | múltiplo de 16 bytes | 32 bytes |
| `0x80` | segundos desde 1970 | aleatorio | **AES-128-CBC** | SHA-256 |
| en claro | en claro | en claro | 🔒 **cifrado** | en claro |

> [!TIP]
> Todo token Fernet empieza con **`gAAAAA`**. ¿Por qué? El primer byte es `0x80` y el timestamp empieza con ceros: en Base64 eso se escribe `gAAAAA…`. ¡Así se reconoce a simple vista!

### 🔬 Ejemplo real: el archivo `datos.txt.cifrado` de clase

```bash
python anatomia_fernet.py datos.txt.cifrado
```

```text
⚠️  Se esperaban 16 bytes de salt antes del token y hay 27.
    El archivo fue alterado (¿se abrió o subió como texto?). No podrá descifrarse.

Versión        : 0x80  ✅ Fernet
Timestamp      : 1788349676  →  2026-09-02 11:47:56 UTC
IV (16 B)      : d438a1ea2eaa534f2ed38d204f134841
Criptograma    : 160 bytes = 10 bloques AES
  → el texto plano mide entre 144 y 159 bytes (por el relleno PKCS#7)
```

**¿Qué aprendemos sin conocer la contraseña?**

1. Se cifró el **2 de septiembre de 2026** a las 07:47 (hora de Bolivia): Fernet **no oculta cuándo** se cifró.
2. El archivo original medía **entre 144 y 159 bytes**: Fernet **no oculta el tamaño**.
3. El archivo está **dañado**: el salt binario se convirtió en caracteres `�` (UTF-8 `EF BF BD`) al tratarlo como texto. Sin el salt original es **imposible** derivar la clave, aunque se conozca la contraseña.

> [!CAUTION]
> **Lección práctica:** los archivos cifrados son **binarios**. Ábrelos siempre con `"rb"` / `"wb"` y nunca los copies, pegues o subas como texto.

---

## 4️⃣ Integridad con SHA-256

```python
import hashlib
hashlib.sha256(b"hola").hexdigest()
# 'b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79'
```

- Siempre **64 caracteres hex** (32 bytes), sin importar el tamaño del archivo.
- Un solo bit distinto → un hash **totalmente** diferente.
- Sirve para verificar que un archivo **no cambió**, pero **no** es cifrado: no se puede revertir.

---

[⬅️ Anterior: Cifrado asimétrico](05-cifrado-asimetrico.md) · [Menú](README.md) · [Ejercicios ✍️](ejercicios.md)
