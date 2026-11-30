# -*- coding: utf-8 -*-
# Self-test for the NieR: Совёнок mod. Inert in normal play: everything below is
# switched on only when the NS_SELFTEST environment variable is set.
# Run it with tests/run_selftest.py (see the file for details).

init -900 python:
    import os as _ns_os
    NS_SELFTEST = bool(_ns_os.environ.get("NS_SELFTEST"))
    if NS_SELFTEST:
        # Start in the test instead of the base game's splash/menu.
        config.label_overrides["splashscreen"] = "ns_selftest"
        # Skip the timed splash and the "end of day" screen; both are UI only.
        config.label_overrides["ns_day_intro"] = "ns_selftest_intro"
        config.label_overrides["ns_d1_s14"] = "ns_selftest_day_end"
        config.has_autosave = False
        config.autosave_on_quit = False
        config.autosave_on_choice = False
        config.skip_delay = 1

        def ns_test_crash(short, full, traceback_fn):
            # Never sit on Ren'Py's traceback screen: record it and stop.
            import io as _io, json as _json
            with _io.open(_ns_os.environ.get("NS_SELFTEST_OUT", "ns_selftest_report.json"), "w",
                          encoding="utf-8") as fh:
                fh.write(_json.dumps({"crash": full, "route": getattr(store, "ns_test_current", "?")},
                                     ensure_ascii=False))
            _ns_os._exit(3)
        config.exception_handler = ns_test_crash

label ns_selftest_intro(day_number, subtitle=""):
    $ ns_current_day = day_number
    return

label ns_selftest_day_end:
    $ ns_test_reached_end = True
    return

default ns_test_reached_end = False

init python:
    import json, re, io

    NS_MOD_DIR = "mods/Nier sovyonok/"

    def ns_test_static():
        """Text-style and asset checks that do not need a playthrough."""
        problems = []
        sayn = 0
        boxes = []
        for node in renpy.game.script.namemap.values():
            if not isinstance(node, renpy.ast.Say):
                continue
            fn = (node.filename or "").replace("\\", "/")
            if "Nier sovyonok" not in fn or "/tests/" in fn:
                continue
            sayn += 1
            what = node.what
            where = "%s:%d" % (fn.split("/")[-1], node.linenumber)
            boxes.append(what)
            if len(what) > 160:
                problems.append("%s box too long (%d chars)" % (where, len(what)))
            if what[:1].islower():
                problems.append("%s box starts lowercase (dialogue tag leftover?): %s" % (where, what[:50]))
            if what.count("  ") or what != what.strip():
                problems.append("%s odd whitespace" % where)
            # Several full sentences with a question/exclamation in the middle
            # are a sign of two thoughts in one box.
            inner = re.findall(r"[!?]\s+[А-ЯЁA-Z0-9«]", what)
            if len(inner) > 1 and len(what) > 90:
                problems.append("%s several thoughts in one box: %s" % (where, what[:60]))
            if what.rstrip().endswith(","):
                problems.append("%s box ends with a comma: %s" % (where, what[-40:]))
        # Dialogue tags as separate lines
        tag = re.compile(r"^(сказал|сказала|произнёс|произнесла|ответил|ответила|спросил|спросила|"
                         r"добавил|добавила|воскликнул|воскликнула|окликнул|окликнула|буркнула|"
                         r"поправила|сообщила|сообщил|представился|представилась)\b")
        for b in boxes:
            if tag.match(b):
                problems.append("dialogue tag box: " + b[:50])
        return sayn, problems

    def ns_test_assets():
        problems = []
        # Sprites and backgrounds
        for person, (folder, prefix, pose) in ns_d1_sprite_sets.items():
            moods = set(ns_d1_emotion_names[person].values()) | set(["neutral"])
            for mood in moods:
                path = NS_MOD_DIR + "sp/{0}/{1}/{2}_{1}_{3}.png".format(folder, pose, prefix, mood)
                if not renpy.loadable(path):
                    problems.append("missing sprite " + path)
        for key, name in ns_d1_bg_files.items():
            if not renpy.loadable("images/bg/%s.jpg" % name):
                problems.append("missing background " + name)
        # Music / ambience named in the scripts
        text = renpy.file(NS_MOD_DIR + "ns_day1.rpy").read().decode("utf-8")
        for m in re.finditer(r'ns_d1_audio\((None|"[^"]*"),\s*(None|"[^"]*")\)', text):
            for kind, val in (("sound/music/", m.group(1)), ("sound/", m.group(2))):
                if val != "None":
                    path = kind + val.strip('"') + ".ogg"
                    if not renpy.loadable(path):
                        problems.append("missing audio " + path)
        for path in ("sound/ambiences/ext_road_evening.ogg", "sound/sfx/bus_idle.ogg",
                     "sound/sfx/bus_out.ogg", "sound/sfx/bus_loop.ogg",
                     "sound/sfx/radio_squelch_1.ogg", "sound/music/a_promise_from_distant_days.ogg",
                     "sound/music/farewell_to_the_past.ogg",
                     nier_menu_music,
                     NS_MOD_DIR + "mm_filess/menu_background.webm",
                     NS_MOD_DIR + "audio/ui/hover.ogg", NS_MOD_DIR + "audio/ui/click.ogg",
                     NS_MOD_DIR + "audio/ui/confirm.ogg", NS_MOD_DIR + "audio/ui/start.ogg"):
            if not renpy.loadable(path):
                problems.append("missing file " + path)
        return problems

    ns_test_music_log = []
    ns_test_menu_script = []

    def ns_test_menu(items):
        choices = [v for _l, v in items if v is not None]
        index = ns_test_menu_script.pop(0) if ns_test_menu_script else 0
        value = choices[min(index, len(choices) - 1)]
        return getattr(value, "value", value)

    def ns_test_route(label, picks):
        """Play `label` to the end of the day with scripted menu choices."""
        store.ns_test_current = "%s %s" % (label, list(picks))
        del ns_test_music_log[:]
        ns_test_menu_script[:] = list(picks)
        store.ns_test_reached_end = False
        error = None
        try:
            renpy.call_in_new_context(label)
        except Exception as exc:  # report, do not hang on the traceback screen
            import traceback
            error = traceback.format_exc()[-1500:]
        res = dict(label=label, picks=list(picks), error=error,
                   reached_end=bool(store.ns_test_reached_end),
                   finished=bool(store.ns_d1_finished),
                   lunch=store.lunch_d1, work=store.work_d1,
                   first=store.first_visit_d1,
                   music_starts=list(ns_test_music_log),
                   music_left_playing=renpy.music.get_playing("music"))
        return res

    def ns_test_screen(name, *args):
        try:
            renpy.show_screen(name, *args)
            renpy.pause(0.4, hard=True)
            renpy.hide_screen(name)
            return None
        except Exception:
            import traceback
            return name + ": " + traceback.format_exc()[-800:]

label ns_selftest:
    python:
        report = dict(static=None, assets=None, routes=[], screens=[], errors=[])
        out_path = _ns_os.environ.get("NS_SELFTEST_OUT", "ns_selftest_report.json")
        try:
            n, probs = ns_test_static()
            report["static"] = dict(say_nodes=n, problems=probs)
            report["assets"] = ns_test_assets()

            # Playthrough: skip every line, answer menus from the script.
            _preferences.skip_unseen = True
            config.skipping = "fast"
            real_menu = store.menu
            store.menu = ns_test_menu
            orig_play = renpy.music.play

            def ns_rec_play(filenames, channel="music", *a, **k):
                if channel == "music":
                    f = filenames if isinstance(filenames, basestring) else filenames[0]
                    ns_test_music_log.append(f)
                return orig_play(filenames, channel, *a, **k)
            renpy.music.play = ns_rec_play

            # The prologue chains into day 1 (route 0/0).
            report["routes"].append(ns_test_route("ns_prologue", [0, 0]))
            # All 32 route combinations of day 1.
            for walk in range(4):
                for lunch in range(6):
                    if lunch == 5:
                        for twin in range(3):
                            report["routes"].append(ns_test_route("ns_scene_1", [walk, lunch, twin]))
                    else:
                        report["routes"].append(ns_test_route("ns_scene_1", [walk, lunch]))
            renpy.music.play = orig_play
            store.menu = real_menu
            config.skipping = None
            renpy.music.stop(channel="music", fadeout=0)

            # Screens render without an exception.
            for scr, args in (("nier_sovyonok_main_menu", ()), ("ns_day_splash", (1, "Тест", 0.3)),
                              ("ns_day1_clock", ()), ("ns_prologue_complete", ()),
                              ("ns_day1_complete", ()), ("nier_pause", ())):
                err = ns_test_screen(scr, *args)
                report["screens"].append([scr, err])
        except Exception:
            import traceback
            report["errors"].append(traceback.format_exc()[-2000:])
        with io.open(out_path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(report, ensure_ascii=False, indent=1))
    $ renpy.quit()
    return
