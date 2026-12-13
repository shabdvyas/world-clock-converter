# World Clock Converter

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Convert a time between world time zones using the standard library's `zoneinfo` — no internet needed.

## Features
- Convert any date/time between IANA time zones (e.g. Asia/Kolkata to America/New_York)
- Convert the current time with `--now`
- Convert to several zones at once
- List common time zones with `--list`

## How to Run
```bash
python3 world_clock_converter.py --now --to America/New_York Europe/London Asia/Tokyo
python3 world_clock_converter.py --time "2026-12-07 15:30" --from Asia/Kolkata --to America/New_York
python3 world_clock_converter.py --list
```

## Example output
```
Source: 2026-12-07 15:30 IST (+0530)
----------------------------------------------------
America/New_York           2026-12-07 05:00 EST (-0500)
Europe/London              2026-12-07 10:00 GMT (+0000)
Asia/Tokyo                 2026-12-07 19:00 JST (+0900)
```

## Author
Shabd Vyas
