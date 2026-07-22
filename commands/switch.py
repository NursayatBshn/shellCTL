from core.shells import (
    shell_exists,
    set_current_shell,
    get_current_shell
)

def run(name: str):

    if not shell_exists(name):
        print(f'Shell "{name}" not found.')
        return

    current = get_current_shell()

    if current == name:
        print(f'"{name}" is already active.')
        return

    print(f'Switching to "{name}"...')

    set_current_shell(name)

    print(f'Current shell: {name}')