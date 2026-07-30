import google.generativeai as genai
import os

# 1. Tu contraseña directa (Pega tu clave larga entre las comillas)
genai.configure(api_key="")

# 2. El motor que vamos a usar
modelo = genai.GenerativeModel('gemini-3-flash-preview')

# 3. Leer el archivo de tu computadora
ruta_archivo = r"C:\Users\chist\registros_seguridad.txt"

try:
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        logs_reales = archivo.read()
except FileNotFoundError:
    logs_reales = "No se encontró el archivo de logs."

# 4. La orden táctica
instruccion = f"""
Eres un Ingeniero Senior de Ciberseguridad analizando un servidor de Windows.
Revisa estos logs de sistema. Dime si hay intentos de acceso no autorizados, 
qué IPs son sospechosas, y dame el comando exacto de 'netsh advfirewall' para bloquear esa IP.

Logs a analizar:
{logs_reales}
"""

# 5. Enviar y recibir
print("Analizando los servidores de la base...")
respuesta = modelo.generate_content(instruccion)
print("\n=== REPORTE DE INTELIGENCIA TÁCTICA ===")
print(respuesta.text)