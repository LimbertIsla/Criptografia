<div align="center">

# 🛡️ Cap. 1 · Fundamentos y motivación de la criptografía

### Criptografía I · Ingeniería en Ciberseguridad

**Autor: Limbert M. Isla · Ciberseguridad**

![Nivel](https://img.shields.io/badge/nivel-introductorio-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Temas](https://img.shields.io/badge/temas-hex%20%C2%B7%20base64%20%C2%B7%20XOR-purple)

</div>

---

## 🎯 ¿Qué vas a aprender?

| # | Objetivo |
|:-:|:--|
| 1 | Explicar **qué es** la criptografía, de dónde viene y **qué protege** (confidencialidad, integridad, autenticidad). |
| 2 | Recorrer su **historia**: de la escítala y César hasta AES, RSA y Fernet. |
| 3 | Diferenciar **cifrado simétrico** y **asimétrico**, y saber cuándo usar cada uno. |
| 4 | Dominar las **representaciones de datos**: bytes, ASCII, hexadecimal, Base64 y enteros. |
| 5 | Usar **XOR** para cifrar, descifrar y romper cifrados débiles con Python. |

---

## 📚 Menú

<table>
<tr>
<td width="33%" valign="top">

### 📘 [1. Fundamentos](01-fundamentos/README.md)

Qué es la criptografía · Historia · Cifrados clásicos · Simétrico · Asimétrico · Fernet en Python · Ejercicios

</td>
<td width="33%" valign="top">

### 🔣 [2. Codificación y XOR](02-codificacion-y-xor/README.md)

Bytes y ASCII · Hexadecimal · Base64 · Enteros ↔ bytes · XOR · Cómo reconocer cada formato · 10 resueltos + 10 propuestos

</td>
<td width="33%" valign="top">

### 🐍 [3. Python](03-python/README.md)

César · Vigenère · XOR con ataque de diccionario · Fernet con contraseña · Anatomía de un token · Generador de ejercicios

</td>
</tr>
</table>

---

## 🗺️ Ruta de aprendizaje

```mermaid
flowchart LR
    A["📜 Historia y<br>conceptos"] --> B["🏛️ Cifrados<br>clásicos"]
    B --> C["🔑 Simétrico<br>AES · Fernet"]
    C --> D["🔐 Asimétrico<br>RSA · DH"]
    A --> E["🔣 Bytes · Hex<br>Base64"]
    E --> F["⊕ XOR"]
    F --> G(("🏁 Retos<br>crypto{...}"))
    C --> G
    style G fill:#2ea44f,color:#fff
```

> [!IMPORTANT]
> **Codificar no es cifrar.** Hexadecimal y Base64 solo cambian la *forma* de escribir los bytes: cualquiera puede revertirlos. Cifrar exige una **clave**. Este es el error más común en los primeros retos.

---

## 🚀 Cómo usarlo

```bash
cd 03-python
pip install cryptography          # solo para los scripts de Fernet
python herramientas.py            # demo de hex, base64, XOR...
```

<div align="center">

---

Basado en el material del **Cap. 1 – Fundamentos y motivación de la criptografía** (Ing. José Enrique Iglesias)

**Limbert M. Isla · Ciberseguridad**

</div>
