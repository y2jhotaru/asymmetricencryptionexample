from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# Paso 1: Generar par de claves RSA
key = RSA.generate(2048)
clave_privada = key.export_key()
clave_publica = key.publickey().export_key()

# Mostrar las claves generadas
print("Clave pública RSA:")
print(clave_publica.decode())

print("\nClave privada RSA:")
print(clave_privada.decode())

# Paso 2: Cifrar un mensaje con la clave pública
mensaje_original = "Este es un mensaje confidencial para cifrar con RSA."
mensaje_bytes = mensaje_original.encode('utf-8')

# Crear objeto de cifrado con la clave pública
cifrador = PKCS1_OAEP.new(RSA.import_key(clave_publica))
mensaje_cifrado = cifrador.encrypt(mensaje_bytes)

# Codificar el mensaje cifrado en base64 para facilitar su visualización
mensaje_cifrado_b64 = base64.b64encode(mensaje_cifrado)
print("\nMensaje cifrado (base64):")
print(mensaje_cifrado_b64.decode())

# Paso 3: Descifrar el mensaje con la clave privada
descifrador = PKCS1_OAEP.new(RSA.import_key(clave_privada))
mensaje_descifrado = descifrador.decrypt(mensaje_cifrado)

print("\nMensaje descifrado:")
print(mensaje_descifrado.decode())
