import paho.mqtt.client as mqtt
import time
import random
import json
import sys

# 创建MQTT客户端
try:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    print("[✓] MQTT client created successfully")
except Exception as e:
    print(f"[✗] Client creation failed: {e}")
    sys.exit(1)

# 连接到MQTT代理
try:
    print("Connecting to cloud-broker:1883...")
    client.connect("cloud-broker", 1883, 10)
    print("[✓] MQTT connection successful")
except Exception as e:
    print(f"[✗] Connection failed: {e}")
    sys.exit(1)

print("\nStart sending temperature data...")
print("scope: 1-99°C")
print("Frequency: once every 2 seconds")
print("-" * 40)

client.loop_start()

message_count = 0
try:
    while True:
        # 生成随机温度
        temperature = round(random.uniform(1, 99), 2)

        # 创建消息
        message = {
            "sensor_id": "factory_temp_001",
            "temperature": temperature,
            "timestamp": time.time(),
            "count": message_count,
            "unit": "celsius"
        }

        # 发布到MQTT主题
        topic = "factory/sensor/temperature"
        client.publish(topic, json.dumps(message))

        # 打印日志
        print(f"[{message_count:03d}] temperature: {temperature}°C | topic: {topic}")

        message_count += 1
        time.sleep(2)

except KeyboardInterrupt:
    print("\n[!] Sensor stopped")
    client.loop_stop()
    client.disconnect()
    print("[✓] Cleaning complete")
except Exception as e:
    print(f"\n[!] An error occurred: {e}")
    client.loop_stop()
    client.disconnect()