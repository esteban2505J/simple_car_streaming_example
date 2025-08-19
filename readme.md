# 🚗 Streaming de Datos de Sensores de un Vehículo con Python y Kafka

## 📌 Descripción

Este proyecto simula el monitoreo de los sensores de un vehículo (ejemplo: un Toyota Corolla 2023) durante un viaje en carretera.  
Se generan datos de sensores en **tiempo real** y se procesan a través de **Apache Kafka** desplegado en contenedores Docker.

Los sensores que simulamos son:

- Velocidad del vehículo (km/h)
- Temperatura del motor (°C)
- Presión de neumáticos (psi)
- Nivel de combustible (%)

## ⚙️ Arquitectura

1. **Docker Compose** levanta dos servicios principales:

   - **Zookeeper**: gestiona la coordinación de Kafka.
   - **Kafka**: broker de mensajería que recibe y distribuye los datos.

2. **Python Producer**:

   - Simula los sensores del vehículo.
   - Envía los datos al **tópico** `vehiculo-sensores` en Kafka.

3. **Python Consumer / Processor**:
   - Escucha el tópico `vehiculo-sensores`.
   - Procesa los mensajes en streaming (ejemplo: detectar si la temperatura es peligrosa o el nivel de combustible bajo).

## 🐳 Requisitos

- Python 3.10+
- Docker y Docker Compose
- Librerías de Python:
  ```bash
  pip install kafka-python
  ```
