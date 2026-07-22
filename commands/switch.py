from core.exceptions import ShellCtlError
from core.switcher import switch_shell


def run(args):
    try:
        switch_shell(args.name)
        print(f'Switched to "{args.name}"')
    except ShellCtlError as e:
        print(f"Error: {e}")