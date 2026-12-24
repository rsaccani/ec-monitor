#!/usr/bin/env python3
"""Fill the position-aware turn prediction for the days before it went live.

Written on 2026-12-24. The predictor `derived_pos_g*` (METHOD.md, "When packets
are lost") is scored by the live service from its deploy on. This script scores
it on the recording, through the same sources.py, for the days before.

  replay <out.json> <files...>        one JSON of monthly_prediction rows, all
                                      the emulated-loss predictors, no address
  check <in.json...>                  medians and counts, to compare with the
                                      figures the service published
  apply <in.json...>                  adds the derived_pos_g* rows to the
                                      database in one transaction, once

Give replay whole days. For the day of the deploy set EC_REPLAY_UNTIL to the
Unix time at which the new code went live: what the live service has already
scored must not be added again. Days can be replayed in parallel and on any
machine holding the recording.
"""
import collections
import json
import os
import re
import subprocess
import sys

import ec_replay_airborne as base
import ec_replay_versions as versions

sys.path.insert(0, base.CHECKOUT)            # sources.py imports its neighbours
SOURCES = os.path.join(base.CHECKOUT, "sources.py")
MARKER = os.path.expanduser("~/ec-raw/backfill-turn-positions.done")
NEW = "derived_pos_g"
LOSS = re.compile(r"_g\d+$")


def replay(out, paths):
    mod = versions.load("svc", SOURCES)
    tr = mod.SourceTracker(lambda line: None, lambda: None, lambda s: False)
    wanted = "|".join([base.FEED_BREAK] + [">" + s + "," for s in sorted(mod.TURN_RATE_SOURCES)])
    n, prune, t = 0, None, 0.0
    until = float(os.getenv("EC_REPLAY_UNTIL", "inf"))
    for path in sorted(paths):
        cat = subprocess.Popen(["zstd", "-dcf", path], stdout=subprocess.PIPE)
        pick = subprocess.Popen(["grep", "-aE", wanted], stdin=cat.stdout, stdout=subprocess.PIPE,
                                encoding="utf-8", errors="replace")
        cat.stdout.close()
        for line in pick.stdout:
            stamp, _, raw = line.rstrip("\n").partition(" ")
            try:
                t = float(stamp)
            except ValueError:
                continue
            if t >= until:
                break
            base.clock[0] = t
            prune = prune or t + 900
            if t >= prune:
                tr.prune_sessions()
                prune = t + 900
            if raw == base.FEED_BREAK:
                base.feed_break(tr, t)
            else:
                tr.handle(raw)
            n += 1
        pick.stdout.close()
        if cat.wait() != 0 and t < until:
            sys.exit("cannot read " + path)
    rows = [[list(k), v] for k, v in tr.prediction.items() if LOSS.search(k[-1])]
    with open(out, "w") as f:
        json.dump({"files": sorted(os.path.basename(p) for p in paths), "lines": n, "rows": rows}, f)


def merged(names):
    seen, total = set(), collections.defaultdict(lambda: None)
    for name in names:
        with open(name) as f:
            d = json.load(f)
        twice = seen & set(d["files"])
        if twice:
            sys.exit("replayed twice: " + ", ".join(sorted(twice)))
        seen |= set(d["files"])
        for k, v in d["rows"]:
            old = total[tuple(k)]
            total[tuple(k)] = v if old is None else [a + b for a, b in zip(old, v)]
    return seen, total


def median(row, edges):
    half, acc = row[-2] / 2, 0
    for i, edge in enumerate(edges):
        if row[i] and acc + row[i] >= half:
            low = edges[i - 1] if i else 0
            return low + (edge - low) * (half - acc) / row[i]
        acc += row[i]
    return float("inf")


def check(names):
    mod = versions.load("svc", SOURCES)
    seen, total = merged(names)
    print("%d hourly files, %s to %s" % (len(seen), min(seen)[:11], max(seen)[:11]))
    agg = {}
    for (month, _, cat, horizon, circling, name), v in total.items():
        if horizon == 10 and circling:
            for kind in (base.TYPE.get(cat, "other"), "all"):
                for m in (month, "all months"):
                    a = agg.setdefault((m, kind, name), [0.0] * len(v))
                    agg[m, kind, name] = [x + y for x, y in zip(a, v)]
    print("median error 10 s ahead while circling, metres (predictions)")
    for m, kind in sorted({k[:2] for k in agg}):
        for g in mod.LOSS_GAPS:
            got = [agg.get((m, kind, p + "_g%d" % g)) for p in ("derived", "derived_pos", "transmitted")]
            if all(got):
                print("%-11s %-12s %2d s  courses %5.1f  with positions %5.1f  sent %5.1f  (%d)" % (
                    m, kind, g, *(median(v, mod.ERROR_BINS) for v in got), got[2][-2]))


def apply(names):
    import dotenv
    import pymysql
    if os.path.exists(MARKER):
        sys.exit("already applied: " + MARKER)
    mod = versions.load("svc", SOURCES)
    seen, total = merged(names)
    rows = [k + tuple(v) for k, v in sorted(total.items()) if k[-1].startswith(NEW)]
    env = dotenv.dotenv_values(os.path.join(base.CHECKOUT, ".env"))
    conn = pymysql.connect(host="127.0.0.1", port=3306, user=env["DB_USER"], password=env["DB_PASSWORD"],
                           database="ads_l", autocommit=False)
    try:
        with conn.cursor() as cur:
            cur.executemany(mod.PREDICTION_SQL, rows)
        with open(MARKER, "x") as f:
            f.write("\n".join(sorted(seen)) + "\n")
        conn.commit()
    except BaseException:
        conn.rollback()
        raise
    finally:
        conn.close()
    print("added %d rows from %d hourly files" % (len(rows), len(seen)))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("replay", "check", "apply"):
        sys.exit(__doc__)
    if sys.argv[1] == "replay":
        replay(sys.argv[2], sys.argv[3:])
    else:
        {"check": check, "apply": apply}[sys.argv[1]](sys.argv[2:])
