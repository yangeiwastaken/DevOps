import argparse
import sys
from dosak.modules import health

def main():
    parser = argparse.ArgumentParser(
        prog="dosak",
        description="DevOps Swiss Army Knife (DOSAK)")
    
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    
    # subparser
    subparsers = parser.add_subparsers(
        dest="command",
        required=True, 
        help="Available commands")

    # 1. HEALTH SUBCOMMAND
    health_parser = subparsers.add_parser("health", help="System health checks")
    health_parser.add_argument("--disk", type=int, default=80, help="Disk threshold (percent)")
    health_parser.add_argument("--cpu", type=int, default=80, help="CPU threshold (percent)")
    health_parser.add_argument("--memory", type=int, default=80, help="Memory threshold (percent)")
    health_parser.add_argument("--once",   action="store_true", help="Run a single check and exit")
    health_parser.add_argument("--interval", type=float, default=60, help="Seconds between checks")
    health_parser.add_argument("--port", type=int, action="append", help="Check specific port(s) is listening (e.g. 80)")
    health_parser.add_argument("--process", type=str, help="Check if a specific process is running (e.g. nginx or python)")
    health_parser.add_argument("--notify", action="store_true", help="Send Discord alert on failure")
    health_parser.add_argument("--report", action="store_true", help="Send FULL Discord alert on every run")
    health_parser.set_defaults(func=health.run_check) 

    # Parse the arguments
    args = parser.parse_args()

    exit_code = args.func(args)
    sys.exit(exit_code)

if __name__ == "__main__":
    main()