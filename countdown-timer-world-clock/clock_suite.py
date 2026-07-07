"""
Three little time utilities behind one menu: a countdown that ticks down to
zero, a stopwatch you start and stop by hand, and a world clock showing the
current hour across a handful of cities.

The time zones come from the standard-library `zoneinfo` (Python 3.9+), so
nothing extra needs installing.
"""
import time
from datetime import datetime
from zoneinfo import ZoneInfo

CITIES = {
    "New York": "America/New_York",
    "London": "Europe/London",
    "Mumbai": "Asia/Kolkata",
    "Tokyo": "Asia/Tokyo",
    "Sydney": "Australia/Sydney",
    "Dubai": "Asia/Dubai",
}


def countdown(seconds):
    """Count down from N seconds, updating on one line."""
    while seconds >= 0:
        mins, secs = divmod(seconds, 60)
        hours, mins = divmod(mins, 60)
        print(f"\r⏳ {hours:02d}:{mins:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\n🔔 Time's up!")


def stopwatch():
    """Simple stopwatch — press Enter to stop."""
    input("Press Enter to start the stopwatch...")
    start = time.time()
    input("Running... press Enter to stop.")
    elapsed = time.time() - start
    print(f"⏱️  Elapsed: {elapsed:.2f} seconds")


def world_clock():
    """Show the current time in major cities around the world."""
    print(f"\n🌍 World Clock — local time: {datetime.now().strftime('%H:%M:%S')}\n")
    for city, tz in CITIES.items():
        now = datetime.now(ZoneInfo(tz))
        print(f"  {city:<10} {now.strftime('%H:%M:%S  %a %d %b')}")


if __name__ == "__main__":
    while True:
        print("\n1) Countdown  2) Stopwatch  3) World Clock  4) Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            countdown(int(input("Seconds to count down: ")))
        elif choice == "2":
            stopwatch()
        elif choice == "3":
            world_clock()
        elif choice == "4":
            break
