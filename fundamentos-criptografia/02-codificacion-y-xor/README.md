# 🔣 2. Codificación y XOR

**Autor: Limbert M. Isla · Ciberseguridad**

[🏠 Inicio](../README.md) · [📘 Fundamentos](../01-fundamentos/README.md) · **🔣 Codificación y XOR** · [🐍 Python](../03-python/README.md)

---

Antes de romper un cifrado hay que saber **leer los datos**. Un mismo mensaje puede aparecer como texto, números, hexadecimal, Base64 o un entero gigante. Esta sección enseña a pasar de uno a otro y a usar **XOR**, la operación base de casi todos los cifrados modernos.

## 🔄 El mapa: todo pasa por los bytes

```mermaid
flowchart TD
    T["📝 Texto<br>'Hi'"] -- ".encode()" --> B(("🧱 bytes<br>b'Hi'"))
    B -- ".decode()" --> T
    B -- "list(b)" --> O["🔢 Ordinales<br>[72, 105]"]
    O -- "bytes(lista)" --> B
    B -- ".hex()" --> H["🟪 Hexadecimal<br>'4869'"]
    H -- "bytes.fromhex()" --> B
    B -- "b64encode()" --> S["🟦 Base64<br>'SGk='"]
    S -- "b64decode()" --> B
    B -- "int.from_bytes()" --> I["🔟 Entero<br>18537"]
    I -- ".to_bytes()" --> B
    style B fill:#fff8c5,stroke:#9a6700
```

> [!TIP]
> **Regla de oro:** para pasar de un formato a otro, **siempre vuelve primero a bytes**.

## 📑 Contenido

| # | Tema | Herramienta clave |
|:-:|:--|:--|
| 1 | [Bytes y ASCII](01-bytes-y-ascii.md) | `ord()`, `chr()`, `.encode()`, `.decode()` |
| 2 | [Hexadecimal](02-hexadecimal.md) | `.hex()`, `bytes.fromhex()`, `[::-1]` |
| 3 | [Base64](03-base64.md) | `base64.b64encode()`, `b64decode()` |
| 4 | [Enteros ↔ bytes](04-enteros-y-bytes.md) | `int.from_bytes()`, `.to_bytes()` |
| 5 | [XOR](05-xor.md) | `^`, propiedades, ataques |
| 6 | [Cómo reconocer cada formato](06-como-reconocer.md) | Guía rápida para retos |
| ✅ | [Ejercicios resueltos](07-ejercicios-resueltos.md) | 10 retos explicados paso a paso |
| ✍️ | [Ejercicios propuestos](08-ejercicios-propuestos.md) | 10 retos nuevos con su bandera |

## 🏁 Formato de las banderas

Todas las respuestas tienen la forma:

```
crypto{texto_en_minusculas}
```

Esto sirve para **verificar** una solución y, en los retos de XOR, es un **texto plano conocido** que permite deducir la clave.

---

[➡️ Empezar: Bytes y ASCII](01-bytes-y-ascii.md)
