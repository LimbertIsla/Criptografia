# 📝 RSA paso a paso: p = 11, q = 17

[⬅️ Anterior: ¿Cómo funciona?](01-como-funciona-rsa.md) · [Menú RSA](README.md) · [Siguiente: Primos y Miller-Rabin ➡️](03-primos-y-miller-rabin.md)

---

## 1️⃣ Generación de claves (Alice)

### Paso 1 · Elegir dos primos

$$
p = 11, \qquad q = 17
$$

### Paso 2 · Módulo y φ

$$
n = p \cdot q = 187 \qquad\qquad \varphi(n) = (p-1)(q-1) = 10 \cdot 16 = 160
$$

### Paso 3 · Elegir $e$

Debe cumplir $1 < e < 160$ y $\gcd(e, 160) = 1$. Como $160 = 2^5 \cdot 5$, $e$ no puede ser par ni múltiplo de 5:

| $e$ | $\gcd(e, 160)$ | ¿Válido? |
|:-:|:-:|:-:|
| 2 | 2 | ❌ |
| 3 | 1 | ✅ |
| 5 | 5 | ❌ |
| **7** | **1** | ✅ ← elegimos este |
| 9 | 1 | ✅ |

### Paso 4 · Calcular $d \equiv 7^{-1} \pmod{160}$

<table>
<tr><th>Euclides</th><th>Hacia atrás</th></tr>
<tr>
<td>

$$
\begin{aligned}
160 &= 22 \cdot 7 + 6 \\
7 &= 1 \cdot 6 + \mathbf{1} \\
6 &= 6 \cdot 1 + 0
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
1 &= 7 - 1 \cdot 6 \\
1 &= 7 - 1 \cdot (160 - 22 \cdot 7) \\
1 &= \mathbf{23} \cdot 7 - 1 \cdot 160
\end{aligned}
$$

</td>
</tr>
</table>

$$
d = 23 \qquad ✅ \ 7 \cdot 23 = 161 = 1 \cdot 160 + 1
$$

<table>
<tr>
<td align="center">🔓 <b>Clave pública</b><br><code>(e, n) = (7, 187)</code><br><sub>se puede compartir</sub></td>
<td align="center">🔒 <b>Clave privada</b><br><code>(d, n) = (23, 187)</code><br><sub>debe mantenerse en secreto</sub></td>
</tr>
</table>

---

## 2️⃣ Cifrado (Bob): $M = 20$

$$
C = 20^7 \bmod 187
$$

Cuadrados sucesivos ($7 = 4 + 2 + 1$):

| Potencia | Cálculo | mod 187 |
|:--|:--|:-:|
| $20^1$ | | 20 |
| $20^2$ | $400 - 2 \cdot 187$ | 26 |
| $20^4$ | $26^2 = 676 - 3 \cdot 187$ | 115 |

$$
20^7 = 20^4 \cdot 20^2 \cdot 20 \equiv 115 \cdot 26 \cdot 20 \pmod{187}
$$

$$
115 \cdot 26 = 2990 \equiv 185 \equiv -2 \quad\Rightarrow\quad -2 \cdot 20 = -40 \equiv -40 + 187 = \boxed{147}
$$

> [!IMPORTANT]
> **Fe de erratas:** en la diapositiva del capítulo aparece $C = 146$, pero el valor correcto es $\mathbf{C = 147}$. Se puede comprobar con `pow(20, 7, 187)` y porque $147^{23} \bmod 187$ devuelve exactamente $M = 20$. ¡Verificar siempre es parte del proceso! 🕵️

---

## 3️⃣ Descifrado (Alice): $M = 147^{23} \bmod 187$

$23 = 10111_2 = 16 + 4 + 2 + 1$

| Potencia | mod 187 | ¿Se usa? |
|:--|:-:|:-:|
| $147^1$ | 147 | ✅ |
| $147^2$ | 104 | ✅ |
| $147^4$ | 157 | ✅ |
| $147^8$ | 152 | — |
| $147^{16}$ | 103 | ✅ |

$$
M \equiv 147 \cdot 104 \cdot 157 \cdot 103 \pmod{187}
$$

| Producto parcial | mod 187 |
|:--|:-:|
| $147 \cdot 104$ | 141 |
| $141 \cdot 157$ | 71 |
| $71 \cdot 103$ | **20** |

$$
\boxed{M = 20} \ ✅ \ \text{Mensaje original recuperado}
$$

---

## 🐍 Compruébalo

```bash
python 04-python/rsa/rsa_didactico.py              # este ejemplo
python 04-python/rsa/rsa_didactico.py 61 53 17 65  # tus propios p q e M
```

---

[⬅️ Anterior: ¿Cómo funciona?](01-como-funciona-rsa.md) · [Menú RSA](README.md) · [Siguiente: Primos y Miller-Rabin ➡️](03-primos-y-miller-rabin.md)
