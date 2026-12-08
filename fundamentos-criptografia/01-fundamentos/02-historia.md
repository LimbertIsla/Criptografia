# 📜 Historia de la criptografía

**Autor: Limbert M. Isla · Ciberseguridad**

[⬅️ Anterior: ¿Qué es?](01-que-es-la-criptografia.md) · [Menú](README.md) · [Siguiente: Cifrados clásicos ➡️](03-cifrados-clasicos.md)

---

## 🕰️ Línea de tiempo

```mermaid
timeline
    title De la escritura oculta a la criptografía moderna
    1900 a.C. : Inscripción egipcia con jeroglíficos sustituidos
    Siglo V a.C. : Escítala espartana (transposición)
    Siglo I a.C. : Cifrado César (sustitución)
    Siglo IX : Al-Kindi inventa el análisis de frecuencias
    1553 : Bellaso describe el cifrado "de Vigenère"
    1863 : Kasiski rompe Vigenère
    1939-1945 : Enigma y el criptoanálisis de Bletchley Park
    1976 : Diffie-Hellman (intercambio de claves)
    1977 : DES (simétrico) y RSA (clave pública)
    2001 : AES reemplaza a DES
```

---

## 🏺 Época antigua

| Época | Hito | Tipo | Idea |
|:--|:--|:--|:--|
| ~1900 a.C. | Inscripción tallada en Egipto | Sustitución | No buscaba ocultar, sino dar **solemnidad**. Es el antecedente más antiguo. |
| Siglo V a.C. | **Escítala** espartana | Transposición | Tira de cuero enrollada en un cilindro: solo se lee con un cilindro del **mismo diámetro** (la clave). |
| Siglo I a.C. | **Cifrado César** | Sustitución | Cada letra se reemplaza por la que está **3 posiciones** más adelante. |

## 🔎 Nacimiento del criptoanálisis

El matemático árabe **Al-Kindi** escribió el *Manuscrito sobre el descifrado de mensajes criptográficos*, el primer tratado sistemático de criptoanálisis.

> 💡 **Su descubrimiento:** todo idioma tiene una **distribución de frecuencias** característica (en español abundan E y A). Una sustitución simple cambia las letras, pero **no** oculta esas frecuencias → basta contar.

## 🔑 El cifrado "indescifrable"

- **1553:** Giovan Battista **Bellaso** describe un cifrado con **palabra clave** que aplica desplazamientos distintos (sustitución **polialfabética**). Luego se atribuyó a Blaise de **Vigenère**.
- Durante **casi 300 años** se consideró indescifrable.
- **1863:** Friedrich **Kasiski** publica un método para romperlo (examen de Kasiski).

## ⚙️ La era de las máquinas

**Enigma**, máquina electromecánica alemana de la Segunda Guerra Mundial:

- La misma letra **no** se cifraba igual dos veces consecutivas.
- Más de **158 trillones** de configuraciones posibles.
- Sin conocer la configuración inicial del día, parecía imposible de descifrar.

## 💻 Criptografía computacional

| Año | Hito | Importancia |
|:-:|:--|:--|
| 1976 | **Diffie-Hellman** | Resuelve cómo acordar una clave secreta **sin encontrarse físicamente** |
| 1977 | **DES** (IBM + NIST) | Primer estándar oficial de cifrado **simétrico** por bloques |
| 1977 | **RSA** (Rivest, Shamir, Adleman) | Primer criptosistema de **clave pública** usado en la práctica |
| 2001 | **AES** | Ganador del concurso del NIST (1997-2000); hoy protege TLS, VPN, WiFi y discos |

> [!TIP]
> **Lección de la historia:** cada cifrado "irrompible" cayó cuando alguien encontró un **patrón** (frecuencias, repeticiones, configuraciones). La criptografía moderna se diseña para **no dejar patrones**.

---

[⬅️ Anterior: ¿Qué es?](01-que-es-la-criptografia.md) · [Menú](README.md) · [Siguiente: Cifrados clásicos ➡️](03-cifrados-clasicos.md)
