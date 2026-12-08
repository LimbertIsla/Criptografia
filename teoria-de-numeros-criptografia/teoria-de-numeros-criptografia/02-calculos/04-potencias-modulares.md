# ⚡ Potencias modulares · Teoremas de Euler y Fermat

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# POTENCIAS MODULARES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Anterior: Sistemas · TCR](03-sistemas-de-congruencias.md) · [Menú](README.md) · [Siguiente: Cifrado con congruencias ➡️](05-cifrado-con-congruencias.md)

---

## 🤔 El problema

¿Cuánto es $7^{23} \bmod 13$? Calcular $7^{23}$ da un número de **20 cifras**. En RSA los exponentes tienen **600 cifras**: imposible calcular la potencia completa. Necesitamos dos ideas:

1. **Reducir el exponente** con Euler / Fermat.
2. **Exponenciación rápida** (cuadrados sucesivos).

---

## 📜 Los teoremas

<table>
<tr>
<th>🟦 Teorema de Euler</th>
<th>🟩 Pequeño Teorema de Fermat</th>
</tr>
<tr>
<td>

Si $\gcd(a, n) = 1$:

$$a^{\varphi(n)} \equiv 1 \pmod n$$

Sirve para **cualquier** $n$ (primo o compuesto).

</td>
<td>

Si $p$ es primo y $p \nmid a$:

$$a^{p-1} \equiv 1 \pmod p$$

Es el caso particular de Euler cuando $n$ es primo ($\varphi(p) = p - 1$).

</td>
</tr>
</table>

### 🎁 Consecuencia: los exponentes se reducen módulo $\varphi(n)$

$$
a^{e} \equiv a^{\,e \bmod \varphi(n)} \pmod n
$$

---

## 📝 Ejemplo 1: $7^{23} \bmod 13$

$a = 7$, $n = 13$ (primo) → $\varphi(13) = 12$ y $\gcd(7, 13) = 1$ ✔

**Por Euler/Fermat:** $\ 7^{12} \equiv 1 \pmod{13}$

**Tabla de cuadrados sucesivos:**

| Potencia | Cálculo | mod 13 |
|:--|:--|:-:|
| $7^1$ | | 7 |
| $7^2$ | $49 = 3 \cdot 13 + 10$ | 10 |
| $7^4$ | $10^2 = 100 = 7 \cdot 13 + 9$ | 9 |
| $7^8$ | $9^2 = 81 = 6 \cdot 13 + 3$ | 3 |

**Descomponemos el exponente:** $23 = 12 + 8 + 2 + 1$

$$
7^{23} = 7^{12} \cdot 7^{8} \cdot 7^{2} \cdot 7^{1} \equiv 1 \cdot 3 \cdot 10 \cdot 7 = 210 \equiv \boxed{2} \pmod{13}
$$

> [!WARNING]
> ¡Cuidado! Al separar el exponente las potencias se **multiplican**, no se suman:
> $a^{m+n} = a^m \cdot a^n$. (Si sumáramos $1 + 3 + 10 + 7 = 21 \equiv 8$, daría un resultado **incorrecto**.)

## 📝 Ejemplo 2: $3^{100} \bmod 7$

$\varphi(7) = 6$ y $100 = 16 \cdot 6 + 4$:

$$
3^{100} = (3^6)^{16} \cdot 3^4 \equiv 1^{16} \cdot 81 \equiv \boxed{4} \pmod 7
$$

---

## 🚀 Exponenciación rápida (cuadrado y multiplicación)

Escribimos el exponente **en binario** y solo multiplicamos las potencias donde hay un **1**:

$23 = 10111_2 = 16 + 4 + 2 + 1$

| Bit | Potencia | mod 13 | ¿Se usa? |
|:-:|:--|:-:|:-:|
| 1 | $7^1$ | 7 | ✅ |
| 1 | $7^2$ | 10 | ✅ |
| 1 | $7^4$ | 9 | ✅ |
| 0 | $7^8$ | 3 | — |
| 1 | $7^{16}$ | 9 | ✅ |

$$
7^{23} \equiv 7 \cdot 10 \cdot 9 \cdot 9 = 5670 \equiv \boxed{2} \pmod{13} \ ✅
$$

En lugar de 22 multiplicaciones hacemos ~$\log_2(23) \approx 5$ cuadrados. Para un exponente de 2048 bits: **≈ 2048 pasos en vez de $2^{2048}$**.

---

## 🔐 ¿Por qué importa en criptografía?

| Aplicación | Fórmula |
|:--|:--|
| Corrección de RSA | si $ed \equiv 1 \pmod{\varphi(n)}$ → $(m^e)^d \equiv m \pmod n$ |
| Inverso alternativo | $a^{-1} \equiv a^{\varphi(n) - 1} \pmod n$ |
| Test de primalidad | Fermat y Miller-Rabin → ver [Primos](../03-rsa/03-primos-y-miller-rabin.md) |

## 🐍 En Python

```python
pow(7, 23, 13)   # 2  ← Python ya usa exponenciación rápida
```

👉 [`04-python/potencia_modular.py`](../04-python/potencia_modular.py) muestra el binario bit por bit y la reducción por Euler.

---

[⬅️ Anterior: Sistemas · TCR](03-sistemas-de-congruencias.md) · [Menú](README.md) · [Siguiente: Cifrado con congruencias ➡️](05-cifrado-con-congruencias.md) · [✍️ Practicar este tema](../05-ejercicios/03-exponentes/README.md)
