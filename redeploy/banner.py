import time
import sys

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"

FULL_BANNER = [
    f"{CYAN}                                                                            {RESET}",
    f"{GREEN}▄▄▄▄▄▄▄    ▄▄▄▄▄▄▄ ▄▄▄▄▄▄    ▄▄▄▄▄▄▄ ▄▄▄▄▄▄▄   ▄▄▄        ▄▄▄▄▄   ▄▄▄   ▄▄▄ {RESET}",
    f"{YELLOW}███▀▀███▄ ███▀▀▀▀▀ ███▀▀██▄ ███▀▀▀▀▀ ███▀▀███▄ ███      ▄███████▄ ███   ███ {RESET}",
    f"{MAGENTA}███▄▄███▀ ███▄▄    ███  ███ ███▄▄    ███▄▄███▀ ███      ███   ███ ▀███▄███▀ {RESET}",
    f"{RED}███▀▀██▄  ███      ███  ███ ███      ███▀▀▀▀   ███      ███▄▄▄███   ▀███▀   {RESET}",
    f"{BLUE}███  ▀███ ▀███████ ██████▀  ▀███████ ███       ████████  ▀█████▀     ███    {RESET}",
    f"{CYAN}                                                                            {RESET}",
]

def print_banner(animated=False, quiet=False):
    if quiet:
        return

    if animated:
        for line in FULL_BANNER:
            for char in line:
                sys.stdout.write(char)
                sys.stdout.flush()
                time.sleep(0.005)
            sys.stdout.write("\n")
        
        spinner = ['|', '/', '-', '\\']
        for _ in range(5):
            for s in spinner:
                sys.stdout.write(f"\r{GREEN}[+]{RESET} Initializing Redeploy Engine {s}")
                sys.stdout.flush()
                time.sleep(0.1)
        sys.stdout.write(f"\r{GREEN}[+]{RESET} Engine Ready.                       \n\n")
    else:
        for line in FULL_BANNER:
            print(line)
        print(f"{GREEN}[+]{RESET} Redeploy 1.0.0\n")
