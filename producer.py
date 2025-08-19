import json
import time
import random
from kafka import KafkaProducer

# Configurar el productor
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Simulación de sensores
def generar_datos():
    return {
        "velocidad": random.randint(60, 120),           # km/h
        "temperatura_motor": random.randint(70, 110),   # °C
        "presion_neumaticos": random.randint(30, 35),   # PSI
        "combustible": random.randint(10, 100)          # %
    }

# Enviar datos continuamente
while True:
    datos = generar_datos()
    producer.send("vehiculo-sensores", value=datos)
    print(f"Enviado: {datos}")
    time.sleep(2)  # cada 2 segundos
