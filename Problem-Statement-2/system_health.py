
import psutil
import platform
from datetime import datetime

# Create a report
report = []

report.append("========== SYSTEM HEALTH MONITOR ==========")
report.append("Date and Time: " + str(datetime.now()))

# 1. CPU usage
cpu_usage = psutil.cpu_percent(interval=1)

# 2. RAM usage
memory = psutil.virtual_memory()
ram_usage = memory.percent

# 3. Disk usage
if platform.system() == "Windows":
    disk = psutil.disk_usage("C:\\")
else:
    disk = psutil.disk_usage("/")

disk_usage = disk.percent

# 4. Running process count
process_count = len(psutil.pids())

report.append("Operating System: " + platform.system())
report.append(f"CPU Usage: {cpu_usage}%")
report.append(f"RAM Usage: {ram_usage}%")
report.append(f"Disk Usage: {disk_usage}%")
report.append(f"Running Processes: {process_count}")
report.append("===========================================")

# 5. Check thresholds
if cpu_usage > 80:
    report.append("WARNING: High CPU usage!")

if ram_usage > 80:
    report.append("WARNING: High RAM usage!")

if disk_usage > 80:
    report.append("WARNING: High Disk usage!")

# 6. Top 5 RAM-consuming processes
report.append("\nTop 5 RAM-consuming processes:")

processes = []

for process in psutil.process_iter(
    ['pid', 'name', 'memory_percent']
):
    try:
        processes.append(process.info)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

top_processes = sorted(
    processes,
    key=lambda p: p['memory_percent'] or 0,
    reverse=True
)[:5]

for process in top_processes:
    report.append(
        f"PID: {process['pid']} | "
        f"Name: {process['name']} | "
        f"RAM: {round(process['memory_percent'] or 0, 2)}%"
    )

report.append("\nSystem health check completed.")

# 7. Display report
output = "\n".join(report)
print(output)

# 8. Save report to log file
with open("system_health.log", "a", encoding="utf-8") as log_file:
    log_file.write(output + "\n\n")

print("\nReport saved to system_health.log")

