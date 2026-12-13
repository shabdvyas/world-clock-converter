#!/usr/bin/env python3
"""World Clock Converter - convert a time between world time zones.

Uses only the Python standard library (zoneinfo, available in Python 3.9+).
Run with no arguments for an interactive prompt, or pass arguments:

    python3 world_clock_converter.py --time "2026-12-07 15:30" --from Asia/Kolkata --to America/New_York Europe/London
    python3 world_clock_converter.py --now --to America/New_York Asia/Tokyo
    python3 world_clock_converter.py --list
"""

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo, available_timezones

COMMON_ZONES = [
    "Asia/Kolkata", "Asia/Dubai", "Asia/Singapore", "Asia/Tokyo",
    "Australia/Sydney", "Europe/London", "Europe/Paris", "Europe/Berlin",
    "America/New_York", "America/Chicago", "America/Denver",
    "America/Los_Angeles", "Pacific/Auckland", "UTC",
]


def parse_time(text, tz):
    """Parse 'YYYY-MM-DD HH:MM' (or 'HH:MM' for today) in the given zone."""
    text = text.strip()
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%H:%M"):
        try:
            dt = datetime.strptime(text, fmt)
            if fmt == "%H:%M":
                today = datetime.now(tz).date()
                dt = dt.replace(year=today.year, month=today.month, day=today.day)
            return dt.replace(tzinfo=tz)
        except ValueError:
            continue
    raise ValueError("Use 'YYYY-MM-DD HH:MM' or 'HH:MM'.")


def convert(dt, targets):
    """Return a list of (zone name, converted datetime) pairs."""
    return [(name, dt.astimezone(ZoneInfo(name))) for name in targets]


def show(dt, targets):
    print(f"\nSource: {dt.strftime('%Y-%m-%d %H:%M %Z (%z)')}")
    print("-" * 52)
    for name, converted in convert(dt, targets):
        print(f"{name:<28} {converted.strftime('%Y-%m-%d %H:%M %Z (%z)')}")
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Convert a time between world time zones.")
    parser.add_argument("--time", help="Time to convert, 'YYYY-MM-DD HH:MM' (default: now)")
    parser.add_argument("--from", dest="from_zone", default="Asia/Kolkata",
                        help="Source time zone (default: Asia/Kolkata)")
    parser.add_argument("--to", nargs="+", default=["UTC", "Europe/London", "America/New_York"],
                        help="Target time zone(s)")
    parser.add_argument("--now", action="store_true", help="Convert the current time")
    parser.add_argument("--list", action="store_true", help="List common time zones and exit")
    args = parser.parse_args(argv)

    if args.list:
        print("Common time zones:")
        for zone in COMMON_ZONES:
            print(f"  {zone}")
        return 0

    try:
        source_zone = ZoneInfo(args.from_zone)
        targets = [ZoneInfo(z) for z in args.to]
    except Exception as exc:
        print(f"Error: unknown time zone - {exc}")
        return 1

    try:
        if args.now or not args.time:
            dt = datetime.now(source_zone)
        else:
            dt = parse_time(args.time, source_zone)
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1

    show(dt, args.to)
    return 0


if __name__ == "__main__":
    sys.exit(main())
