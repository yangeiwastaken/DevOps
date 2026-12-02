import shutil
import psutil
import platform

def check_disk_usage(threshold=80):
    usage = psutil.disk_usage("/")
    percent = (usage.used/usage.total)*100
    if percent > threshold:
        print(f"Disk usage critical: {percent:.1f}%")
    else:
        print(f"Disk usage is normal: {percent:.1f}%")

def check_memory(threshold=80):
    memory = psutil.virtual_memory()
    if memory.percent > threshold:
        print(f"Memory usage critical: {memory.percent:.1f}%")
    else:
        print(f"Memory usage is normal: {memory.percent:.1f}%")

def check_cpu(threshold=80):
    cpu_percent = psutil.cpu_percent(interval=1)
    if cpu_percent > threshold:
        print(f"CPU usage critical: {cpu_percent:.1f}%")
    else:
        print(f"CPU usage is normal: {cpu_percent:.1f}%")

if __name__ == "__main__":
    print("OS:", platform.system())
    check_disk_usage()
    check_memory()
    check_cpu()


