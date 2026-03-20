# ROS 2 AI Agent 🤖🚀

Este microproyecto implementa un agente de Inteligencia Artificial que traduce lenguaje natural en comandos de movimiento para un robot **Turtlebot 3** en el simulador **Gazebo**, utilizando el middleware **ROS 2 Humble** y la API de **DeepSeek** a través de OpenRouter.

## 👥 Integrantes

  * **Juan Jose Jaramillo Vera**
  * **Cristian Camilo Grajales Serna**
  * **John Kider Alzate Garcia**

-----

## 🛠️ Arquitectura del Proyecto

El sistema se compone de tres nodos principales comunicados mediante el protocolo DDS de ROS 2:

1.  **AI Agent (`agent.py`):** Interfaz que recibe texto del usuario, consulta a DeepSeek y publica comandos en `/cmd_vel`.
2.  **Robot Monitor (`robot_sim.py`):** Nodo que traduce los mensajes `Twist` numéricos en retroalimentación visual de texto.
3.  **Gazebo Simulation:** Entorno físico 3D donde se renderiza el Turtlebot 3 Burger.

-----

## 📂 Estructura del Repositorio

```bash
.
├── src/
│   ├── agent.py               # Agente IA con memoria de contexto
│   ├── robot_sim.py           # Nodo de monitoreo de telemetría
│   ├── turtlebot_custom.launch.py # Configuración de la simulación
│   └── scripts/
│       └── start_gazebo.sh    # Script de inicialización de ROS 2
├── Dockerfile                 # Definición de la imagen base (ROS Humble)
├── docker-compose.yml         # Orquestación de contenedores y entorno X11
├── .env                       # Plantilla para la API KEY de OpenRouter
└── README.md
```

-----

## 🚀 Instalación y Uso

### 1\. Requisitos Previos

  * Docker y Docker Compose instalados.
  * Servidor X11 configurado (para ver la ventana de Gazebo).
  * Una API Key de [OpenRouter](https://openrouter.ai/).

### 2\. Configuración

Crea un archivo `.env` en la raíz del proyecto basándote en el ejemplo:

```bash
OPENROUTER_API_KEY=tu_api_key_aqui
```

### 3\. Construcción del Entorno

Construye la imagen de Docker:

```bash
docker build -t ros2-agent .
```

### 4\. Ejecución del Sistema

Para levantar todo el sistema, sigue estos pasos en terminales separadas:

**Terminal 1: Iniciar Simulación (Gazebo)**

```bash
docker compose up sistema
```

**Terminal 2: Iniciar Monitor de Movimiento**

```bash
docker exec -it ros2_sistema bash -c "source /opt/ros/humble/setup.bash && python3 -u /workspace/src/robot_sim.py"
```

**Terminal 3: Interfaz del Agente IA**

```bash
docker exec -it ros2_sistema bash -c "source /opt/ros/humble/setup.bash && python3 -u /workspace/src/agent.py"
```

-----

## 🧠 Capacidades del Agente

El agente no solo traduce comandos, sino que posee **memoria de contexto**:

  * **Comandos Simples:** *"Avanza rápido"*, *"Gira a la izquierda"*.
  * **Memoria:** Si dices *"Más rápido"*, el agente detectará tu comando anterior y aumentará la velocidad lineal.
  * **Seguridad:** Filtra comandos no relacionados con el robot devolviendo `INVALID_COMMAND`.

-----

## 🔧 Solución de Problemas (Troubleshooting)

  * **Error de DISPLAY:** Si Gazebo no abre, ejecuta `xhost +local:docker` en tu máquina host para permitir el acceso al servidor gráfico.
  * **API Errores:** Verifica que tu cuota en OpenRouter esté activa y la clave en el archivo `.env` sea correcta.


