import time
import psutil
import platform
import socket
from .notifier import send_discord

_last_alert: dict[str, float] = {}
COOLDOWN = 60


def shouldAlert(key: str) -> bool:
    now = time.time()
    if now - _last_alert.get(key, 0) >= COOLDOWN:
        _last_alert[key] = now
        return True
    return False


def check_disk_usage(threshold):
    usage = psutil.disk_usage("/")
    percent = (usage.used / usage.total) * 100
    ok = percent <= threshold
    return ok, f"Disk usage: {percent:.1f}% (limit {threshold}%)"


def check_memory(threshold):
    memory = psutil.virtual_memory()
    ok = memory.percent <= threshold
    return ok, f"Memory usage: {memory.percent:.1f}% (limit {threshold}%)"


def check_cpu(threshold):
    cpu_percent = psutil.cpu_percent(interval=None)
    ok = cpu_percent <= threshold
    return ok, f"CPU usage: {cpu_percent:.1f}% (limit {threshold}%)"


def check_port(port, host="127.0.0.1"):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1.0)
        result = s.connect_ex((host, port))

        if result == 0:
            return True, f"Port {port} is OPEN"
        else:
            return False, f"Port {port} is CLOSED"


def check_process(process_name):
    found = False
    target = process_name.lower()

    for proc in psutil.process_iter(["name"]):
        try:
            if proc.info["name"] and target in proc.info["name"].lower():
                found = True
                break
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    return found, f"Process '{process_name}' is {'RUNNING' if found else 'NOT FOUND'}"


def run_check(args) -> int:
    psutil.cpu_percent(interval=None)

    try:
        while True:
            print("\033[H\033[J", end="")
            print(
                f"🩺 System Health — {time.strftime('%H:%M:%S')} ({platform.system()})\n"
            )

            failures = []
            all_results = []

            for check_func, threshold, label in (
                (check_disk_usage, args.disk, "Disk"),
                (check_cpu, args.cpu, "CPU"),
                (check_memory, args.memory, "Memory"),
            ):
                ok, line = check_func(threshold)
                print(("[OK] " if ok else "[FAIL]") + f" {line}")
                status_icon = "❤️‍🩹" if ok else "💔"
                all_results.append(f"{status_icon} {line}")
                if not ok:
                    failures.append(f"**{label}** - {line}")

            if args.port:
                for port in args.port:
                    ok, line = check_port(port)
                    print(("[OK]" if ok else "[FAIL]") + f" {line}")
                    status_icon = "❤️‍🩹" if ok else "💔"
                    all_results.append(f"{status_icon} {line}")
                    if not ok:
                        failures.append(f"**Port** - {line}")

            if args.process:
                ok, line = check_process(args.process)
                print(("[OK] " if ok else "[FAIL]") + f" {line}")
                status_icon = "❤️‍🩹" if ok else "💔"
                all_results.append(f"{status_icon} {line}")
                if not ok:
                    failures.append(f"**Process** - {line}")

            if args.report:
                full_message = "\n".join(all_results)
                embed_color = 0xFF0000 if failures else 0x00FF00
                report_title = (
                    "System Health Report (Issues Found)"
                    if failures
                    else "System Health Report (ALL)"
                )
                send_discord(full_message, color=embed_color, title=report_title)

            if args.notify and failures:
                for failure in failures:
                    key = failure.split("**")[1] + failure.split("-")[1]
                    if shouldAlert(key):
                        send_discord(failure, color=0xFF0000)

            if args.once:
                return 1 if failures else 0

            time.sleep(args.interval)

    except KeyboardInterrupt:
        print("\n Exiting...")
        return 0
