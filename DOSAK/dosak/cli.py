import argparse
import sys
from dosak.modules import health, yaml_tools, api_tools


def forceUTF8() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")


def main():
    forceUTF8()

    parser = argparse.ArgumentParser(
        prog="dosak", description="DevOps Swiss Army Knife (DOSAK)"
    )

    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")

    # subparser
    subparsers = parser.add_subparsers(
        dest="command", required=True, help="Available commands"
    )

    # 1. HEALTH SUBCOMMAND
    health_parser = subparsers.add_parser("health", help="System health checks")
    health_parser.add_argument(
        "--disk", type=int, default=80, help="Disk threshold (percent)"
    )
    health_parser.add_argument(
        "--cpu", type=int, default=80, help="CPU threshold (percent)"
    )
    health_parser.add_argument(
        "--memory", type=int, default=80, help="Memory threshold (percent)"
    )
    health_parser.add_argument(
        "--once", action="store_true", help="Run a single check and exit"
    )
    health_parser.add_argument(
        "--interval", type=float, default=60, help="Seconds between checks"
    )
    health_parser.add_argument(
        "--port",
        type=int,
        action="append",
        help="Check specific port(s) is listening (e.g. 80)",
    )
    health_parser.add_argument(
        "--process",
        type=str,
        help="Check if a specific process is running (e.g. nginx or python)",
    )
    health_parser.add_argument(
        "--notify", action="store_true", help="Send Discord alert on failure"
    )
    health_parser.add_argument(
        "--report", action="store_true", help="Send FULL Discord alert on every run"
    )
    health_parser.set_defaults(func=health.run_check)

    # 2. YAML SUBCOMMAND
    yaml_parser = subparsers.add_parser("yaml", help="YAML configuration tools")
    yaml_sub = yaml_parser.add_subparsers(dest="yaml_command", required=True)

    # --- dosak yaml get <file> <key> ---
    yaml_get = yaml_sub.add_parser("get", help="Extract a value")
    yaml_get.add_argument("--file", help="Path to YAML file")
    yaml_get.add_argument("--key", help="Key path (e.g. spec.replicas)")
    yaml_get.set_defaults(func=yaml_tools.get_value)

    # --- dosak yaml set <file> <key> <value> ---
    yaml_set = yaml_sub.add_parser("set", help="Modify a value in place")
    yaml_set.add_argument("--file", help="Path to YAML file")
    yaml_set.add_argument("--key", help="Key path (e.g. spec.replicas)")
    yaml_set.add_argument("--value", help="New value to set")
    yaml_set.set_defaults(func=yaml_tools.set_value)

    # --- dosak yaml convert <file> --to json ---
    yaml_convert = yaml_sub.add_parser(
        "convert", help="Convert YAML to JSON or vice versa"
    )
    yaml_convert.add_argument("--file", help="Path to YAML file")
    yaml_convert.add_argument(
        "--to", choices=["json", "yaml"], default="json", help="Target format"
    )
    yaml_convert.set_defaults(func=yaml_tools.convert)

    # --- dosak yaml lint <file> ---
    yaml_lint = yaml_sub.add_parser("lint", help="Check YAML syntax")
    yaml_lint.add_argument("--file", help="Path to YAML file")
    yaml_lint.set_defaults(func=yaml_tools.lint)

    # dosak api
    api_parser = subparsers.add_parser("api", help="External API and endpoint checks")
    api_sub = api_parser.add_subparsers(dest="api_command", required=True)

    api_ping = api_sub.add_parser(
        "ping", help="Check if a URL is responding with 200 OK"
    )
    api_ping.add_argument(
        "url", type=str, help="The full URL to check (e.g., https://google.com)"
    )
    api_ping.add_argument(
        "--timeout", type=int, default=5, help="Request timeout in seconds"
    )
    api_ping.set_defaults(func=api_tools.ping_url)

    # Parse the arguments
    args = parser.parse_args()

    exit_code = args.func(args)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
