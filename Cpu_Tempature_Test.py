#watch -n 2 sensors
import psutil
import time

while True:
    temps = psutil.sensors_temperatures()

    # আপনার AMD CPU এর জন্য নির্দিষ্ট কি (Key) ব্যবহার করছি
    if 'k10temp' in temps:
        cpu_temp = temps['k10temp'][0].current
        print(f"CPU Temperature: {cpu_temp}°C")

    time.sleep(3)  # ২ সেকেন্ড import psutil