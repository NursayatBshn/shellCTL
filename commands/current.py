from core.shells import get_current_shell


def run():
    current = get_current_shell()

    if current is None:
        print("No active shell.")
        return

    print(current)