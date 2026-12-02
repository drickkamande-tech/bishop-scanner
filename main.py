
import argparse
import sys

from rich.console import Console
from rich.panel import Panel

from core.scanner import BishopScanner
from reporting.reporter import save_report
from utils.validators import validate_target

console = Console()

BANNER = r"""
 ____  ___ ____  _   _ ____
| __ )|_ _/ ___|| | | |  _ \
|  _ \ | |\___ \| |_| | |_) |
| |_) || | ___) |  _  |  __/
|____/|___|____/|_| |_|_|

SHADOW BISHOPS SECURITY ENGINE
ADVANCED WEB SECURITY ASSESSMENT
"""

def main():
    parser = argparse.ArgumentParser(
        description="BISHOP SCANNER - Web Security Assessment"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="BISHOP SCANNER 1.0.0"
    )

    sub = parser.add_subparsers(dest="command")

    scan = sub.add_parser("scan")
    scan.add_argument("target")
    scan.add_argument("--authorized", action="store_true")
    scan.add_argument(
        "--format",
        choices=["json", "html"],
        default="json"
    )
    scan.add_argument("--timeout", type=int, default=10)

    args = parser.parse_args()

    console.print(
        Panel(BANNER, style="bold green")
    )

    if args.command != "scan":
        parser.print_help()
        return

    if not args.authorized:
        console.print("[red]Authorization confirmation required.[/red]")
        sys.exit(1)

    if not 3 <= args.timeout <= 30:
        console.print("[red]Timeout must be between 3 and 30 seconds.[/red]")
        sys.exit(1)

    try:
        target = validate_target(args.target)

        console.print(f"[cyan]Target:[/cyan] {target}")

        scanner = BishopScanner(
            target=target,
            timeout=args.timeout
        )

        results = scanner.run()

        output = save_report(results, args.format)

        console.print(
            Panel(
                f"[green]Assessment completed.[/green]\nReport: {output}",
                title="BISHOP SCANNER"
            )
        )

    except Exception as error:
        console.print(f"[red]Assessment failed: {error}[/red]")
        sys.exit(1)


if __name__ == "__main__":
    main()
