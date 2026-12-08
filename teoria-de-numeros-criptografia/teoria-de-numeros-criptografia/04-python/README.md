# 🐍 4. Python

[🏠 Inicio](../README.md) · [📘 Introducción](../01-introduccion/README.md) · [🧮 Cálculos](../02-calculos/README.md) · [🔐 RSA](../03-rsa/README.md) · **🐍 Python** · [✍️ Ejercicios](../05-ejercicios/README.md)

---

Cada script **imprime el procedimiento paso a paso**, igual que en la pizarra, para que puedas comparar con tu desarrollo a mano.

> [!NOTE]
> Solo necesitas **Python 3.8+** (por `pow(a, -1, m)`). No hay dependencias externas.

## ▶️ Cómo ejecutar

```bash
cd 04-python
python inverso_modular.py
```

## 📂 Scripts

### 🧮 Fundamentos y cálculos

| Script | Qué hace | Teoría |
|:--|:--|:--|
| [`mcd_euclides.py`](mcd_euclides.py) | mcd paso a paso, coprimos, divisores, factorización | [MCD y Euclides](../01-introduccion/02-mcd-y-euclides.md) |
| [`inverso_modular.py`](inverso_modular.py) | Euclides extendido con tabla impresa, inverso por Euler | [Inverso modular](../02-calculos/01-inverso-modular.md) |
| [`congruencias.py`](congruencias.py) | $ax \equiv b \pmod n$ y sistemas con el TCR | [Congruencias](../02-calculos/02-congruencias-lineales.md) · [TCR](../02-calculos/03-sistemas-de-congruencias.md) |
| [`potencia_modular.py`](potencia_modular.py) | Exponenciación rápida en binario, reducción por Euler, $\varphi(n)$ | [Potencias](../02-calculos/04-potencias-modulares.md) |
| [`cifrado_afin.py`](cifrado_afin.py) | Cifrado afín con alfabeto español (27 letras) | [Aritmética modular](../01-introduccion/03-aritmetica-modular.md) |
| [`cifrado_congruencias.py`](cifrado_congruencias.py) | Cifrado con llave obtenida de un sistema de congruencias | [Cifrado con congruencias](../02-calculos/05-cifrado-con-congruencias.md) |

### 🔐 Carpeta [`rsa/`](rsa/README.md)

| Script | Qué hace |
|:--|:--|
| [`rsa/rsa_didactico.py`](rsa/rsa_didactico.py) | RSA con números pequeños, paso a paso |
| [`rsa/miller_rabin.py`](rsa/miller_rabin.py) | Test de primalidad + ronda explicada + Carmichael |
| [`rsa/rsa_real.py`](rsa/rsa_real.py) | Claves de 2048 bits, cifrar texto, descifrado con TCR |

## 👀 Ejemplo de salida

```text
$ python inverso_modular.py

🔎 Inverso de 9 mod 23   ( 9·x ≡ 1 mod 23 )
      q |      r |      s |      t    (r = s·23 + t·9)
   --------------------------------------
        |     23 |      1 |      0
        |      9 |      0 |      1
      2 |      5 |      1 |     -2
      1 |      4 |     -1 |      3
      1 |      1 |      2 |     -5
      4 |      0 |     -9 |     23
   Bézout: 1 = 2·23 + (-5)·9
   x = -5 ≡ 18 (mod 23)
   ✅ Comprobación: 9·18 = 162 = 7·23 + 1
```

## ⚡ Atajos de Python que conviene conocer

| Necesito… | Python |
|:--|:--|
| mcd | `math.gcd(a, b)` |
| Residuo | `a % n` (siempre positivo si `n > 0`) |
| Cociente y residuo | `divmod(a, b)` |
| Potencia modular | `pow(a, e, n)` |
| Inverso modular | `pow(a, -1, n)` |
| Número aleatorio seguro | `secrets.randbelow(n)`, `secrets.randbits(k)` |

> [!WARNING]
> Estos scripts son **didácticos**. Para aplicaciones reales usa librerías auditadas como [`cryptography`](https://cryptography.io/).
