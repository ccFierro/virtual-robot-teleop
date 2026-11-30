# virtual-robot-teleop

Módulo educativo ROS 2 Jazzy 0.2.0. Ubuntu Server 24.04 ARM64 y Python 3.12. Requiere servidor `ros2-virtual-lab` con protocolo V2; V0.1 permanece disponible para el cliente antiguo.

## 1. Objetivo del paquete

Lee w/s/a/d en una terminal interactiva y publica Twist repetidos; espacio detiene de inmediato.

## 2. Función dentro del robot

w/s avanzan y retroceden; a/d giran; x o espacio envían cero; q sale. La falta de teclas detiene tras key_timeout_s.

## 3. Diagrama de comunicación

```text
Teclado → Teleop → /cmd_vel → Motors
```

## 4. Dependencias y requisitos previos

Requiere geometry_msgs; para movimiento real, Motors y Connection deben estar activos. Clone primero las dependencias de la sección 4. En la Raspberry cargue solo `/opt/ros/jazzy/setup.bash` antes de compilar. No cargue simultáneamente el workspace V0.1.

## 5. Tópicos publicados

/cmd_vel — geometry_msgs/msg/Twist, fiable, 20 Hz mientras se usa la terminal.

## 6. Tópicos suscritos

Ninguno.

## 7. Parámetros

linear_speed_m_s, angular_speed_rad_s, publish_hz y key_timeout_s. Los valores iniciales están en `config/` cuando corresponde. La configuración física integrada reside en `virtual-robot-description/config/robot.yaml`.

## 8. Descarga mediante git clone

En una terminal **Linux de la Raspberry**:

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
git clone https://github.com/ccFierro/virtual-robot-teleop.git src/virtual-robot-teleop
```

Para Bringup revise la matriz de dependencias de la guía general antes de compilar.

## 9. Instalación de dependencias mediante rosdep

Desde `~/ros2_ws`:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -y
rosdep check --from-paths src --ignore-src
```

No continúe si `rosdep check` informa una dependencia sin resolver.

## 10. Compilación mediante colcon

Desde `~/ros2_ws`:

```bash
colcon build --symlink-install --packages-select virtual_robot_teleop
```

## 11. Carga del workspace

En **cada nueva terminal Linux**:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
```

No se añade `~/ros2_ws/install/setup.bash` a `.bashrc`: el docente ejecuta `source` conscientemente.

## 12. Ejecución

Con el entorno anterior cargado y desde `~/ros2_ws`:

```bash
ros2 run virtual_robot_teleop teleop --ros-args --params-file /home/$USER/ros2_ws/src/virtual-robot-teleop/config/teleop.yaml
```

Los nodos que aportan datos deben permanecer activos en otras terminales.

## 13. Comprobación de funcionamiento

En otra terminal Linux, tras cargar el entorno:

```bash
En otra terminal: ros2 topic echo --once /cmd_vel
En teleop: pulse w, espacio y q.
```

## 14. Comandos de diagnóstico

Desde `~/ros2_ws`:

```bash
ros2 node list
ros2 topic list
ros2 pkg prefix virtual_robot_teleop
```

Compruebe también el estado del servidor Windows y `bash ~/ros2-virtual-lab/scripts/check_connection.sh 192.168.1.130 8765` si conserva el repositorio principal en la Raspberry.

## 15. Ejercicio breve de configuración

Cambie linear_speed_m_s en config/teleop.yaml y compare la respuesta.

## 16. Errores frecuentes

Necesita una terminal interactiva; ros2 launch no reenvía necesariamente stdin. Use ros2 run. Si `ros2 pkg prefix` no encuentra el paquete, vuelva a compilar y a ejecutar `source ~/ros2_ws/install/setup.bash`. No use `set -u` mientras carga los setup de ROS 2 Jazzy.
