# 🐍 3. Python

**Autor: Limbert M. Isla · Ciberseguridad**

[🏠 Inicio](../README.md) · [📘 Fundamentos](../01-fundamentos/README.md) · [🔣 Codificación y XOR](../02-codificacion-y-xor/README.md) · **🐍 Python**

---

Los scripts de clase **mejorados y comentados**. Se mantiene el estilo con clases y *getters* de los originales.

## 📂 Scripts

| Script | Qué hace | Teoría |
|:--|:--|:--|
| [`herramientas.py`](herramientas.py) | Funciones de conversión: texto, ordinales, hex, Base64, binario, enteros y XOR | [Codificación](../02-codificacion-y-xor/README.md) |
| [`cifrado_cesar.py`](cifrado_cesar.py) | César con 26 o 27 letras, descifrado y **fuerza bruta** | [Clásicos](../01-fundamentos/03-cifrados-clasicos.md) |
| [`cifrado_vigenere.py`](cifrado_vigenere.py) | Vigenère con clave que se repite sola y respeta espacios | [Clásicos](../01-fundamentos/03-cifrados-clasicos.md) |
| [`cifrado_xor.py`](cifrado_xor.py) | XOR con clave repetida + **ataque de diccionario** con [`claves.txt`](claves.txt) | [XOR](../02-codificacion-y-xor/05-xor.md) |
| [`fernet_archivos.py`](fernet_archivos.py) | Cifra/descifra archivos con contraseña (PBKDF2 + Fernet) y calcula SHA-256 | [Fernet](../01-fundamentos/06-fernet-en-python.md) |
| [`anatomia_fernet.py`](anatomia_fernet.py) | Muestra versión, fecha, IV, tamaño y HMAC de un token | [Fernet](../01-fundamentos/06-fernet-en-python.md) |
| [`generar_ejercicios.py`](generar_ejercicios.py) | 👩‍🏫 Genera una práctica nueva a partir de tus banderas | [Propuestos](../02-codificacion-y-xor/08-ejercicios-propuestos.md) |

## ▶️ Ejecutar

```bash
cd 03-python
pip install cryptography                              # solo para Fernet

python herramientas.py
python cifrado_cesar.py
python cifrado_vigenere.py
python cifrado_xor.py
python fernet_archivos.py cifrar datos.txt
python fernet_archivos.py descifrar datos.txt.cifrado
python anatomia_fernet.py datos.txt.cifrado
python generar_ejercicios.py
```

## 🛠️ Qué se corrigió respecto a los scripts de clase

| Script original | Detalle | Corrección |
|:--|:--|:--|
| `Cifrado_Cesar.py` | `if posicion >= 26` no cubre desplazamientos negativos (descifrar) | Se aplica siempre `% n` |
| `cifrado_vigenere.py` | Había que escribir la clave ya repetida (`PYTHONPYT`) | La clave se repite con `i % len(clave)` |
| `Cifrado_simetrico.py` | `cifrar()` usaba la variable **global** `clave`, no `self.getClave()` | Usa el atributo del objeto |
| `Cifrado_simetrico.py` | `chr()`/`ord()` fallan con tildes y ñ (no son 1 byte) | Se trabaja con `bytes` y UTF-8 |
| `Cifrado_simetrico.py` | El ataque imprimía **todas** las claves | Filtra por UTF-8 válido y ≥ 90 % letras |
| `cifrado_simetrico_fernet_archivos.py` | El nombre de salida solo funcionaba con `.txt` | Usa `os.path.splitext` |
| `cifrado_simetrico_fernet_archivos.py` | Contraseña incorrecta → error sin capturar | Captura `InvalidToken` |
| Todos | Rutas fijas `D:/Universidad/...` y `os.system("cls")` | Rutas por parámetro, multiplataforma |

> [!WARNING]
> Estos scripts son **didácticos**. Para proteger datos reales usa directamente librerías auditadas (`cryptography`) y nunca XOR con claves cortas.
