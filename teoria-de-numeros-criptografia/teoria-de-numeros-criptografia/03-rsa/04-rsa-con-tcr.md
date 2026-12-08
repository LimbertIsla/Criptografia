# 🏎️ Descifrado rápido con el Teorema Chino del Resto

[⬅️ Anterior: Primos y Miller-Rabin](03-primos-y-miller-rabin.md) · [Menú RSA](README.md) · [Ejercicios ✍️](05-ejercicios-rsa.md)

---

## 💡 La idea

Alice conoce $p$ y $q$. En vez de calcular $C^d \bmod n$ con números de 2048 bits, hace **dos** cálculos con números de 1024 bits y los **recombina** con el TCR.

```mermaid
flowchart LR
    C["C"] --> P["m_p = C^(d mod p−1) mod p"]
    C --> Q["m_q = C^(d mod q−1) mod q"]
    P --> T["TCR"]
    Q --> T
    T --> M["M ✅"]
    style M fill:#2ea44f,color:#fff
```

¿Por qué se puede reducir el exponente? Por **Fermat**: módulo $p$, los exponentes se reducen módulo $p - 1$.

## 📝 Ejemplo: $p = 11$, $q = 17$, $d = 23$, $C = 147$

### ① Exponentes reducidos

$$
d_p = 23 \bmod 10 = 3 \qquad\qquad d_q = 23 \bmod 16 = 7
$$

### ② Descifrar en cada primo

<table>
<tr><th>Módulo 11</th><th>Módulo 17</th></tr>
<tr>
<td>

$$
\begin{aligned}
147 &\equiv 4 \pmod{11} \\
m_p &= 4^3 = 64 \equiv \mathbf{9}
\end{aligned}
$$

</td>
<td>

$$
\begin{aligned}
147 &\equiv 11 \pmod{17} \\
11^2 &= 121 \equiv 2 \\
11^4 &\equiv 4 \\
m_q &= 11^7 = 11^4 \cdot 11^2 \cdot 11 \equiv 4 \cdot 2 \cdot 11 = 88 \equiv \mathbf{3}
\end{aligned}
$$

</td>
</tr>
</table>

### ③ Recombinar con el TCR

$$
\begin{cases}
M \equiv 9 \pmod{11} \\
M \equiv 3 \pmod{17}
\end{cases}
$$

$$
\begin{aligned}
M &= 17k + 3 \\
17k + 3 &\equiv 9 \pmod{11} \\
6k &\equiv 6 \pmod{11} \\
k &\equiv 1 \pmod{11} \\
M &= 17 \cdot 1 + 3 = \boxed{20} \ ✅
\end{aligned}
$$

¡Los mismos números pequeños que en el [cifrado con congruencias](../02-calculos/05-cifrado-con-congruencias.md)!

## ⏱️ ¿Cuánto más rápido?

Del orden de **4 veces**: cada exponenciación trabaja con números de la mitad de tamaño (≈ 8× más barata) y se hacen dos. Resultado real de [`rsa_real.py`](../04-python/rsa/rsa_real.py) con RSA-2048:

```
⏱️  50 descifrados → normal 1.488 s | TCR 0.432 s (≈ 3.4× más rápido)
```

> [!NOTE]
> Por eso las claves privadas RSA reales (formato PKCS#1) guardan, además de $d$, los valores $p$, $q$, $d_p$, $d_q$ y $q^{-1} \bmod p$.

---

[⬅️ Anterior: Primos y Miller-Rabin](03-primos-y-miller-rabin.md) · [Menú RSA](README.md) · [Ejercicios ✍️](05-ejercicios-rsa.md)
