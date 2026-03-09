"""CLI interface for GarbleGoop."""

from __future__ import annotations

import argparse
import sys

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from .modes import ALL_MODES, garble, chain_garble, random_garble, chaos_garble

console = Console()

BANNER = r"""
   ██████╗  █████╗ ██████╗ ██████╗ ██╗     ███████╗
  ██╔════╝ ██╔══██╗██╔══██╗██╔══██╗██║     ██╔════╝
  ██║  ███╗███████║██████╔╝██████╔╝██║     █████╗
  ██║   ██║██╔══██║██╔══██╗██╔══██╗██║     ██╔══╝
  ╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗███████╗
   ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚══════╝
   ██████╗  ██████╗  ██████╗ ██████╗
  ██╔════╝ ██╔═══██╗██╔═══██╗██╔══██╗
  ██║  ███╗██║   ██║██║   ██║██████╔╝
  ██║   ██║██║   ██║██║   ██║██╔═══╝
  ╚██████╔╝╚██████╔╝╚██████╔╝██║
   ╚═════╝  ╚═════╝  ╚═════╝ ╚═╝
"""


def show_modes():
    table = Table(
        title="🫠 Available Garble Modes",
        box=box.ROUNDED,
        border_style="magenta",
    )
    table.add_column("Mode", style="bold cyan", min_width=12)
    table.add_column("Description", style="green")
    table.add_column("Example", style="yellow")

    examples = {
        "sarcasm": "hElLo WoRlD",
        "uwu": "hewwo wowwd uwu",
        "zalgo": "h̸̢e̵l̶l̴o̷",
        "pig-latin": "ellohay orldway",
        "leet": "h3||0 w0r|d",
        "drunk": "helllo worrld *hic*",
        "emoji": "👋 🌍",
        "morse": ".... . .-.. .-.. ---",
        "reverse": "dlrow olleh",
        "scramble": "hlelo wlord",
        "vaporwave": "ｈ ｅ ｌ ｌ ｏ",
        "pirate": "ahoy matey! Arrr!",
        "baby": "hewwo wowwd *giggles*",
        "owo": "hewwo wowwd (ᵘʷᵘ)",
        "rot13": "uryyb jbeyq",
        "void": "h░e▒l▓l█o",
        "shakespeare": "Forsooth! Hark!",
    }

    for mode, (_, desc) in ALL_MODES.items():
        table.add_row(mode, desc, examples.get(mode, ""))

    console.print(table)


def interactive_mode():
    console.print(BANNER, style="bold magenta")
    console.print(Panel(
        "[bold cyan]Feed me text. I garble it. Simple.[/bold cyan]\n\n"
        "[dim]Commands: modes, random, chaos, chain <mode1,mode2,...>, quit[/dim]",
        title="[bold magenta]~ GarbleGoop Interactive ~[/bold magenta]",
        border_style="magenta",
    ))

    show_modes()

    while True:
        console.print()
        mode_input = console.input("[bold magenta]Mode> [/bold magenta]").strip().lower()

        if mode_input in ("q", "quit", "exit"):
            console.print("[dim]Goodbye! May your text stay garbled. 🫠[/dim]")
            break

        if mode_input == "modes":
            show_modes()
            continue

        text = console.input("[bold cyan]Text> [/bold cyan]").strip()
        if not text:
            console.print("[red]Need some text to garble![/red]")
            continue

        if mode_input == "random":
            result, used_mode = random_garble(text)
            console.print(f"[dim](Used: {used_mode})[/dim]")
            console.print(Panel(result, border_style="green", title="Garbled"))

        elif mode_input == "chaos":
            result, used_modes = chaos_garble(text)
            console.print(f"[dim](Chain: {' → '.join(used_modes)})[/dim]")
            console.print(Panel(result, border_style="red", title="CHAOS"))

        elif mode_input.startswith("chain"):
            parts = mode_input.replace("chain", "").strip()
            modes = [m.strip() for m in parts.split(",") if m.strip()]
            if not modes:
                console.print("[red]Usage: chain mode1,mode2,mode3[/red]")
                continue
            invalid = [m for m in modes if m not in ALL_MODES]
            if invalid:
                console.print(f"[red]Unknown modes: {', '.join(invalid)}[/red]")
                continue
            result = chain_garble(text, modes)
            console.print(f"[dim](Chain: {' → '.join(modes)})[/dim]")
            console.print(Panel(result, border_style="yellow", title="Chained"))

        elif mode_input in ALL_MODES:
            result = garble(text, mode_input)
            console.print(Panel(result, border_style="green", title=f"[{mode_input}]"))

        else:
            console.print(f"[red]Unknown mode: {mode_input}. Type 'modes' to see available modes.[/red]")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="garblegoop",
        description="🫠 GarbleGoop - Text garbling Swiss army knife",
    )
    parser.add_argument(
        "mode",
        nargs="?",
        default=None,
        help="Garble mode (sarcasm, uwu, zalgo, etc.) or 'random'/'chaos'",
    )
    parser.add_argument(
        "text",
        nargs="*",
        help="Text to garble (or pipe via stdin)",
    )
    parser.add_argument(
        "--chain",
        type=str,
        help="Comma-separated list of modes to chain",
    )
    parser.add_argument(
        "--list", "-l",
        action="store_true",
        help="List all available garble modes",
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Enter interactive garbling mode",
    )
    parser.add_argument(
        "--intensity",
        type=int,
        default=5,
        help="Intensity for zalgo mode (1-15, default 5)",
    )
    return parser


def run_cli():
    parser = build_parser()
    args = parser.parse_args()

    if args.list:
        show_modes()
        return

    if args.interactive or args.mode is None:
        interactive_mode()
        return

    text = " ".join(args.text) if args.text else sys.stdin.read().strip()
    if not text:
        console.print("[red]No text provided! Pipe text or pass as argument.[/red]")
        sys.exit(1)

    if args.chain:
        modes = [m.strip() for m in args.chain.split(",")]
        invalid = [m for m in modes if m not in ALL_MODES]
        if invalid:
            console.print(f"[red]Unknown modes: {', '.join(invalid)}[/red]")
            sys.exit(1)
        result = chain_garble(text, modes)
        print(result)

    elif args.mode == "random":
        result, mode = random_garble(text)
        sys.stderr.write(f"(mode: {mode})\n")
        print(result)

    elif args.mode == "chaos":
        result, modes = chaos_garble(text)
        sys.stderr.write(f"(chain: {' → '.join(modes)})\n")
        print(result)

    elif args.mode in ALL_MODES:
        if args.mode == "zalgo":
            result = garble(text, args.mode, intensity=args.intensity)
        else:
            result = garble(text, args.mode)
        print(result)

    else:
        console.print(f"[red]Unknown mode: {args.mode}[/red]")
        console.print("Use --list to see available modes")
        sys.exit(1)
