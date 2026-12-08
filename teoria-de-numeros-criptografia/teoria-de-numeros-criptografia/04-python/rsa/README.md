# 🔐 Código RSA

[⬅️ Volver a Python](../README.md) · [📖 Teoría de RSA](../../03-rsa/README.md)

---

```mermaid
flowchart LR
    MR["miller_rabin.py<br>🎲 ¿es primo?"] --> REAL["rsa_real.py<br>🏭 claves de 2048 bits"]
    DID["rsa_didactico.py<br>📝 p = 11, q = 17"]
```

| Orden | Script | Para qué |
|:-:|:--|:--|
| 1 | [`rsa_didactico.py`](rsa_didactico.py) | Entender el algoritmo con números pequeños |
| 2 | [`miller_rabin.py`](miller_rabin.py) | Ver cómo se decide si un número es primo |
| 3 | [`rsa_real.py`](rsa_real.py) | RSA con tamaño real y descifrado con TCR |

## ▶️ Ejecutar

```bash
cd 04-python/rsa
python rsa_didactico.py                 # ejemplo de clase
python rsa_didactico.py 61 53 17 65     # p q e M personalizados
python miller_rabin.py
python rsa_real.py
```

## 👀 Salida de `rsa_didactico.py`

```text
1️⃣  GENERACIÓN DE CLAVES (Alice)
   Primos:  p = 11, q = 17
   Módulo:  n = p·q = 187
   φ(n) = (p−1)(q−1) = 10·16 = 160
   → Elegimos e = 7
   Clave privada: d ≡ e⁻¹ (mod φ(n))  →  d = 23
   🔓 Clave pública  (e, n) = (7, 187)
   🔒 Clave privada  (d, n) = (23, 187)

2️⃣  CIFRADO (Bob usa la clave pública)
   C = M^e mod n = 20^7 mod 187 = 147

3️⃣  DESCIFRADO (Alice usa la clave privada)
   M = C^d mod n = 147^23 mod 187 = 20
   ✅ Mensaje recuperado: M = 20
```

> [!CAUTION]
> `rsa_real.py` implementa **RSA de libro de texto** (sin relleno OAEP). Es perfecto para aprender, pero **no** para proteger datos reales.
