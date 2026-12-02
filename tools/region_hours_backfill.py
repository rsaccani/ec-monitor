#!/usr/bin/env python3
"""Load daily_region_hours for days before the table existed (2 December 2026).

    python3 tools/region_hours_backfill.py [--apply] [--replace] FILE...

Each FILE holds one day's rows as written by `nightly.py --dry-run --region-hours-dump FILE --day D`,
tab-separated: day, kind, attribution, country, region, seconds. The dry runs can be made anywhere
the raw recording is (they were made on a copy of it, with the code of ec-monitor 6f4f20a, the same
the nightly runs), so the host's CPU is spared; only the loading runs here, from the checkout.

Without --apply it checks the files and prints, per day, the rows and the hours per kind, and writes
nothing. With --apply each day is written in one transaction. A day that already has rows (written by
the nightly itself) is skipped, unless --replace, which deletes and rewrites it.
"""
import argparse
import collections
import datetime
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

import nightly                      # noqa: E402

KINDS = {"free_flight", "glider", "powered", "helicopter"}
ATTRIBUTIONS = {"position", "launch"}


def read(path):
    """The rows of one file, checked; every row must carry the same day."""
    rows, days = [], set()
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            parts = line.rstrip("\n").split("\t")
            if len(parts) != 6:
                raise SystemExit(f"{path}:{n}: {len(parts)} fields, 6 expected")
            day, kind, how, cc, region, sec = parts
            datetime.date.fromisoformat(day)
            if kind not in KINDS or how not in ATTRIBUTIONS or len(cc) > 2 or len(region) > 64:
                raise SystemExit(f"{path}:{n}: unexpected row {parts!r}")
            rows.append((day, kind, how, cc, region, int(sec)))
            days.add(day)
    if len(days) != 1:
        raise SystemExit(f"{path}: {len(days)} days in one file, 1 expected")
    return days.pop(), rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--apply", action="store_true", help="write to the database")
    ap.add_argument("--replace", action="store_true", help="rewrite days that already have rows")
    args = ap.parse_args()
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".env"))
    days = {}
    for path in args.files:
        day, rows = read(path)
        if day in days:
            raise SystemExit(f"{path}: day {day} given twice")
        days[day] = rows
    conn = nightly.connect_db() if args.apply else None
    try:
        for day in sorted(days):
            rows = days[day]
            tot = collections.defaultdict(float)
            for r in rows:
                if r[2] == "position":
                    tot[r[1]] += r[5] / 3600
            summary = ", ".join(f"{k} {v:.1f} h" for k, v in sorted(tot.items()))
            if not conn:
                print(f"{day}: {len(rows)} rows, {summary}")
                continue
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM daily_region_hours WHERE day = %s", (day,))
                have = cur.fetchone()[0]
            if have and not args.replace:
                print(f"{day}: {have} rows already there, skipped")
                continue
            conn.begin()
            try:
                with conn.cursor() as cur:
                    cur.execute("DELETE FROM daily_region_hours WHERE day = %s", (day,))
                    cur.executemany("INSERT INTO daily_region_hours (day, kind, attribution, country, region, seconds) "
                                    "VALUES (%s, %s, %s, %s, %s, %s)", rows)
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            print(f"{day}: {len(rows)} rows written{' (replaced ' + str(have) + ')' if have else ''}, {summary}")
    finally:
        if conn:
            conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
