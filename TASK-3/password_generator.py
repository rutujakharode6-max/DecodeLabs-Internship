# -*- coding: utf-8 -*-
import random
import string
import time
import os
import io
import sys

# ─── ANSI Color Codes ────────────────────────────────────────────────────────
class Colors:
    RESET       = "\033[0m"
    BOLD        = "\033[1m"
    DIM         = "\033[2m"
    ITALIC      = "\033[3m"

    BLACK       = "\033[30m"
    RED         = "\033[31m"
    GREEN       = "\033[32m"
    YELLOW      = "\033[33m"
    BLUE        = "\033[34m"
    MAGENTA     = "\033[35m"
    CYAN        = "\033[36m"
    WHITE       = "\033[37m"

    BRIGHT_RED     = "\033[91m"
    BRIGHT_GREEN   = "\033[92m"
    BRIGHT_YELLOW  = "\033[93m"
    BRIGHT_BLUE    = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN    = "\033[96m"
    BRIGHT_WHITE   = "\033[97m"

    BG_BLACK    = "\033[40m"
    BG_BLUE     = "\033[44m"
    BG_MAGENTA  = "\033[45m"
    BG_CYAN     = "\033[46m"
    BG_DARK     = "\033[48;5;236m"
    BG_DARKER   = "\033[48;5;233m"
    BG_GREEN    = "\033[42m"
    BG_YELLOW   = "\033[43m"

C = Colors

# ─── Enable ANSI + UTF-8 on Windows ─────────────────────────────────────────
if sys.platform == "win32":
    import ctypes
    kernel32 = ctypes.windll.kernel32
    kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    # Force UTF-8 so box-drawing / block chars render correctly
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stdin  = io.TextIOWrapper(sys.stdin.buffer,  encoding="utf-8", errors="replace")

# ─── Helpers ─────────────────────────────────────────────────────────────────
import re as _re
_ANSI = _re.compile(r'\033\[[0-9;]*m')

def _vlen(s):  """Visible length of a string (strips ANSI codes)."""; return len(_ANSI.sub('', s))
def ansi_pad(s, width, align='left'):
    """Pad *s* to *width* visible chars; align = 'left' | 'right' | 'center'."""
    pad = max(0, width - _vlen(s))
    if align == 'right':  return ' ' * pad + s
    if align == 'center': return ' ' * (pad // 2) + s + ' ' * (pad - pad // 2)
    return s + ' ' * pad

def clr():
    os.system("cls" if sys.platform == "win32" else "clear")

def print_slow(text, delay=0.03, end="\n"):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(end)
    sys.stdout.flush()

def center_text(text, width=60, fill=" "):
    return text.center(width, fill)

def status_ok(msg):
    print(f"  {C.BRIGHT_GREEN}✓{C.RESET}  {C.WHITE}{msg}{C.RESET}")

def status_err(msg):
    print(f"  {C.BRIGHT_RED}✗{C.RESET}  {C.BRIGHT_RED}Error:{C.RESET} {C.WHITE}{msg}{C.RESET}")

def status_info(msg):
    print(f"  {C.BRIGHT_CYAN}ℹ{C.RESET}  {C.WHITE}{msg}{C.RESET}")

def status_warn(msg):
    print(f"  {C.BRIGHT_YELLOW}⚠{C.RESET}  {C.BRIGHT_YELLOW}{msg}{C.RESET}")

def status_proc(msg):
    print(f"  {C.BRIGHT_MAGENTA}⚙{C.RESET}  {C.DIM}{msg}{C.RESET}")

def divider(char="─", width=60, color=C.DIM):
    print(f"{color}{char * width}{C.RESET}")

# ─── ASCII Art Banner ─────────────────────────────────────────────────────────
ASCII_ART = [
    r"  ██████╗  █████╗ ███████╗███████╗",
    r"  ██╔══██╗██╔══██╗██╔════╝██╔════╝",
    r"  ██████╔╝███████║███████╗███████╗",
    r"  ██╔═══╝ ██╔══██║╚════██║╚════██║",
    r"  ██║     ██║  ██║███████║███████║",
    r"  ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝",
    r"",
    r"   ██████╗ ███████╗███╗   ██╗",
    r"  ██╔════╝ ██╔════╝████╗  ██║",
    r"  ██║  ███╗█████╗  ██╔██╗ ██║",
    r"  ██║   ██║██╔══╝  ██║╚██╗██║",
    r"  ╚██████╔╝███████╗██║ ╚████║",
    r"   ╚═════╝ ╚══════╝╚═╝  ╚═══╝",
]

BANNER_COLORS = [
    C.BRIGHT_CYAN, C.BRIGHT_CYAN, C.BRIGHT_BLUE, C.BRIGHT_BLUE,
    C.BRIGHT_MAGENTA, C.BRIGHT_MAGENTA, C.RESET,
    C.BRIGHT_MAGENTA, C.BRIGHT_MAGENTA, C.CYAN, C.CYAN, C.BRIGHT_BLUE, C.BRIGHT_BLUE,
]

def show_banner():
    print()
    for line, color in zip(ASCII_ART, BANNER_COLORS):
        print(f"{color}{line}{C.RESET}")
    print()
    tagline = "        ── Secure  •  Fast  •  Customizable ──"
    print(f"{C.DIM}{C.ITALIC}{tagline}{C.RESET}")
    print()

# ─── Loading Animation ────────────────────────────────────────────────────────
def loading_animation(message, duration=1.8):
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        frame = frames[i % len(frames)]
        sys.stdout.write(f"\r  {C.BRIGHT_CYAN}{frame}{C.RESET}  {C.DIM}{message}{C.RESET}   ")
        sys.stdout.flush()
        time.sleep(0.08)
        i += 1
    sys.stdout.write(f"\r  {C.BRIGHT_GREEN}✓{C.RESET}  {C.WHITE}{message}{C.RESET}   \n")
    sys.stdout.flush()

def dot_loading(message, dots=5, delay=0.3):
    sys.stdout.write(f"  {C.BRIGHT_CYAN}⚙{C.RESET}  {C.DIM}{message}{C.RESET}")
    sys.stdout.flush()
    for _ in range(dots):
        time.sleep(delay)
        sys.stdout.write(f"{C.BRIGHT_CYAN}.{C.RESET}")
        sys.stdout.flush()
    print()

# ─── Welcome Screen ───────────────────────────────────────────────────────────
def welcome_screen():
    clr()
    # Animated banner
    print()
    for i, (line, color) in enumerate(zip(ASCII_ART, BANNER_COLORS)):
        print(f"{color}{line}{C.RESET}")
        time.sleep(0.04)

    tagline = "        ── Secure  •  Fast  •  Customizable ──"
    print(f"{C.DIM}{C.ITALIC}{tagline}{C.RESET}")
    print()

    divider("═", 60, C.DIM)
    print()

    # Loading sequence
    dot_loading("Initializing security module", dots=6, delay=0.18)
    time.sleep(0.1)
    loading_animation("Loading cryptographic engine", duration=1.2)
    loading_animation("Configuring character pools", duration=0.8)
    loading_animation("Setting up secure environment", duration=0.9)
    print()
    status_ok("All systems operational")
    print()
    divider("═", 60, C.DIM)
    time.sleep(0.5)
    print(f"\n  {C.DIM}Press {C.RESET}{C.BRIGHT_WHITE}[Enter]{C.DIM} to continue...{C.RESET}", end="")
    input()

# ─── Main Menu ────────────────────────────────────────────────────────────────
def show_menu():
    clr()
    print()
    # Compact header
    print(f"  {C.BRIGHT_CYAN}╔{'═'*40}╗{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}{'  PASSWORD GENERATOR  v2.0':^40}{C.RESET}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}╠{'═'*40}╣{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}  {C.BRIGHT_GREEN}1.{C.RESET}  {C.WHITE}Quick Generate{C.DIM}  (default settings){C.RESET}{'':6}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}  {C.BRIGHT_YELLOW}2.{C.RESET}  {C.WHITE}Custom Generate{C.DIM}  (fine-grained){C.RESET}{'':6}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}  {C.BRIGHT_MAGENTA}3.{C.RESET}  {C.WHITE}Batch Generate{C.DIM}  (multiple at once){C.RESET}{'':5}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}  {C.BRIGHT_RED}4.{C.RESET}  {C.WHITE}Exit{C.RESET}{'':32}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}╚{'═'*40}╝{C.RESET}")
    print()

def get_menu_choice():
    show_menu()
    while True:
        choice = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Enter choice {C.DIM}[1-4]{C.RESET}: {C.BRIGHT_WHITE}").strip()
        print(C.RESET, end="")
        if choice in ("1", "2", "3", "4"):
            return choice
        status_err("Invalid option. Please enter 1, 2, 3, or 4.")

# ─── Password Strength Meter ──────────────────────────────────────────────────
def strength_bar(password):
    score = 0
    has_lower  = any(c.islower()  for c in password)
    has_upper  = any(c.isupper()  for c in password)
    has_digit  = any(c.isdigit()  for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    length     = len(password)

    score += has_lower + has_upper + has_digit + has_symbol
    if length >= 8:  score += 1
    if length >= 12: score += 1
    if length >= 16: score += 1
    if length >= 20: score += 1

    # 0-8 scale → label
    if score <= 2:   label, color, filled = "WEAK",      C.BRIGHT_RED,    2
    elif score <= 4: label, color, filled = "FAIR",      C.BRIGHT_YELLOW, 4
    elif score <= 6: label, color, filled = "STRONG",    C.BRIGHT_GREEN,  6
    else:            label, color, filled = "VERY STRONG", C.BRIGHT_CYAN, 8

    bar_width = 20
    filled_n  = int((filled / 8) * bar_width)
    bar       = "█" * filled_n + "░" * (bar_width - filled_n)
    return f"{color}{bar}{C.RESET}  {color}{C.BOLD}{label}{C.RESET}"

# ─── Display Password Result ──────────────────────────────────────────────────
def display_password(password):
    inner = max(len(password) + 6, 44)

    pw_colored   = f"{C.BOLD}{C.BRIGHT_WHITE}{password}{C.RESET}"
    title_line   = ansi_pad(f"  Generated Password", inner, 'center')
    pw_line      = ansi_pad(f"  {pw_colored}  ", inner)
    strength     = strength_bar(password)
    str_line     = ansi_pad(f"  Strength: {strength}", inner)
    copy_msg     = f"  ℹ  Copy the password above  ({len(password)} chars)"
    footer_line  = ansi_pad(f"{C.DIM}{copy_msg}{C.RESET}", inner)

    print()
    print(f"  {C.BRIGHT_GREEN}╔{'═' * inner}╗{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}║{C.RESET}{title_line}{C.BRIGHT_GREEN}║{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}╠{'═' * inner}╣{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}║{C.RESET}{pw_line}{C.BRIGHT_GREEN}║{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}╠{'═' * inner}╣{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}║{C.RESET}{str_line}{C.BRIGHT_GREEN}║{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}╠{'═' * inner}╣{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}║{C.RESET}{footer_line}{C.BRIGHT_GREEN}║{C.RESET}")
    print(f"  {C.BRIGHT_GREEN}╚{'═' * inner}╝{C.RESET}")
    print()

# ─── Character Pool Summary ───────────────────────────────────────────────────
def show_pool_summary(use_upper, use_lower, use_digits, use_symbols):
    print()
    print(f"  {C.BRIGHT_CYAN}┌─{'─'*36}─┐{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}│{C.RESET}{C.BOLD}  Character Pool Configuration{C.RESET}{'':8}{C.BRIGHT_CYAN}│{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}├─{'─'*36}─┤{C.RESET}")

    def checkbox(enabled, label, example):
        tick    = f"{C.BRIGHT_GREEN}[✓]{C.RESET}" if enabled else f"{C.BRIGHT_RED}[✗]{C.RESET}"
        eg_str  = f"{C.DIM}{example}{C.RESET}" if enabled else f"{C.DIM}---{C.RESET}"
        lbl_pad = ansi_pad(f"{C.WHITE}{label}{C.RESET}", 18)
        eg_pad  = ansi_pad(eg_str, 10)
        print(f"  {C.BRIGHT_CYAN}│{C.RESET}  {tick}  {lbl_pad}  {eg_pad}  {C.BRIGHT_CYAN}│{C.RESET}")

    checkbox(use_upper,   "Uppercase Letters", "A-Z")
    checkbox(use_lower,   "Lowercase Letters", "a-z")
    checkbox(use_digits,  "Digits",            "0-9")
    checkbox(use_symbols, "Special Symbols",   "!@#$%^&*")
    print(f"  {C.BRIGHT_CYAN}└─{'─'*36}─┘{C.RESET}")
    print()

# ─── Generate Password ────────────────────────────────────────────────────────
def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    pool = ""
    guaranteed = []

    if use_upper:
        pool += string.ascii_uppercase
        guaranteed.append(random.choice(string.ascii_uppercase))
    if use_lower:
        pool += string.ascii_lowercase
        guaranteed.append(random.choice(string.ascii_lowercase))
    if use_digits:
        pool += string.digits
        guaranteed.append(random.choice(string.digits))
    if use_symbols:
        pool += string.punctuation
        guaranteed.append(random.choice(string.punctuation))

    if not pool:
        return None

    remaining = [random.choice(pool) for _ in range(length - len(guaranteed))]
    combined  = guaranteed + remaining
    random.shuffle(combined)
    return "".join(combined)

# ─── Quick Generate ───────────────────────────────────────────────────────────
def quick_generate():
    clr()
    print()
    print(f"  {C.BRIGHT_CYAN}╔{'═'*40}╗{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}{'  ⚡  QUICK GENERATE':^40}{C.RESET}{C.BRIGHT_CYAN}║{C.RESET}")
    print(f"  {C.BRIGHT_CYAN}╚{'═'*40}╝{C.RESET}")
    print()

    status_info("Using default secure configuration")
    print()

    while True:
        raw = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Password length {C.DIM}[8-128, default=16]{C.RESET}: {C.BRIGHT_WHITE}").strip()
        print(C.RESET, end="")
        if raw == "":
            length = 16
            break
        if raw.isdigit() and 8 <= int(raw) <= 128:
            length = int(raw)
            break
        status_err("Enter a number between 8 and 128.")

    print()
    status_proc("Processing...")
    time.sleep(0.6)

    show_pool_summary(True, True, True, True)

    password = generate_password(length, True, True, True, True)
    status_ok("Complete!")
    display_password(password)

    input(f"  {C.DIM}Press [Enter] to return to menu...{C.RESET}")

# ─── Toggle Helper ────────────────────────────────────────────────────────────
def toggle_prompt(label):
    while True:
        ans = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Include {C.WHITE}{label}{C.RESET}? {C.DIM}[y/n, default=y]{C.RESET}: {C.BRIGHT_WHITE}").strip().lower()
        print(C.RESET, end="")
        if ans in ("", "y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        status_err("Please enter y or n.")

# ─── Custom Generate ──────────────────────────────────────────────────────────
def custom_generate():
    clr()
    print()
    print(f"  {C.BRIGHT_MAGENTA}╔{'═'*40}╗{C.RESET}")
    print(f"  {C.BRIGHT_MAGENTA}║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}{'  ⚙  CUSTOM GENERATE':^40}{C.RESET}{C.BRIGHT_MAGENTA}║{C.RESET}")
    print(f"  {C.BRIGHT_MAGENTA}╚{'═'*40}╝{C.RESET}")
    print()
    status_info("Configure your password parameters below")
    print()

    # Length
    while True:
        raw = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Password length {C.DIM}[8-128]{C.RESET}: {C.BRIGHT_WHITE}").strip()
        print(C.RESET, end="")
        if raw.isdigit() and 8 <= int(raw) <= 128:
            length = int(raw)
            break
        status_err("Enter a number between 8 and 128.")

    print()
    divider("·", 44, C.DIM)
    status_info("Select character types to include:")
    divider("·", 44, C.DIM)
    print()

    use_upper   = toggle_prompt("uppercase letters  (A-Z)")
    use_lower   = toggle_prompt("lowercase letters  (a-z)")
    use_digits  = toggle_prompt("digits             (0-9)")
    use_symbols = toggle_prompt("special symbols    (!@#$...)")
    print()

    if not any([use_upper, use_lower, use_digits, use_symbols]):
        status_warn("No character types selected! Defaulting to all types.")
        use_upper = use_lower = use_digits = use_symbols = True
        print()

    status_proc("Processing...")
    time.sleep(0.6)

    show_pool_summary(use_upper, use_lower, use_digits, use_symbols)

    password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    if password:
        status_ok("Complete!")
        display_password(password)
    else:
        status_err("Password generation failed. No character pool available.")

    input(f"  {C.DIM}Press [Enter] to return to menu...{C.RESET}")

# ─── Batch Generate ───────────────────────────────────────────────────────────
def batch_generate():
    clr()
    print()
    print(f"  {C.BRIGHT_YELLOW}╔{'═'*40}╗{C.RESET}")
    print(f"  {C.BRIGHT_YELLOW}║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}{'  ◈  BATCH GENERATE':^40}{C.RESET}{C.BRIGHT_YELLOW}║{C.RESET}")
    print(f"  {C.BRIGHT_YELLOW}╚{'═'*40}╝{C.RESET}")
    print()
    status_info("Generate multiple passwords at once")
    print()

    while True:
        raw = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Password length {C.DIM}[8-128]{C.RESET}: {C.BRIGHT_WHITE}").strip()
        print(C.RESET, end="")
        if raw.isdigit() and 8 <= int(raw) <= 128:
            length = int(raw)
            break
        status_err("Enter a number between 8 and 128.")

    while True:
        raw = input(f"  {C.BRIGHT_CYAN}▶{C.RESET}  Number of passwords {C.DIM}[1-20]{C.RESET}: {C.BRIGHT_WHITE}").strip()
        print(C.RESET, end="")
        if raw.isdigit() and 1 <= int(raw) <= 20:
            count = int(raw)
            break
        status_err("Enter a number between 1 and 20.")

    print()
    status_proc("Processing...")
    time.sleep(0.4)

    passwords = [generate_password(length, True, True, True, True) for _ in range(count)]
    status_ok("Complete!")
    print()

    pw_width = length + 4
    inner    = max(pw_width, 44)

    print(f"  {C.BRIGHT_YELLOW}╔{'═' * inner}╗{C.RESET}")
    print(f"  {C.BRIGHT_YELLOW}║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}{f'  Generated {count} Password(s)':^{inner}}{C.RESET}{C.BRIGHT_YELLOW}║{C.RESET}")
    print(f"  {C.BRIGHT_YELLOW}╠{'═' * inner}╣{C.RESET}")

    for idx, pw in enumerate(passwords, 1):
        num_tag  = f" {idx:>2}. "
        row      = ansi_pad(f"{C.DIM}{num_tag}{C.RESET}{C.BRIGHT_WHITE}{pw}{C.RESET}", inner)
        print(f"  {C.BRIGHT_YELLOW}║{C.RESET}{row}{C.BRIGHT_YELLOW}║{C.RESET}")

    print(f"  {C.BRIGHT_YELLOW}╠{'═' * inner}╣{C.RESET}")
    footer = f"  ℹ  {count} passwords generated  •  {length} chars each"
    print(f"  {C.BRIGHT_YELLOW}║{C.RESET}{C.DIM}{footer:<{inner}}{C.RESET}{C.BRIGHT_YELLOW}║{C.RESET}")
    print(f"  {C.BRIGHT_YELLOW}╚{'═' * inner}╝{C.RESET}")
    print()

    input(f"  {C.DIM}Press [Enter] to return to menu...{C.RESET}")

# ─── Exit Screen ─────────────────────────────────────────────────────────────
def exit_screen():
    clr()
    print()
    print()
    art = [
        f"  {C.BRIGHT_CYAN}  ╔══════════════════════════════════════╗{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}{C.BOLD}{C.BRIGHT_WHITE}        Thank you for using PASS GEN       {C.RESET}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}  {C.BRIGHT_GREEN}✓{C.RESET}{C.DIM}  Stay secure. Stay protected.{C.RESET}{'':9}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}  {C.BRIGHT_YELLOW}⚠{C.RESET}{C.DIM}  Use a password manager.{C.RESET}{'':14}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}  {C.BRIGHT_MAGENTA}ℹ{C.RESET}{C.DIM}  Never reuse passwords.{C.RESET}{'':15}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ║{C.RESET}{'':40}{C.BRIGHT_CYAN}║{C.RESET}",
        f"  {C.BRIGHT_CYAN}  ╚══════════════════════════════════════╝{C.RESET}",
    ]
    for line in art:
        print(line)
        time.sleep(0.07)
    print()
    print(f"  {C.DIM}Goodbye!{C.RESET}")
    print()
    time.sleep(0.8)

# ─── Main Loop ────────────────────────────────────────────────────────────────
def main():
    welcome_screen()

    while True:
        choice = get_menu_choice()

        if choice == "1":
            quick_generate()
        elif choice == "2":
            custom_generate()
        elif choice == "3":
            batch_generate()
        elif choice == "4":
            exit_screen()
            sys.exit(0)

if __name__ == "__main__":
    main()
