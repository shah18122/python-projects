"""
A focus tool that blocks time-sink websites by pointing them at 127.0.0.1 in
your machine's hosts file, so the browser can never reach them. Everything it
adds is wrapped between marker lines, which makes unblocking a clean removal.

Because it edits a protected system file, it must run with elevated rights:
  macOS/Linux:  sudo python website_blocker.py block
  Windows:      launch the terminal as Administrator

Commands:
  python website_blocker.py block     # start blocking the listed sites
  python website_blocker.py unblock   # lift the block again
"""
import platform
import sys

SITES = ["facebook.com", "instagram.com", "twitter.com", "reddit.com", "tiktok.com"]
REDIRECT = "127.0.0.1"
MARKER = "# --- website-blocker ---"

HOSTS_PATH = (r"C:\Windows\System32\drivers\etc\hosts"
              if platform.system() == "Windows" else "/etc/hosts")


def block():
    with open(HOSTS_PATH, "r+") as hosts:
        content = hosts.read()
        if MARKER in content:
            print("Sites are already blocked.")
            return
        hosts.write(f"\n{MARKER}\n")
        for site in SITES:
            hosts.write(f"{REDIRECT} {site}\n{REDIRECT} www.{site}\n")
        hosts.write(f"{MARKER}\n")
    print(f"🔒 Blocked {len(SITES)} sites. Stay focused!")


def unblock():
    with open(HOSTS_PATH) as hosts:
        lines = hosts.readlines()

    output, inside_block = [], False
    for line in lines:
        if line.strip() == MARKER:
            inside_block = not inside_block
            continue
        if not inside_block:
            output.append(line)

    with open(HOSTS_PATH, "w") as hosts:
        hosts.writelines(output)
    print("🔓 Sites unblocked.")


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else input("block or unblock? ").strip()
    try:
        block() if action == "block" else unblock()
    except PermissionError:
        sys.exit("Permission denied — run with sudo (macOS/Linux) or as Administrator (Windows).")
