# ✍️ 5. Ejercicios resueltos y propuestos

[🏠 Inicio](../README.md) · [📘 Introducción](../01-introduccion/README.md) · [🧮 Cálculos](../02-calculos/README.md) · [🔐 RSA](../03-rsa/README.md) · [🐍 Python](../04-python/README.md) · **✍️ Ejercicios**

---

Cada carpeta trae primero **ejercicios resueltos**, explicados paso a paso tal como se resuelven en clase, y al final **ejercicios propuestos** con su resultado para que verifiques.

<table>
<tr>
<td width="33%" valign="top" align="center">

### 🔁 [Inverso modular](01-inverso-modular/README.md)

10 resueltos · 19 propuestos

Resultado negativo, base mayor que el módulo, base negativa, **cuando no existe**, Fermat, Euler y la clave de RSA

</td>
<td width="33%" valign="top" align="center">

### 🧩 [Sistemas de congruencias](02-sistemas-de-congruencias/README.md)

8 resueltos · 14 propuestos

Con coeficientes, **módulos no coprimos** (con y sin solución), congruencia imposible y problema aplicado

</td>
<td width="33%" valign="top" align="center">

### ⚡ [Exponentes](03-exponentes/README.md)

8 resueltos · 14 propuestos

Módulo **primo** (Fermat), módulo **compuesto** (Euler), base **no coprima**, truco del −1 y últimos dígitos

</td>
</tr>
</table>

## 🧭 Cómo estudiar con esta sección

```mermaid
flowchart LR
    A["📖 Teoría<br>(carpeta 02)"] --> B["✅ Ejercicios resueltos<br>leer y repetir a mano"]
    B --> C["✍️ Ejercicios propuestos<br>resolver solo"]
    C --> D{"¿Coincide con<br>el resultado?"}
    D -- sí --> E["🎉 Siguiente tema"]
    D -- no --> B
```

> [!TIP]
> Comprueba cualquier resultado en Python:
> ```python
> pow(7, -1, 26)    # inverso modular → 15
> pow(7, 23, 13)    # potencia modular → 2
> ```
