import argparse

from commands.list_shells import run as list_shells
from commands.current import run as current
from core.config import ensure_dirs
from commands.switch import run as switch_shell

ensure_dirs()
parser = argparse.ArgumentParser(
    prog="shellctl",
    description="Shell manager for Hyprland configurations"
)

sub = parser.add_subparsers(dest="command")

switch_parser = sub.add_parser(
    "switch",
    help="Switch active shell"
)

switch_parser.add_argument(
    "name",
    help="Shell name"
)

sub.add_parser("list")
sub.add_parser("current")

args = parser.parse_args()

match args.command:

    case "list":
        list_shells()

    case "current":
        current()

    case "switch":
        switch_shell(args.name)

    case _:
        parser.print_help()