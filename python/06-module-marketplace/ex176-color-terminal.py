# ═══════════════════════════════════════════════════════
# 🐍 EXERCISE 176: The Color Terminal
# MODULE: Module Marketplace | TOPIC: rich library, colorama alternative
# ═══════════════════════════════════════════════════════
#
# 📖 THE STORY:
# Your CLI tools look like they're from 1985 — plain white text on
# a black screen. The `rich` library transforms terminal output into
# beautiful, readable interfaces. Today you'll build a styled system
# status dashboard that looks like a real monitoring tool.
#
# 🎯 YOUR MISSION:
# 1) pip install rich  (shown as a comment)
# 2) from rich import print as rprint — coloured markup output
# 3) rich.table.Table — display tabular data with borders
# 4) rich.panel.Panel — boxed content with a title
# 5) rich.progress.Progress — fake progress bar loop
# 6) Also show the colorama ANSI approach as an alternative (no extra lib)
#
# 💡 HINT: rich markup uses [bold red]...[/bold red] BBCode-style tags.
#
# ────────────────────────────────────────────────────
# ✏️  YOUR CODE BELOW:
# ────────────────────────────────────────────────────




# ═══════════════════════════════════════════════════════
# 📖 ANSWER — Only peek after you've genuinely tried!
#
#
#
#
#
# ────────────────────────────────────────────────────
import time
import random

# ── Install note ─────────────────────────────────────
# pip install rich
# pip install colorama   (for the ANSI alternative)

# ── APPROACH A: raw ANSI codes (zero dependencies) ───
print("=" * 50)
print("APPROACH A: Raw ANSI Codes (no extra libraries)")
print("=" * 50)

RESET  = "\033[0m"
BOLD   = "\033[1m"
RED    = "\033[31m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
BLUE   = "\033[34m"
CYAN   = "\033[36m"
BG_RED = "\033[41m"

print(f"{RED}[ERROR]{RESET} Database connection failed")
print(f"{YELLOW}[WARN] {RESET} Disk usage above 80%")
print(f"{GREEN}[OK]   {RESET} Web server running")
print(f"{BOLD}{BLUE}Server Status Dashboard{RESET}")


# ── APPROACH B: rich library ─────────────────────────
try:
    from rich import print as rprint
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
    from rich.console import Console
    from rich.text import Text

    console = Console()

    print("\n" + "=" * 50)
    print("APPROACH B: rich library")
    print("=" * 50)

    # ── 2: Coloured markup ────────────────────────────
    rprint("[bold red][ERROR][/bold red] Database connection failed")
    rprint("[bold yellow][WARN] [/bold yellow] Disk usage above 80%")
    rprint("[bold green][OK]   [/bold green] Web server running")
    rprint("[bold blue]Server Status Dashboard[/bold blue]")

    # ── 3: Table ──────────────────────────────────────
    table = Table(title="System Status", show_header=True, header_style="bold cyan")
    table.add_column("Service",  style="bold",    width=18)
    table.add_column("Status",   justify="center", width=10)
    table.add_column("CPU %",    justify="right",  width=8)
    table.add_column("Mem (MB)", justify="right",  width=10)
    table.add_column("Uptime",   justify="right",  width=12)

    services = [
        ("web-server",   "RUNNING", 12, 256,  "5d 03h"),
        ("api-gateway",  "RUNNING", 34, 512,  "5d 03h"),
        ("database",     "RUNNING", 8,  1024, "12d 07h"),
        ("cache-redis",  "RUNNING", 2,  128,  "5d 03h"),
        ("queue-worker", "STOPPED", 0,  0,    "—"),
        ("log-shipper",  "WARN",    5,  64,   "1h 22m"),
    ]

    status_styles = {
        "RUNNING": "[bold green]RUNNING[/bold green]",
        "STOPPED": "[bold red]STOPPED[/bold red]",
        "WARN":    "[bold yellow]WARN[/bold yellow]",
    }

    for name, status, cpu, mem, uptime in services:
        table.add_row(name, status_styles[status], str(cpu), str(mem), uptime)

    console.print(table)

    # ── 4: Panel ──────────────────────────────────────
    summary = Text()
    summary.append("Total services : ", style="bold")
    summary.append(f"{len(services)}\n")
    summary.append("Running        : ", style="bold")
    summary.append(f"{sum(1 for _, s, *_ in services if s=='RUNNING')}\n", style="green")
    summary.append("Stopped        : ", style="bold")
    summary.append(f"{sum(1 for _, s, *_ in services if s=='STOPPED')}\n", style="red")

    console.print(Panel(summary, title="[bold]Dashboard Summary[/bold]", border_style="blue"))

    # ── 5: Progress bar ───────────────────────────────
    print()
    tasks = ["Checking services", "Scanning ports", "Testing DB connection", "Done"]
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        transient=True,
    ) as progress:
        task_id = progress.add_task("[cyan]Running health checks...", total=40)
        for step in range(40):
            time.sleep(0.03)
            progress.update(task_id, advance=1,
                            description=f"[cyan]{tasks[min(step // 10, 3)]}")

    rprint("[bold green]Health check complete![/bold green]")

except ImportError:
    print("\n[rich not installed]")
    print("To install: pip install rich")
    print("\nThe code above would run if rich were available.")
    print("It demonstrates: rprint markup, Table, Panel, and Progress.")


# ── APPROACH C: colorama (cross-platform ANSI) ────────
print("\n" + "=" * 50)
print("APPROACH C: colorama (cross-platform ANSI)")
print("=" * 50)
try:
    import colorama
    from colorama import Fore, Back, Style
    colorama.init(autoreset=True)

    print(Fore.RED   + Style.BRIGHT + "[ERROR] " + Style.RESET_ALL + "Disk almost full")
    print(Fore.GREEN + Style.BRIGHT + "[OK]    " + Style.RESET_ALL + "All systems nominal")
    print(Back.BLUE  + Fore.WHITE   + "  SYSTEM DASHBOARD  " + Style.RESET_ALL)
except ImportError:
    print("[colorama not installed — pip install colorama]")
    print("colorama.init(autoreset=True) enables Windows ANSI support.")
    print("Fore.RED, Back.BLUE, Style.BRIGHT work like ANSI codes but portably.")

# ═══════════════════════════════════════════════════════
#
# 📝 WHAT YOU LEARNED:
# ✅ ANSI escape codes — \033[31m = red; \033[0m = reset; no dependencies needed
# ✅ rich markup — [bold red]text[/bold red] BBCode-style tags for styled output
# ✅ rich.table.Table — auto-sized columns with borders, colours, and alignment
# ✅ rich.panel.Panel — draws a titled box around any renderable content
# ✅ rich.progress.Progress — composable progress bars with spinners, ETA, etc.
#
# 🔗 BUILDS ON: Exercise 175 — re module (regex for parsing, now we style output)
# 🚀 NEXT: Exercise 177 — The Progress Bar (tqdm deep-dive)
