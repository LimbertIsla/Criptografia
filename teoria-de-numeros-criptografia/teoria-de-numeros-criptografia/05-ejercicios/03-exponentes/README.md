# ⚡ Ejercicios · Exponentes (potencias modulares)

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# EXPONENTES

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Menú Ejercicios](../README.md) · [🏠 Inicio](../../README.md) · [📖 Teoría](../../02-calculos/04-potencias-modulares.md)

---

## 📑 Contenido

| | Archivo | Qué hay |
|:-:|:--|:--|
| ✅ | [Ejercicios resueltos](ejercicios-resueltos.md) | 8 ejercicios explicados paso a paso |
| ✍️ | [Ejercicios propuestos](ejercicios-propuestos.md) | 14 ejercicios con su resultado |

## 🗂️ Casos que se resuelven

| # | Caso | ¿Qué teorema? | Ejemplo |
|:-:|:--|:--|:--|
| 1 | Módulo **primo**, coprimos | Fermat | $7^{23} \bmod 13$ |
| 2 | Módulo **primo**, exponente grande | Fermat | $3^{117} \bmod 19$ |
| 3 | Módulo **compuesto**, coprimos | Euler | $11^{345} \bmod 36$ |
| 4 | Últimos dos dígitos | Euler | $3^{2026} \bmod 100$ |
| 5 | Base $\equiv -1$ | Truco del −1 | $12^{50} \bmod 13$ |
| 6 | Módulo primo, **base múltiplo** del módulo | ❌ Ninguno | $26^{100} \bmod 13$ |
| 7 | Módulo compuesto, **no coprimos** | ❌ Euler no aplica → TCR o ciclos | $6^{100} \bmod 15$ |
| 8 | Módulo compuesto, **no coprimos** | ❌ Euler no aplica → TCR | $2^{100} \bmod 12$ |

## 🧭 ¿Qué hago primero?

```mermaid
flowchart TD
    A["a^e mod n"] --> R["Reducir la base: a mod n"]
    R --> B{"mcd(a, n) = 1?"}
    B -- sí --> C{"¿n es primo?"}
    C -- sí --> F["Fermat: φ(n) = n − 1"]
    C -- no --> E["Euler: φ(n) con la fórmula"]
    F --> X["Reducir exponente:<br>e mod φ(n)"]
    E --> X
    X --> T["Tabla de potencias<br>a¹, a², a⁴, a⁸ …<br>y multiplicar"]
    B -- no --> D{"¿n es primo?"}
    D -- sí --> Z["a ≡ 0 → resultado 0"]
    D -- no --> G["Separar n en factores coprimos,<br>calcular en cada uno<br>y unir con TCR<br>(o buscar el ciclo)"]
```

---

[➡️ Empezar con los ejercicios resueltos](ejercicios-resueltos.md)
