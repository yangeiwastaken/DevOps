import argparse
import time
import psutil
import sys
import platform
from notifier import send_discord

_last_alert: dict[str, float] = {}
COOLDOWN = 60


def shouldAlert(key: str) -> bool:
    now = time.time()
    if now - _last_alert.get(key, 0) >= COOLDOWN:
        _last_alert[key] = now
        return True
    return False


def check_disk_usage(threshold=80):
    usage = psutil.disk_usage("/")
    percent = (usage.used / usage.total) * 100
    ok = percent <= threshold
    return ok, f"Disk usage: {percent:.1f}% (limit {threshold}%)"


def check_memory(threshold=80):
    memory = psutil.virtual_memory()
    ok = memory.percent <= threshold
    return ok, f"Memory usage: {memory.percent:.1f}% (limit {threshold}%)"


def check_cpu(threshold=80):
    cpu_percent = psutil.cpu_percent(interval=1)
    ok = cpu_percent <= threshold
    return ok, f"CPU usage: {cpu_percent:.1f}% (limit {threshold}%)"


def run_once(args) -> list[str]:
    failures = []
    for check, threshold, label in (
        (check_disk_usage, args.disk, "Disk"),
        (check_memory, args.memory, "Memory"),
        (check_cpu, args.cpu, "CPU"),
    ):
        ok, line = check(threshold)
        print(("[OK]" if ok else "[FAIL]") + f" {line}")
        if not ok:
            failures.append(f"**{label}**-{line}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="System Health Checker")
    parser.add_argument(
        "--disk", type=int, default=80, help="Disk usage threshold percentage"
    )
    parser.add_argument(
        "--memory", type=int, default=80, help="Memory usage threshold percentage"
    )
    parser.add_argument(
        "--cpu", type=int, default=80, help="CPU usage threshold percentage"
    )
    parser.add_argument(
        "--notify", action="store_true", help="Send Discord alert on failure"
    )
    parser.add_argument(
        "--once", action="store_true", help="Run a single check and exit"
    )
    parser.add_argument(
        "--interval", type=float, default=60, help="Seconds between checks"
    )
    args = parser.parse_args()

    try:
        while True:
            print("\033[H\033[J", end="")
            print(
                f"🩺 System Health — {time.strftime('%H:%M:%S')} ({platform.system()})\n"
            )

            failures = run_once(args)
            if failures and args.notify:
                message = "\n".join(failures)
                send_discord(message, color=0xFF0000)

            if args.once:
                break

            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("exiting...")
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
