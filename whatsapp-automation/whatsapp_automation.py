"""
Sends a WhatsApp message either right now or at a time you pick. Under the hood
pywhatkit drives WhatsApp Web in your browser, so you need to be signed in there
first (scan the QR code once and it remembers you).

Install:  pip install pywhatkit
"""
import sys

try:
    import pywhatkit
except ImportError:
    sys.exit("Install pywhatkit first:  pip install pywhatkit")


def send_now(phone, message):
    """Send a message ~15 seconds from now (time needed to load WhatsApp Web)."""
    print("Opening WhatsApp Web... keep the browser tab focused.")
    pywhatkit.sendwhatmsg_instantly(phone, message, wait_time=15, tab_close=True)
    print("✅ Message sent.")


def schedule(phone, message, hour, minute):
    """Schedule a message for a specific 24-hour time today."""
    print(f"Scheduled for {hour:02d}:{minute:02d}. Keep this running and stay logged in.")
    pywhatkit.sendwhatmsg(phone, message, hour, minute, wait_time=20, tab_close=True)
    print("✅ Message sent.")


if __name__ == "__main__":
    phone = input("Recipient number with country code (e.g. +14155552671): ").strip()
    message = input("Message: ").strip()
    when = input("Send (n)ow or (s)chedule? [n]: ").strip().lower()

    if when == "s":
        hour = int(input("Hour (24h): "))
        minute = int(input("Minute: "))
        schedule(phone, message, hour, minute)
    else:
        send_now(phone, message)
