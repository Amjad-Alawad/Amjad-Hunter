import asyncio
import webbrowser

import httpx
from rich import box
from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, MofNCompleteColumn, Progress, TextColumn
from rich.table import Table
from rich.text import Text

from engine import USERNAME, hunt, manual_links, variants
from report import save
from sites import SITES

console = Console()
LOGO = r"""
   _     __  __      _   _    ____
  / \   |  \/  |    | | / \  |  _ \
 / _ \  | |\/| | _  | |/ _ \ | | | |
/ ___ \ | |  | || |_| / ___ \| |_| |
/_/  \_\|_|  |_| \___/_/   \_\____/
"""


def splash():
    console.clear()
    art = Text()
    for line, color in zip(LOGO.strip("\n").splitlines(), ["bright_yellow", "yellow", "orange1", "dark_orange", "red"]):
        art.append(line.ljust(38) + "\n", style=f"bold {color}")
    art.append("\n🔥  H U N T E R  🔥", style="bold white")
    console.print(Panel(Align.center(art), border_style="red", box=box.DOUBLE,
                        subtitle=f"by Amjad Alawad • {len(SITES)} sites"))


async def scan(username):
    found = []
    headers = {"User-Agent": "Mozilla/5.0 AmjadHunter/1.0"}
    with Progress(TextColumn("[orange1]{task.description}"), BarColumn(), MofNCompleteColumn(),
                  console=console) as progress:
        task = progress.add_task(username, total=len(SITES))

        def show(site, state, url):
            progress.advance(task)
            if state == "found":
                found.append(site)
                progress.console.print(f"[green]✔[/] [bold]{site:<14}[/] {url}", highlight=False)

        async with httpx.AsyncClient(headers=headers, timeout=15, follow_redirects=True) as client:
            results = await hunt(client, username, show)
    unknown = sum(state == "unknown" for _, state, _ in results)
    page = save(username, results, manual=manual_links(username))
    console.print("[bold yellow]Check these yourself (not verified):[/]")
    for site, url in manual_links(username).items():
        console.print(f"  [yellow]?[/] {site:<12} {url}", highlight=False)
    console.print(Panel(f"Found [bold green]{len(found)}[/]   Unknown [yellow]{unknown}[/]   "
                        f"Checked {len(results)}\nReport: {page}", border_style="green", expand=False))
    return page


def run(names):
    last = None
    for name in names:
        if USERNAME.match(name):
            last = asyncio.run(scan(name))
        else:
            console.print("[red]Skipped an invalid username (letters, digits, . _ - only).[/]")
    return last


def main():
    last = None
    splash()
    while True:
        menu = Table(box=box.ROUNDED, show_header=False, border_style="orange1")
        for key, label in (("1", "🔍 Search one username"), ("2", "👥 Search several usernames"),
                           ("3", "🧬 Name variants (Amjad Alawad)"), ("4", "📄 Open last report"),
                           ("0", "🚪 Exit")):
            menu.add_row(f"[bold yellow]{key}[/]", label)
        console.print(menu)
        choice = console.input("[bold red]amjad>[/] ").strip()
        if choice == "0":
            return
        if choice == "1":
            last = run([console.input("Username: ").strip()]) or last
        elif choice == "2":
            last = run(console.input("Usernames (space separated): ").split()) or last
        elif choice == "3":
            names = variants(console.input("Name: "))
            console.print("Trying: " + ", ".join(names))
            last = run(names) or last
        elif choice == "4" and last:
            webbrowser.open(last.resolve().as_uri())
        else:
            console.print("[yellow]Pick 0-4 (option 4 needs a finished search first).[/]")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        console.print("\nBye 👋")
