<div align="center">

# 🔐 Criptografía & Seguridad de la Información

Implementación de algoritmos criptográficos clásicos y modernos, protocolos de intercambio de claves y análisis de seguridad.

![Status](https://img.shields.io/badge/Status-En%20Desarrollo-blue?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Cryptography-critical?style=for-the-badge&logo=shield)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 📌 Descripción

Este repositorio reúne implementaciones prácticas de conceptos criptográficos fundamentales y aplicados. Abarca desde cifrados históricos por sustitución y transposición hasta esquemas modernos simétricos y asimétricos, enfocados en garantizar confidencialidad, integridad, autenticación y no repudio.

---

## 🧭 Contenido del Repositorio

| Módulo | Tipo | Algoritmos / Métodos | Estado |
| :--- | :--- | :--- | :---: |
| **01. Cifrado Clásico** | Sustitución / Transposición | César, Vigenère, Playfair, Rail Fence | Concluido |
| **02. Cifrado Simétrico** | Bloque / Flujo | AES (128/256), DES, 3DES, ChaCha20 | En proceso |
| **03. Cifrado Asimétrico** | Clave Pública | RSA, Diffie-Hellman, Curvas Elípticas (ECC) | En proceso |
| **04. Funciones Hash & MAC** | Integridad y Autenticación | SHA-256, SHA-3, HMAC | Concluido |
| **05. Firmas Digitales** | No repudio | RSA Signatures, ECDSA | Planificado |

---

## 📂 Estructura del Proyecto

```text
Criptografia/
├── 01-cifrado-clasico/
│   ├── cesar/
│   └── vigenere/
├── 02-cifrado-simetrico/
│   ├── aes/
│   └── des/
├── 03-cifrado-asimetrico/
│   ├── rsa/
│   └── diffie-hellman/
├── 04-hashes-y-firmas/
│   ├── sha256/
│   └── hmac/
├── docs/                 # Explicaciones matemáticas y guías teóricas
├── tests/                # Pruebas unitarias de cifrado y descifrado
└── README.md
