<div align="center">
 
# 🔐 Criptografía · Material Didáctico
 
### De la escritura oculta a la criptografía moderna, con teoría, ejercicios y Python
 
**Limbert M. Isla · Ciberseguridad**
 
<br>
 
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-teor%C3%ADa-000000?style=for-the-badge&logo=markdown&logoColor=white)
![Nivel](https://img.shields.io/badge/nivel-pregrado-2ea44f?style=for-the-badge)
![Idioma](https://img.shields.io/badge/idioma-espa%C3%B1ol-c21a09?style=for-the-badge)
 
![Módulos](https://img.shields.io/badge/m%C3%B3dulos-4-blueviolet)
![Ejercicios](https://img.shields.io/badge/ejercicios-resueltos%20%2B%20propuestos-orange)
![Código](https://img.shields.io/badge/c%C3%B3digo-probado-success)
 
<br>
 
[📘 Fundamentos](#-módulo-1--fundamentos-de-la-criptografía) ·
[🏛️ Clásica](#️-módulo-2--criptografía-clásica-didáctica) ·
[🧮 Teoría de números](#-módulo-3--teoría-de-números-aplicada-a-la-criptografía) ·
[🔑 Simétrico](#-módulo-4--cifrado-simétrico) ·
[🚀 Inicio rápido](#-inicio-rápido)
 
</div>
 
---
 
## 📖 Acerca del repositorio
 
Este repositorio reúne el material de aprendizaje de la asignatura **Criptografía**, organizado en **cuatro módulos progresivos**. Cada tema se presenta con:
 
<table>
<tr>
<td align="center" width="25%">📚<br><b>Teoría clara</b><br><sub>Explicaciones paso a paso con fórmulas, tablas y diagramas</sub></td>
<td align="center" width="25%">✍️<br><b>Ejercicios resueltos</b><br><sub>Desarrollados tal como se resuelven en clase</sub></td>
<td align="center" width="25%">🎯<br><b>Ejercicios propuestos</b><br><sub>Con resultados para autoevaluarse</sub></td>
<td align="center" width="25%">🐍<br><b>Código Python</b><br><sub>Scripts comentados y verificados</sub></td>
</tr>
</table>
 
> [!IMPORTANT]
> **Codificar no es cifrar.** Hexadecimal y Base64 solo cambian la *forma* de escribir los datos; cifrar exige una **clave**. Esta idea atraviesa todo el curso.
 
---
 
## 🗺️ Ruta de aprendizaje
 
```mermaid
flowchart LR
    M1["📘 1<br>Fundamentos<br><sub>conceptos · historia<br>hex · Base64 · XOR</sub>"]
    M2["🏛️ 2<br>Criptografía clásica<br><sub>César · Afín · Vigenère<br>criptoanálisis</sub>"]
    M3["🧮 3<br>Teoría de números<br><sub>inversos · TCR<br>potencias · RSA</sub>"]
    M4["🔑 4<br>Cifrado simétrico<br><sub>AES · modos · HMAC<br>PBKDF2 · Fernet</sub>"]
    M1 --> M2 --> M3 --> M4
    style M1 fill:#ddf4ff,stroke:#0969da,color:#0a3069
    style M2 fill:#fff8c5,stroke:#9a6700,color:#4d2d00
    style M3 fill:#fbefff,stroke:#8250df,color:#3e1f79
    style M4 fill:#dafbe1,stroke:#1a7f37,color:#0f5323
```
 
| Módulo | Carpeta | Pregunta central |
|:-:|:--|:--|
| **1** | [`fundamentos-criptografia`](fundamentos-criptografia/) | ¿Qué protege la criptografía y cómo se representan los datos? |
| **2** | [`Criptografía_Clásica_Didáctica`](Criptograf%C3%ADa_Cl%C3%A1sica_Did%C3%A1ctica/) | ¿Cómo se cifraba antes y por qué esos métodos cayeron? |
| **3** | [`teoría-de-numeros-criptografia`](teor%C3%ADa-de-numeros-criptografia/) | ¿Qué matemáticas hacen posible RSA? |
| **4** | [`Cifrado-Simétrico`](Cifrado-Sim%C3%A9trico/) | ¿Cómo se cifra hoy con una clave compartida, de forma segura? |
 
---
 
## 📘 Módulo 1 · Fundamentos de la criptografía
 
> 📂 [`fundamentos-criptografia/`](fundamentos-criptografia/)
 
Los cimientos del curso: vocabulario, servicios de seguridad, historia y, sobre todo, cómo **leer y transformar datos** antes de intentar romper un cifrado.
 
<table>
<tr>
<td width="50%" valign="top">
 
#### 🧭 Conceptos e historia
 
- Texto plano, criptograma, clave y criptoanálisis
- Confidencialidad · integridad · autenticidad · no repudio
- Principio de **Kerckhoffs**
- Línea de tiempo: escítala → César → Al-Kindi → Vigenère → Enigma → DES · RSA · AES
- Simétrico vs. asimétrico y cifrado híbrido
 
</td>
<td width="50%" valign="top">
 
#### 🔣 Codificación y XOR
 
- Bytes, ASCII, `ord()` y `chr()`
- Hexadecimal y Base64 **a mano** y en Python
- Enteros ↔ bytes (base de RSA)
- **XOR**: propiedades, máscaras, fuerza bruta y texto plano conocido
- Guía para **reconocer** cada formato
 
</td>
</tr>
</table>
 
| 📄 Contenido | ✅ Resueltos | ✍️ Propuestos | 🐍 Python |
|:--|:-:|:-:|:--|
| Fundamentos · Codificación y XOR | 10 retos `crypto{…}` | 30 + 10 retos | César, Vigenère, XOR con diccionario, Fernet, anatomía de tokens, generador de ejercicios |
 
---
 
## 🏛️ Módulo 2 · Criptografía clásica didáctica
 
> 📂 [`Criptografía_Clásica_Didáctica/`](Criptograf%C3%ADa_Cl%C3%A1sica_Did%C3%A1ctica/)
 
Los cifrados que marcaron la historia, explicados con tablas letra por letra, y las técnicas estadísticas que permitieron romperlos.
 
<table>
<tr>
<td width="50%" valign="top">
 
#### 🔤 Cifrados
 
- **César** (alfabeto de 27 letras, con Ñ)
- **Sustitución afín**: $C = (aM + b) \bmod n$
- **Vigenère** (polialfabético)
- **Playfair**
 
</td>
<td width="50%" valign="top">
 
#### 🕵️ Criptoanálisis
 
- Análisis de **frecuencias**
- **Índice de coincidencia (IC)**
- **Índice de frecuencias (IF)**
- Prueba de **Kasiski**
 
</td>
</tr>
</table>
 
$$
IC=\frac{\displaystyle\sum f\,(f-1)}{N\,(N-1)}
$$
 
---
 
## 🧮 Módulo 3 · Teoría de números aplicada a la criptografía
 
> 📂 [`teoría-de-numeros-criptografia/`](teor%C3%ADa-de-numeros-criptografia/)
 
La aritmética modular que sostiene la criptografía de clave pública, desde el mcd hasta un RSA de 2048 bits.
 
```mermaid
flowchart LR
    A[Euclides] --> B[Inverso modular]
    B --> C["Sistemas · TCR"]
    D[φ de Euler] --> E[Euler y Fermat]
    E --> F[Potencias modulares]
    B --> R((RSA))
    C --> R
    F --> R
    G[Miller-Rabin] --> R
    style R fill:#2ea44f,color:#fff
```
 
| Sección | Temas | Destacado |
|:--|:--|:--|
| 📘 **Introducción** | Divisibilidad · mcd · aritmética modular · φ(n) · complejidad | Por qué factorizar es difícil |
| 🧮 **Cálculos** | Inverso modular · congruencias · TCR · potencias · cifrado con congruencias | Métodos de sustitución y fórmula |
| 🔐 **RSA** | Generación de claves · ejemplo paso a paso · Miller-Rabin · RSA-CRT | Descifrado ~4× más rápido con TCR |
| 🐍 **Python** | Scripts que imprimen cada paso, como en la pizarra | RSA real de 2048 bits |
| ✍️ **Ejercicios** | Una carpeta por tema, con **todos los casos** | No coprimos · sin solución · módulo compuesto |
 
$$
d \equiv e^{-1} \pmod{\varphi(n)} \qquad\qquad C = M^{e} \bmod n \qquad\qquad M = C^{d} \bmod n
$$
 
---
 
## 🔑 Módulo 4 · Cifrado simétrico
 
> 📂 [`Cifrado-Simétrico/`](Cifrado-Sim%C3%A9trico/)
 
Cómo se protege la información hoy con una **clave compartida**: rápido, eficiente y seguro si se usa bien.
 
```mermaid
flowchart LR
    P["🔤 contraseña"] --> K["PBKDF2<br>+ salt"]
    K --> F["🔑 clave"]
    F --> A["AES-CBC<br>+ IV + PKCS#7"]
    A --> H["HMAC-SHA256"]
    H --> T["📦 token Fernet"]
    style T fill:#dafbe1,stroke:#1a7f37
```
 
| Tema | Idea clave |
|:--|:--|
| Bloque vs. flujo | DES · 3DES · **AES** · RC4 · SEAL |
| Modos de operación | **ECB** filtra patrones; **CBC** encadena con un IV |
| Relleno PKCS#7 | Faltan $N$ bytes → se agregan $N$ bytes de valor $N$ |
| Integridad | Cifrar primero, autenticar después con **HMAC** |
| Contraseñas → claves | **PBKDF2**: salt + iteraciones |
| Fernet | AES-128-CBC + HMAC-SHA256 en una sola API |
 
---
 
## 🚀 Inicio rápido
 
```bash
# 1. Clonar el repositorio
git clone https://github.com/<tu-usuario>/<este-repo>.git
cd <este-repo>
 
# 2. (Opcional) Dependencia para los ejemplos de Fernet
pip install cryptography
 
# 3. Probar algunos scripts
python fundamentos-criptografia/03-python/herramientas.py
python teoría-de-numeros-criptografia/04-python/inverso_modular.py
python teoría-de-numeros-criptografia/04-python/rsa/rsa_didactico.py
```
 
> [!TIP]
> Todo el contenido se lee directamente en GitHub: las fórmulas ($\LaTeX$) y los diagramas (Mermaid) se muestran sin instalar nada.
 
---
 
## 🗂️ Estructura
 
```text
📦 repositorio
├── 📘 fundamentos-criptografia/
│   ├── 01-fundamentos/            conceptos · historia · simétrico · asimétrico · Fernet
│   ├── 02-codificacion-y-xor/     ASCII · hex · Base64 · enteros · XOR · retos
│   └── 03-python/
├── 🏛️ Criptografía_Clásica_Didáctica/
│                                  César · Afín · Vigenère · Playfair · criptoanálisis
├── 🧮 teoría-de-numeros-criptografia/
│   ├── 01-introduccion/
│   ├── 02-calculos/
│   ├── 03-rsa/
│   ├── 04-python/
│   └── 05-ejercicios/             inverso · sistemas · exponentes
├── 🔑 Cifrado-Simétrico/
└── 📄 README.md
```
 
---
 
## 📐 Convenciones
 
| Elemento | Convención |
|:--|:--|
| Alfabeto español | `ABCDEFGHIJKLMNÑOPQRSTUVWXYZ` → **27 letras**, A = 0 |
| Alfabeto inglés | `ABCDEFGHIJKLMNOPQRSTUVWXYZ` → **26 letras**, A = 0 |
| Formato de bandera | `crypto{texto_en_minusculas}` |
| Ejercicios | ✅ resueltos paso a paso · ✍️ propuestos con resultado |
| Código | Python 3.8+ · librería estándar, salvo `cryptography` para Fernet |
 
> [!WARNING]
> Los scripts tienen fines **didácticos**. Para proteger información real, usa librerías auditadas y nunca implementes tu propio algoritmo criptográfico.
 
---
 
## 📚 Bibliografía
 
- Paar, C. y Pelzl, J. — *Understanding Cryptography*. Springer.
- Katz, J. y Lindell, Y. — *Introduction to Modern Cryptography*. CRC Press.
- Menezes, A. et al. — *Handbook of Applied Cryptography*. CRC Press.
- Rosen, K. — *Elementary Number Theory*. Pearson.
- Singh, S. — *The Code Book (Los códigos secretos)*. Anchor.
 
---
 
<div align="center">
 
### 👤 Autor
 
**Limbert M. Isla**
*Ciberseguridad*
 
<sub>Material elaborado con base en los contenidos de la asignatura de Criptografía (Ing. José Enrique Iglesias)</sub>
 
<br>
 
⭐ **Si este material te resulta útil, deja una estrella al repositorio** ⭐
 
</div>
 
