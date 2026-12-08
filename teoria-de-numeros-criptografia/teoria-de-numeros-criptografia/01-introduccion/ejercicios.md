# ✍️ Ejercicios · Introducción

[⬅️ Menú Introducción](README.md) · [🏠 Inicio](../README.md)

> [!TIP]
> Intenta resolver cada ejercicio **antes** de abrir la solución. Haz clic en ▶️ para desplegarla.

---

### 1️⃣ Contar con divisibilidad

Sin usar fórmulas, solo con `b % a == 0`:

- a) ¿Cuántos enteros de 1 a 500 son divisibles entre 7?
- b) ¿Cuántos son divisibles entre 4 **y** entre 6 a la vez?
- c) Escribe `divisores(n)`, que devuelva la lista de divisores de $n$.

<details>
<summary>▶️ Ver solución</summary>

```python
sum(1 for i in range(1, 501) if i % 7 == 0)                 # a) 71
sum(1 for i in range(1, 501) if i % 4 == 0 and i % 6 == 0)  # b) 41

def divisores(n):                                           # c)
    return [d for d in range(1, n + 1) if n % d == 0]
```

💡 En b), ser divisible entre 4 y 6 equivale a ser divisible entre $\text{mcm}(4, 6) = 12$.

</details>

---

### 2️⃣ Coprimos

Usando `mcd_euclides`, halla los enteros $b > 1$ (por ejemplo hasta 100) que sean coprimos con **360** y con **210** a la vez.

<details>
<summary>▶️ Ver pista</summary>

$360 = 2^3 \cdot 3^2 \cdot 5$ y $210 = 2 \cdot 3 \cdot 5 \cdot 7$. Un número es coprimo con ambos si **no** es divisible entre 2, 3, 5 ni 7.

```python
from math import gcd
[b for b in range(2, 101) if gcd(b, 360) == 1 and gcd(b, 210) == 1]
```

</details>

---

### 3️⃣ Método tradicional contra Euclides

Calcula $\gcd(7056, 1764)$ de las dos formas y cuenta las divisiones.

<details>
<summary>▶️ Ver solución</summary>

**Factorizando:** $7056 = 2^4 \cdot 3^2 \cdot 7^2$, $1764 = 2^2 \cdot 3^2 \cdot 7^2$ → $\gcd = 2^2 \cdot 3^2 \cdot 7^2 = 1764$

**Euclides:** $7056 = 4 \cdot 1764 + 0$ → $\gcd = 1764$ en **una sola división** ⚡

</details>

---

### 4️⃣ El atacante y n = 221

Un atacante intercepta $n = 221$, construido como $n = p \cdot q$ con $p, q$ primos. Halla $p$, $q$ y $\gcd(p, q)$.

<details>
<summary>▶️ Ver solución</summary>

Probando primos hasta $\sqrt{221} \approx 14.8$: $221 = 13 \cdot 17$. Como son primos distintos, $\gcd(13, 17) = 1$.

🔐 Con números pequeños "romper" RSA es trivial: por eso se usan primos de 1024 bits o más.

</details>

---

### 5️⃣ Comunicación codificada

Un analista obtiene:

```
U0VTVF9JRDoxMDAwMDM7
UEFSQU1fQjoxMDAwMDk=
```

¿Existe relación numérica entre los parámetros? Si existe, identifica su máximo común divisor.

<details>
<summary>▶️ Ver pista</summary>

El `=` final delata que es **Base64**:

```python
import base64
base64.b64decode("U0VTVF9JRDoxMDAwMDM7")
```

</details>

<details>
<summary>▶️ Ver solución</summary>

Se decodifica a `SEST_ID:100003;` y `PARAM_B:100009`.

$100003$ es primo y $100009 = 7^2 \cdot 13 \cdot 157$, así que $\gcd(100003, 100009) = 1$: **son coprimos**, no comparten factores.

</details>

---

### 6️⃣ El número secreto k

Para un parámetro $n = 84$, el número secreto $k$ debe cumplir $\gcd(84, k) = 1$ y $k \ge 10$. Calcula el producto de los **primeros 10** valores posibles de $k$, su descomposición en primos y cuántos divisores tiene.

<details>
<summary>▶️ Ver solución</summary>

$84 = 2^2 \cdot 3 \cdot 7$, así que $k$ no puede ser múltiplo de 2, 3 ni 7:

$$k \in \{11, 13, 17, 19, 23, 25, 29, 31, 37, 41\}$$

Producto $= 36\,220\,269\,467\,525 = 5^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19 \cdot 23 \cdot 29 \cdot 31 \cdot 37 \cdot 41$

Número de divisores: $(2+1) \cdot 2^9 = 1536$ (son demasiados para listarlos a mano: genera la lista con `divisores()`).

</details>

---

### 7️⃣ Auditoría de sesiones

Se recuperó el siguiente bloque:

```
U0VTVElPTj0xNDM7S0VZMT0xODc7S0VZMj0yMjE7
UEFSQT0zMjMxOzsxNzE7
```

Identifica los valores numéricos y determina si hay relación entre ellos a nivel de factores primos.

<details>
<summary>▶️ Ver solución</summary>

Decodificado: `SESTION=143;KEY1=187;KEY2=221;` y `PARA=3231;;171;`

| Valor | Factores |
|--:|:--|
| 143 | $11 \cdot 13$ |
| 187 | $11 \cdot 17$ |
| 221 | $13 \cdot 17$ |
| 171 | $3^2 \cdot 19$ |
| 3231 | $3^2 \cdot 359$ |

🔎 **143, 187 y 221** se construyeron con los mismos tres primos {11, 13, 17}: cada par comparte un factor, así que basta un `gcd` para factorizarlos (¡un error grave en RSA!). **171 y 3231** comparten $3^2 = 9$.

Valor menor: **143** · Valor mayor: **3231**.

</details>

---

[⬅️ Menú Introducción](README.md) · [Siguiente sección: 🧮 Cálculos ➡️](../02-calculos/README.md)
