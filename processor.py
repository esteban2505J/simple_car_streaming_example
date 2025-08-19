import json
from kafka import KafkaConsumer

# Consumidor de Kafka
consumer = KafkaConsumer(
    "vehiculo-sensores",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="grupo-procesador",
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("📡 Procesador de datos iniciado...\n")

for message in consumer:
    datos = message.value
    velocidad = datos["velocidad"]
    temperatura = datos["temperatura_motor"]
    presion = datos["presion_neumaticos"]
    combustible = datos["combustible"]

    print(f"🚗 Datos -> Velocidad: {velocidad} km/h | Temp: {temperatura} °C | "
          f"Presión: {presion} PSI | Combustible: {combustible} %")

    # Generar alertas en tiempo real
    if temperatura > 100:
        print("⚠️ ALERTA: ¡El motor está sobrecalentado!")
    if presion < 28:
        print("⚠️ ALERTA: ¡Presión baja en los neumáticos!")
    if combustible < 15:
        print("⚠️ ALERTA: ¡Combustible bajo, busque gasolinera!")
    if velocidad > 120:
        print("⚠️ ALERTA: Exceso de velocidad 🚨")
    
    print("-" * 70)
