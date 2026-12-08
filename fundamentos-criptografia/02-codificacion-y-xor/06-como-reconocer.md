# 🔎 Cómo reconocer cada formato

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: XOR](05-xor.md) · [Menú](README.md) · [Ejercicios resueltos ➡️](07-ejercicios-resueltos.md)

---

## 🧭 Diagrama de decisión

```mermaid
flowchart TD
    A["Tengo una cadena"] --> B{"¿Es una lista<br>de números ≤ 255?"}
    B -- sí --> O["🔢 Ordinales → bytes(lista)"]
    B -- no --> C{"¿Solo dígitos 0-9<br>y muy larga?"}
    C -- sí --> I["🔟 Entero → to_bytes()"]
    C -- no --> D{"¿Solo 0-9 a-f<br>y longitud par?"}
    D -- sí --> H["🟪 Hex → bytes.fromhex()"]
    D -- no --> E{"¿A-Z a-z 0-9 + / =<br>longitud múltiplo de 4?"}
    E -- sí --> S["🟦 Base64 → b64decode()"]
    E -- no --> F{"¿Empieza con 0 y 1<br>en grupos de 8?"}
    F -- sí --> BI["Binario → int(g, 2)"]
    H --> R{"¿El resultado es<br>texto legible?"}
    S --> R
    O --> R
    I --> R
    R -- "sí, y es crypto{...}" --> OK["🏁 ¡Bandera!"]
    R -- "sí, pero no es la bandera" --> A
    R -- "no, son bytes raros" --> X["⊕ Probablemente XOR:<br>usa texto plano conocido o fuerza bruta"]
    style OK fill:#2ea44f,color:#fff
```

---

## 📋 Firmas para memorizar

| Si ves… | Es… | Porque… |
|:--|:--|:--|
| `99, 114, 121, 112, 116, 111, 123` | ordinales de `crypto{` | c=99, r=114… |
| `63727970746f7b` | hex de `crypto{` | |
| `Y3J5cHRv` | Base64 de `crypto` | |
| `gAAAAA…` | token **Fernet** | versión `0x80` en Base64 url-safe |
| 64 caracteres hex | posible **SHA-256** | 32 bytes |
| Hex que al decodificar da **texto ASCII** | hay **otra capa** | p. ej. Base64 escondido dentro de hex |

> [!TIP]
> **Las capas se quitan en orden inverso** al que se pusieron. Si se aplicó "Base64 → hex", primero se deshace el hex y después el Base64. Sigue quitando capas mientras el resultado sea texto imprimible que **no** sea todavía la bandera.

## 🧪 Validar antes de seguir

```python
def es_imprimible(b: bytes) -> bool:
    return all(32 <= x <= 126 for x in b)

def es_bandera(b: bytes) -> bool:
    return b.startswith(b"crypto{") and b.endswith(b"}")
```

En la fuerza bruta, **no basta** con que algo "parezca" texto: exige que sea **la bandera**. Encadenar condiciones (formato válido **y** empieza con `crypto{` **y** termina con `}`) elimina los falsos positivos.

---

[⬅️ Anterior: XOR](05-xor.md) · [Menú](README.md) · [Ejercicios resueltos ➡️](07-ejercicios-resueltos.md)
