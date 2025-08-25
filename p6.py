import random
def read_sensor():
    """Simulates reading a sensor value between 0-100."""
    value = random.randint(0, 100)
    print(f"Sensor reading: {value}")
    return value
def sensor_alert_system():
    sentinel = 99  # critical value
    # iter(callable, sentinel) calls read_sensor() until it returns sentinel
    try:
        for value in iter(read_sensor, sentinel):
            if value > 90:
                print("⚠️ High sensor value detected!")
        print(f"🚨 Sentinel value {sentinel} reached! Alert triggered.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
if __name__ == "__main__":
    sensor_alert_system()
