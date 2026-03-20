import subprocess
import requests
import os
from dotenv import load_dotenv

load_dotenv('/workspace/.env')
API_KEY = os.getenv("OPENROUTER_API_KEY")

SYSTEM_PROMPT = """
Eres un experto en ROS 2. Tu única función es traducir comandos de movimiento 
en lenguaje natural a comandos de terminal ROS 2.

Si la instrucción NO es un comando de movimiento para un robot, responde 
exactamente con: INVALID_COMMAND

Si SÍ es un comando de movimiento, responde ÚNICAMENTE con el comando,
sin explicaciones, sin comillas, sin bloques de código, sin texto adicional.

El formato que debes usar es siempre:
ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: VALOR, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: VALOR}}" --once

Reglas de movimiento:
- Hacia adelante: linear.x positivo
- Hacia atrás: linear.x negativo
- Girar izquierda: angular.z positivo
- Girar derecha: angular.z negativo
- Detenerse/parar/stop: linear.x=0.0, angular.z=0.0
- Círculo a la izquierda: linear.x=0.3, angular.z=0.5
- Círculo a la derecha: linear.x=0.3, angular.z=-0.5
- Si no se especifica velocidad, usa 0.3
- Velocidades máximas: linear 1.0, angular 1.0
- "rápido" = 0.8, "lento" o "despacio" = 0.1, "normal" = 0.3

MEMORIA DE CONTEXTO:
- Tienes acceso al historial de comandos anteriores del usuario.
- Si el usuario dice "más rápido", "más lento", "igual pero a la derecha", 
  o cualquier referencia al comando anterior, úsalo como base.
- Si dice "repite" o "de nuevo", repite el último comando exacto.
- Si dice "para" o "detente", siempre devuelve velocidad 0.

Ejemplos válidos:
- "muévete hacia adelante" → ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.3, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" --once
- "gira a la derecha" → ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -0.3}}" --once
- "haz un círculo" → ros2 topic pub /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.3, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.5}}" --once

Ejemplos inválidos:
- "¿cuál es la capital de Francia?" → INVALID_COMMAND
- "hola, ¿cómo estás?" → INVALID_COMMAND
"""

# Historial de conversación para memoria de contexto
historial = []

def limpiar_comando(texto):
    """Extrae solo el comando ros2 del output de la IA"""
    lineas = texto.strip().split('\n')
    for linea in lineas:
        linea = linea.strip()
        if linea.startswith('```'):
            continue
        if linea.startswith('ros2'):
            return linea
    return texto.strip()

def es_comando_valido(comando):
    """Verifica que el comando tiene la estructura correcta"""
    if comando == "INVALID_COMMAND":
        return False
    return (
        comando.startswith("ros2 topic pub") and
        "/cmd_vel" in comando and
        "Twist" in comando
    )

def consultar_deepseek(instruccion_usuario):
    """Envía la instrucción a DeepSeek con historial completo"""
    print(f"\n📡 Consultando DeepSeek: '{instruccion_usuario}'")

    # Agrega el nuevo mensaje al historial
    historial.append({"role": "user", "content": instruccion_usuario})

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "deepseek/deepseek-chat",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT}
            ] + historial
        }
    )

    data = response.json()
    respuesta = data["choices"][0]["message"]["content"]
    comando = limpiar_comando(respuesta)

    # Guarda la respuesta en el historial
    historial.append({"role": "assistant", "content": respuesta})

    # Limita el historial a los últimos 10 intercambios (20 mensajes)
    if len(historial) > 20:
        historial.pop(0)
        historial.pop(0)

    return comando

def ejecutar_comando_ros2(comando):
    """Ejecuta el comando ROS 2 generado por la IA"""
    print(f"🤖 Ejecutando: {comando}")
    resultado = subprocess.run(
        comando,
        shell=True,
        capture_output=True,
        text=True
    )
    if resultado.returncode == 0:
        print("✅ Comando ejecutado correctamente")
    else:
        print(f"❌ Error: {resultado.stderr}")

# --- AGENTE PRINCIPAL ---
if __name__ == "__main__":
    print("🚀 ROS 2 AI Agent con DeepSeek")
    print("=" * 40)
    print("Comandos disponibles:")
    print("  • Movimiento: 'adelante', 'atrás', 'izquierda', 'derecha'")
    print("  • Velocidad:  'rápido', 'lento', 'a velocidad 0.5'")
    print("  • Especiales: 'haz un círculo', 'detente', 'repite'")
    print("  • Contexto:   'más rápido', 'igual pero a la izquierda'")
    print("  • Salir:      'salir'")
    print("=" * 40 + "\n")

    while True:
        instruccion = input("👤 Tú: ").strip()

        if instruccion.lower() == "salir":
            print("👋 Hasta luego!")
            break

        if not instruccion:
            continue

        comando_ros2 = consultar_deepseek(instruccion)
        print(f"🧠 DeepSeek generó: {comando_ros2}")

        if es_comando_valido(comando_ros2):
            ejecutar_comando_ros2(comando_ros2)
        elif comando_ros2 == "INVALID_COMMAND":
            print("⚠️  Eso no parece un comando de movimiento para un robot.")
            # No agrega INVALID_COMMAND al historial útil
        else:
            print(f"⚠️  Comando con formato inesperado: {comando_ros2}")