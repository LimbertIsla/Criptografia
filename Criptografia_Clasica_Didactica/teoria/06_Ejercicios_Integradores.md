# 🧩 06. Ejercicios integradores resueltos

**Autor: Limbert M. Isla · Área: Ciberseguridad**

Este capítulo reúne problemas para distinguir los cifrados y practicar el razonamiento completo.

## Problema 1. Identificar sustitución o transposición

Un mensaje original contiene 12 letras E. El criptograma también contiene 12 letras E y mantiene exactamente el conteo de todas las demás letras, pero las letras aparecen en otro orden.

**Pregunta:** ¿qué familia es más probable?

**Solución:** transposición. La transposición no cambia las letras, solo sus posiciones. Una sustitución podría cambiar la frecuencia de E al reemplazarla por otro símbolo.

## Problema 2. César

Cifrar `SOL` con clave 5, alfabeto de 27 letras `ABCDEFGHIJKLMNÑOPQRSTUVWXYZ`.

| Letra | Valor | Operación | Resultado |
|---|---:|---|---|
| S | 19 | (19+5) mod 27 = 24 | X |
| O | 15 | (15+5) mod 27 = 20 | U |
| L | 11 | (11+5) mod 27 = 16 | Q |

Resultado: `XUQ`.

Descifrado:
- X=24 → (24−5) mod 27 = 19 = S
- U=20 → 15 = O
- Q=16 → 11 = L

Se recupera `SOL`.

## Problema 3. Afín

Cifrar `NO` con a=5, b=8, n=27.

- N=13: (5×13+8) mod 27 = 73 mod 27 = 19 = S.
- O=15: (5×15+8) mod 27 = 83 mod 27 = 2 = C.

Resultado: `SC`.

Descifrado usa el inverso de 5 módulo 27, que es 11:
- S=19: 11(19−8) mod 27 = 121 mod 27 = 13 = N.
- C=2: 11(2−8) mod 27 = −66 mod 27 = 15 = O.

## Problema 4. Vigenère

Cifrar `RED` con clave `SOL`, alfabeto A–Z.

- R=17 y S=18: (17+18) mod 26 = 9 = J.
- E=4 y O=14: (4+14) mod 26 = 18 = S.
- D=3 y L=11: (3+11) mod 26 = 14 = O.

Resultado: `JSO`.

## Problema 5. Playfair

Matriz con clave PYTHON:

| | | | | |
|---|---|---|---|---|
| P | Y | T | H | O |
| N | A | B | C | D |
| E | F | G | I | K |
| L | M | Q | R | S |
| U | V | W | X | Z |

Cifrar `HI`:
- H: fila 1, columna 4.
- I: fila 3, columna 4.
- Están en la misma columna.
- Bajamos una fila: H→C; I→R.

Resultado: `CR`.

## Problema 6. Transposición

Cifrar `HOLAAMIGOS` con 3 columnas.

Se escribe por filas:

| Columna 1 | Columna 2 | Columna 3 |
|---|---|---|
| H | O | L |
| A | A | M |
| I | G | O |
| S | — | — |

Leemos por columnas:
- Columna 1: HAIS
- Columna 2: OAG
- Columna 3: LMO

Resultado: `HAISOAGLMO`.

Para descifrar:
- Longitudes de las columnas: 4, 3 y 3.
- Repartimos `HAIS` / `OAG` / `LMO`.
- Leemos por filas: H O L / A A M / I G O / S.
- Recuperamos `HOLAAMIGOS`.

## Problema 7. Índice de coincidencia

Texto: `AAAABBCC`.

- N=8.
- A aparece 4 veces: 4×3=12.
- B aparece 2 veces: 2×1=2.
- C aparece 2 veces: 2×1=2.
- Numerador=12+2+2=16.
- Denominador=8×7=56.
- IC=16/56=0,2857.

**Interpretación:** valor elevado por las repeticiones artificialmente concentradas en pocas letras.

## Problema 8. Kasiski

Las distancias encontradas entre secuencias repetidas son 15, 30 y 45.

- Divisores comunes: 1, 3, 5 y 15.
- mcd(15,30,45)=15.

Una longitud de clave candidata es 15. También pueden existir submúltiplos plausibles, como 3 o 5; deben verificarse con más evidencia.

---

## Resumen final de debilidades

| Cifrado | Debilidad estructural |
|---|---|
| César | Muy pocas claves; fuerza bruta |
| Afín | Sustitución fija; frecuencias |
| Sustitución general | Conserva patrones de frecuencia |
| Vigenère | Periodicidad de clave; Kasiski e IC |
| Playfair | Frecuencias de pares de letras |
| Transposición simple | Conserva frecuencias; anagramación |
| Transposición doble | Requiere búsqueda más compleja, pero no es seguridad moderna |

## Autoevaluación

1. ¿Qué diferencia hay entre sustitución y transposición?
2. ¿Por qué el cifrado afín necesita que a tenga inverso módulo n?
3. ¿Por qué Vigenère puede revelar periodicidad?
4. ¿Cuáles son las tres reglas de Playfair?
5. ¿Por qué una transposición conserva el índice de coincidencia?
6. ¿Qué representa N en la fórmula del IC?
7. ¿Qué busca Kasiski?

<details><summary>Respuestas breves</summary>

1. Sustitución cambia símbolos; transposición cambia posiciones.
2. Para poder deshacer la multiplicación durante el descifrado.
3. Porque la clave se repite.
4. Misma fila, misma columna y rectángulo.
5. Porque no cambia la frecuencia de ninguna letra.
6. El número total de letras analizadas.
7. Distancias entre fragmentos repetidos para estimar la longitud de clave.

</details>
