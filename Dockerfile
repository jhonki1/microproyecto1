FROM osrf/ros:humble-desktop

# Instalar Turtlebot 3, Gazebo y dependencias Python
RUN apt-get update && apt-get install -y \
    python3-pip \
    ros-humble-turtlebot3-gazebo \
    && pip3 install requests python-dotenv \
    && rm -rf /var/lib/apt/lists/*

# Variables de entorno ROS
ENV ROS_DOMAIN_ID=0
ENV TURTLEBOT3_MODEL=burger

# Crear directorio de trabajo
WORKDIR /workspace

# Copiar el código
COPY src/ ./src/

# Configurar ROS 2 automáticamente
RUN echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc