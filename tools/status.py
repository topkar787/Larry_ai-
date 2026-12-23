import psutil

def get_system_status() -> str:
    """Returns current CPU, RAM, and battery usage."""
    try:
        cpu = psutil.cpu_percent(interval=0.5)
        ram = psutil.virtual_memory().percent
        battery = psutil.sensors_battery()

        status = f"CPU: {cpu}% | RAM: {ram}%"
        if battery:
            plugged = "Charging" if battery.power_plugged else "On Battery"
            status += f" | Battery: {battery.percent}% ({plugged})"
        return status
    except Exception as e:
        return f"Could not fetch system status: {e}"