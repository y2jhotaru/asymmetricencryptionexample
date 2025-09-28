# 🔐 Ejemplo de Cifrado Asimétrico RSA en Python

Este repositorio contiene un ejemplo práctico de cifrado y descifrado utilizando el algoritmo RSA en Python. El objetivo es demostrar cómo se puede aplicar un criptosistema de clave pública o algoritmo de cifrado asimétrico para proteger la confidencialidad de los datos.

## 📌 Descripción

El script `pruebacifrado.py` realiza las siguientes operaciones:

1. Genera un par de claves RSA (clave pública y clave privada).
2. Cifra un mensaje de texto utilizando la clave pública.
3. Descifra el mensaje cifrado utilizando la clave privada.
4. Muestra los resultados en consola, incluyendo el mensaje cifrado en formato base64.

Este ejemplo forma parte de una entrada de blog académico sobre criptosistemas de clave pública para la fundación universitaria Minuto de Dios, en el curso de Seguridad en el desarrollo de software.

## 🧠 Sobre el algoritmo RSA

El algoritmo RSA se basa en la dificultad de factorizar números primos grandes. Es ampliamente utilizado en sistemas de seguridad como HTTPS, firmas digitales y gestión de claves.

## 🧪 Requisitos

Antes de ejecutar el script, asegúrate de tener instalada la biblioteca `pycryptodome`. Se puede instalar con el siguiente comando:

```bash
pip install pycryptodome
