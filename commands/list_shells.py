from core.shells import get_shells, get_current_shell


def run():
    current = get_current_shell()

    print("\nInstalled shells:\n")

    for shell in get_shells():

        icon = "●" if shell == current else "○"

        print(f"{icon} {shell}")