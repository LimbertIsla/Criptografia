# 🧩 Ejercicios · Sistemas de congruencias

<div align="center">

# 🔐 CIBERSEGURIDAD
### CRIPTOGRAFÍA Y ALGORITMOS DE CIFRADO

**GUÍA DE APRENDIZAJE**

---

# SISTEMA DE CONGRUENCIAS

**Autor:** Limbert M. Isla

**Área:** Ciberseguridad  
**Tema:** Teoria de numeros aplicado a la criptografia 

---

*Material didáctico de estudio*

</div>

---

[⬅️ Menú Ejercicios](../README.md) · [🏠 Inicio](../../README.md) · [📖 Teoría](../../02-calculos/03-sistemas-de-congruencias.md)

---

## 📑 Contenido

| | Archivo | Qué hay |
|:-:|:--|:--|
| ✅ | [Ejercicios resueltos](ejercicios-resueltos.md) | 8 ejercicios explicados paso a paso |
| ✍️ | [Ejercicios propuestos](ejercicios-propuestos.md) | 14 ejercicios con su resultado |

## 🗂️ Casos que se resuelven

| # | Caso | ¿Tiene solución? |
|:-:|:--|:-:|
| 1 | Básico: $x \equiv a_i$, módulos coprimos | ✅ |
| 2 | Con coeficientes $a_i x \equiv b_i$ | ✅ |
| 3 | Coeficiente **no coprimo** con su módulo | ✅ |
| 4 | **Módulos no coprimos** y compatibles | ✅ |
| 5 | **Módulos no coprimos** e incompatibles | ❌ |
| 6 | Tres congruencias con módulos no coprimos | ✅ |
| 7 | Una congruencia **imposible** | ❌ |
| 8 | Problema aplicado (los huevos) | ✅ |

## 🧭 ¿Qué hago primero?

```mermaid
flowchart TD
    A["Sistema aᵢx ≡ bᵢ (mod nᵢ)"] --> B["① Revisar cada congruencia:<br>g = mcd(aᵢ, nᵢ)"]
    B --> C{"¿g divide a bᵢ?"}
    C -- no --> X1["❌ Sin solución"]
    C -- sí --> D["Si g > 1: dividir entre g"]
    D --> E["② Revisar los módulos"]
    E --> F{"¿Coprimos dos a dos?"}
    F -- sí --> T["✅ Teorema Chino del Resto<br>solución única mod n₁·n₂·…"]
    F -- no --> G{"¿aᵢ ≡ aⱼ (mod mcd(nᵢ, nⱼ))<br>en cada par?"}
    G -- no --> X2["❌ Sin solución"]
    G -- sí --> H["✅ Solución única<br>mod mcm(n₁, n₂, …)"]
```

---

[➡️ Empezar con los ejercicios resueltos](ejercicios-resueltos.md)
