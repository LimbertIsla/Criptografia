# 🔍 ¿Qué es la criptografía?

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Menú](README.md) · [Siguiente: Historia ➡️](02-historia.md)

---

## 📖 Origen de la palabra

| Griego | Significado |
|:--|:--|
| **kryptós** | oculto |
| **gráphein** | escribir |

→ **Criptografía = "escritura oculta"**

---

## 🧩 Vocabulario básico

```mermaid
flowchart LR
    P["📄 Texto plano<br>HOLA"] -- "cifrar<br>(algoritmo + clave)" --> C["🔒 Criptograma<br>KROD"]
    C -- "descifrar<br>(algoritmo + clave)" --> P
    C -. "criptoanálisis<br>(sin la clave)" .-> P
    style C fill:#ffebe9,stroke:#cf222e
```

| Término | Definición | Ejemplo |
|:--|:--|:--|
| **Texto plano** | Mensaje original, legible | `HOLA` |
| **Criptograma** | Mensaje cifrado | `KROD` |
| **Algoritmo** | Procedimiento matemático para cifrar/descifrar | César |
| **Clave** | Dato secreto que controla el algoritmo | desplazamiento 3 |
| **Criptografía** | Diseñar sistemas para proteger la información | |
| **Criptoanálisis** | Romper sistemas sin conocer la clave | análisis de frecuencias |
| **Criptología** | Criptografía + criptoanálisis | |

---

## ⚠️ Codificar, cifrar y resumir (hash) NO son lo mismo

| | ¿Usa clave? | ¿Se puede revertir? | Para qué sirve | Ejemplos |
|:--|:-:|:-:|:--|:--|
| **Codificar** | ❌ | ✅ cualquiera | Representar/transportar datos | ASCII, hex, Base64 |
| **Cifrar** | ✅ | ✅ solo con la clave | Confidencialidad | César, AES, RSA |
| **Hash** | ❌ | ❌ nunca | Integridad (huella digital) | SHA-256 |

> [!CAUTION]
> `aG9sYQ==` **no está cifrado**: es `hola` en Base64. Cualquiera lo revierte en un segundo. → Ver [Codificación y XOR](../02-codificacion-y-xor/README.md).

---

## 🛡️ ¿Qué protege la criptografía?

| Servicio | Pregunta que responde | Herramienta |
|:--|:--|:--|
| 🔒 **Confidencialidad** | ¿Solo lo lee quien debe? | Cifrado (AES, RSA) |
| ✅ **Integridad** | ¿Nadie lo modificó? | Hash, HMAC |
| 🪪 **Autenticidad** | ¿Viene de quien dice venir? | HMAC, firma digital |
| ✍️ **No repudio** | ¿El autor puede negar que lo envió? | Firma digital (asimétrica) |

> [!NOTE]
> **No repudio:** una persona no puede negar que realizó una acción porque existe una prueba que lo demuestra. Con una clave **compartida** (HMAC) no hay no repudio: cualquiera de los dos pudo generar la etiqueta.

---

## 🏛️ Principio de Kerckhoffs

> La seguridad de un sistema debe depender **solo del secreto de la clave**, no del secreto del algoritmo.

| ❌ Seguridad por oscuridad | ✅ Kerckhoffs |
|:--|:--|
| "Nadie sabe cómo funciona mi algoritmo" | Algoritmo **público y auditado** (AES, RSA) |
| Cuando se filtra el algoritmo, todo cae | Si se filtra una clave, se cambia la clave |

---

[⬅️ Menú](README.md) · [Siguiente: Historia ➡️](02-historia.md)
