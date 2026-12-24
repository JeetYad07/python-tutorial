# Deamon Thread -> that run in background and shutdown on itself
import threading
import time

def monitor_tea_temp():
    while True:
        print(f"Monitoring tea temperature...")
        time.sleep(5)

threading.Thread(target=monitor_tea_temp,daemon=True).start()

print("Monitoring Completed!")
