# -*- coding: utf-8 -*-
"""Run the NieR: Совёнок mod self-test against the installed game.

    python run_selftest.py            # from any directory

Starts the real game with NS_SELFTEST=1 (a dummy audio device, no sound).
tests/ns_selftest.rpy then checks text style and assets, plays the prologue and
all 32 route combinations of day 1 under fast-skip, and renders the mod's
screens. The report is printed; the exit status is non-zero on any failure.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GAME_ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
OUT = os.path.join(HERE, "last_report.json")
MAX_MUSIC_STARTS_PER_DAY = 4   # prologue adds two of its own


def main():
    python = os.path.join(GAME_ROOT, "lib", "windows-x86_64", "python.exe")
    script = os.path.join(GAME_ROOT, "Everlasting Summer.py")
    if os.path.exists(OUT):
        os.remove(OUT)
    env = dict(os.environ, NS_SELFTEST="1", NS_SELFTEST_OUT=OUT,
               SDL_AUDIODRIVER="dummy", RENPY_SKIP_SPLASHSCREEN="")
    try:
        subprocess.run([python, script, GAME_ROOT], cwd=GAME_ROOT, env=env, timeout=1500)
    except subprocess.TimeoutExpired:
        print("FAIL: game did not finish (probably a Ren'Py traceback screen). See traceback.txt")
        return 2
    if not os.path.exists(OUT):
        print("FAIL: no report written. See", os.path.join(GAME_ROOT, "traceback.txt"))
        return 2

    with open(OUT, encoding="utf-8") as fh:
        report = json.load(fh)
    if "crash" in report:
        print("FAIL: the game crashed while playing %s:" % report.get("route"))
        print(report["crash"])
        return 1
    failures = []
    failures += ["internal: " + e for e in report["errors"]]
    static = report["static"] or {"say_nodes": 0, "problems": []}
    failures += ["text: " + p for p in static["problems"]]
    failures += ["asset: " + p for p in (report["assets"] or [])]
    for route in report["routes"]:
        tag = "%s %s" % (route["label"], route["picks"])
        if route["error"]:
            failures.append("route %s crashed:\n%s" % (tag, route["error"]))
        elif not (route["reached_end"] and route["finished"]):
            failures.append("route %s did not reach the end of day 1" % tag)
        elif route["lunch"] is None or route["work"] is None:
            failures.append("route %s left lunch/work unset" % tag)
        limit = MAX_MUSIC_STARTS_PER_DAY + (2 if route["label"] == "ns_prologue" else 0)
        if len(route["music_starts"]) > limit:
            failures.append("route %s starts music %d times" % (tag, len(route["music_starts"])))
    for name, err in report["screens"]:
        if err:
            failures.append("screen %s: %s" % (name, err))

    print("dialogue boxes checked: %d" % static["say_nodes"])
    print("routes played: %d" % len(report["routes"]))
    starts = [len(r["music_starts"]) for r in report["routes"] if r["label"] == "ns_scene_1"]
    if starts:
        print("music starts per day-1 route: min %d, max %d" % (min(starts), max(starts)))
    print("screens rendered: %d" % len(report["screens"]))
    if failures:
        print("\nFAILED (%d):" % len(failures))
        for f in failures:
            print(" -", f)
        return 1
    print("\nALL TESTS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
