<div align="center">

# 🔐 CIBERSEGURIDAD
## INTRODUCCIÓN A LA CRIPTOGRAFÍA CLÁSICA

**Autor:** Limbert M. Isla  
**Nivel:** Introductorio–intermedio

</div>

---

## 🎯 ¿Qué aprenderás?

Al terminar podrás explicar y aplicar los cifrados César, afín, Vigenère, Playfair y transposición simple/doble. También podrás reconocer sus debilidades usando frecuencias, índice de coincidencia (IC), índice de frecuencias (IF) y la prueba de Kasiski.

## 1. ¿Qué es la criptografía?

Es el conjunto de técnicas que permiten transformar información para que solo quien conozca el procedimiento y la clave adecuada pueda recuperarla.

| Palabra | Significado sencillo |
|---|---|
| Texto plano | Mensaje original que podemos leer |
| Cifrado | Transformación aplicada al mensaje |
| Clave | Dato que controla la transformación |
| Criptograma | Mensaje después del cifrado |
| Descifrado | Operación inversa para recuperar el mensaje |

```mermaid
flowchart LR
 A["Texto plano"] --> B["Cifrado + clave"]
 B --> C["Criptograma"]
 C --> D["Descifrado + clave"]
 D --> E["Texto original"]
```

## 2. Las dos operaciones fundamentales

Imagina la palabra `CASA`.

- **Sustitución:** cada letra se cambia por otra. Cambia la identidad de los símbolos.
- **Transposición:** las letras siguen siendo C, A, S y A, pero se cambian de posición. Cambia el orden.

| Familia | Qué cambia | Ejemplos |
|---|---|---|
| Sustitución | La letra o símbolo | César, afín, Vigenère, Playfair |
| Transposición | La posición de las letras | Transposición simple y doble |

## 3. Principio de Kerckhoffs

La seguridad debe depender de mantener secreta la clave, no de esconder cómo funciona el algoritmo. En un estudio académico debemos poder explicar públicamente las reglas y comprobar qué tan resistente es la clave.

## 4. Alfabeto: atención a las convenciones

No todos los cifrados del capítulo usan el mismo alfabeto:

| Algoritmo | Alfabeto de este manual |
|---|---|
| César y afín | 27 letras: `ABCDEFGHIJKLMNÑOPQRSTUVWXYZ` |
| Vigenère | 26 letras: `ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| Playfair | 25 casillas: `ABCDEFGHIKLMNOPQRSTUVWXYZ` (I/J comparten casilla; no Ñ) |
| Transposición | Conserva las letras; para los ejercicios quitaremos espacios y tildes |

**Muy importante:** si cambias el alfabeto, cambian los números asignados a las letras y, por tanto, el resultado. No mezcles una fórmula módulo 27 con una tabla de 26 letras.

## 5. Herramientas necesarias

- Python 3, si deseas ejecutar los ejemplos.
- Un editor de texto, como Visual Studio Code, IDLE o PyCharm.
- No necesitas instalar paquetes externos para los programas de este manual: se utilizan módulos incluidos en Python.

Comprueba la instalación:

```bash
python --version
```

En Windows también puedes usar:

```bash
py --version
```

## 6. Cómo leer las fórmulas

Cuando veas `mod 26`, significa que al contar posiciones se vuelve al principio al llegar al final del alfabeto.

Ejemplo con A=0, B=1, ..., Z=25:

- Z tiene valor 25.
- Si desplazamos 3 posiciones: (25 + 3) mod 26 = 2.
- El valor 2 corresponde a C.

El módulo evita salirnos del alfabeto.

## 🧠 Comprobación rápida

1. ¿Qué conserva una transposición? **Las letras que componen el mensaje.**
2. ¿Qué cambia una sustitución? **La identidad de los símbolos.**
3. ¿Qué debe mantenerse secreto según Kerckhoffs? **La clave.**
4. ¿Por qué indicamos el alfabeto? **Porque el resultado depende de la cantidad y el orden de sus letras.**

**Siguiente:** [César y sustitución afín](teoria/01_Cesar_y_Afin.md)
