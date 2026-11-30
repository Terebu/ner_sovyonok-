# -*- coding: utf-8 -*-
# Opt-in regression check in the actual installation and its real launch CWD.
# No changes to normal launch when NS_LAUNCH_SMOKE is unset.
init 9999 python:
    import os as ns_launch_os
    import json as ns_launch_json
    ns_launch_dir = ns_launch_os.environ.get("NS_LAUNCH_SMOKE", "")
    if ns_launch_dir:
        config.label_overrides["splashscreen"] = ("ns_bus_audio_qa" if ns_launch_os.environ.get("NS_BUS_AUDIO_QA") else "ns_rc4_review" if ns_launch_os.environ.get("NS_RC4_REVIEW_QA") else "ns_rc4_qa" if ns_launch_os.environ.get("NS_RC4_QA") else "ns_room_audio_qa" if ns_launch_os.environ.get("NS_ROOM_AUDIO_QA") else "ns_evening_qa" if ns_launch_os.environ.get("NS_EVENING_QA") else "ns_gate_route_qa" if ns_launch_os.environ.get("NS_ROUTE_QA") else "ns_gate_qa" if ns_launch_os.environ.get("NS_GATE_QA") else "ns_transition_qa" if ns_launch_os.environ.get("NS_TRANSITION_QA") else "ns_launch_smoke")
        def ns_launch_error(short, full, traceback_fn):
            with open(ns_launch_dir + "/result.json", "w") as f:
                ns_launch_json.dump({"ok":False,"traceback":full}, f)
            ns_launch_os._exit(3)
        config.exception_handler = ns_launch_error

    def ns_launch_button(screen_name, widget):
        screen = renpy.get_screen(screen_name)
        target = renpy.get_widget(screen_name, widget)
        assert screen is not None and target is not None, (screen_name, widget)
        def contains(displayable):
            return displayable is target or any(contains(child) for child in displayable.visit())
        def find(displayable):
            if isinstance(displayable, renpy.display.behavior.Button) and contains(displayable):
                return displayable
            for child in displayable.visit():
                button = find(child)
                if button is not None:
                    return button
        button = find(screen)
        assert button is not None, widget
        return button

    def ns_launch_press(screen_name, widget):
        button = ns_launch_button(screen_name, widget)
        assert button.clicked is not None, widget
        renpy.display.screen.push_current_screen(renpy.get_screen(screen_name))
        try:
            return renpy.run(button.clicked)
        finally:
            renpy.display.screen.pop_current_screen()

    def ns_launch_state(screen_name, **expected):
        scope = renpy.get_screen(screen_name).scope
        for key, value in expected.items():
            assert scope.get(key) == value, (screen_name, key, scope.get(key), value)

    def ns_launch_capture(name):
        renpy.screenshot(ns_launch_dir + "/" + name + ".png")

    def ns_launch_step(step):
        menu = "nier_sovyonok_main_menu"
        gallery = "ns_background_gallery"
        credits = "ns_v33_credits_screen"
        ost_credits = "ns611_ost_credits_screen"
        if step == 0:
            if renpy.get_screen("ns_studio_card"):
                ns_launch_capture("intro")
            if not renpy.get_screen(menu):
                return
            ns_launch_capture("main_menu")
            store.ns_launch_original_min = min
            store.min = u"Мику"
            ns_launch_press(menu, "nier_gallery_button")
        elif step == 1:
            ns_launch_state(gallery, category="static", picture=0)
            assert set(ns_background_gallery_items) == {"static"}
            ns_launch_capture("static_gallery")
            ns_launch_press(gallery, "gallery_next_page")
        elif step == 2:
            ns_launch_state(gallery, category="static", picture=6)
            ns_launch_press(gallery, "gallery_fullscreen")
        elif step == 3:
            ns_launch_state(gallery, fullscreen=True)
            ns_launch_capture("fullscreen")
            ns_launch_press(gallery, "gallery_restore")
        elif step == 4:
            ns_launch_state(gallery, fullscreen=False, picture=6)
            ns_launch_press(gallery, "gallery_prev_page")
        elif step == 5:
            ns_launch_state(gallery, category="static", picture=0)
            store.ns_launch_original_sprite_fx = persistent.ns_sprite_reduce_fx
            persistent.ns_sprite_reduce_fx = False
            renpy.get_screen("ns_launch_driver").scope["step"] = 12
            ns_launch_press(gallery, "gallery_sprites")
            return
        elif step == 12:
            ns_launch_state(gallery, category="sprites", sprite_character=0)
            ns_launch_capture("sprites_2b")
            ns_launch_press(gallery, "sprite_character_next")
        elif step == 13:
            ns_launch_state(gallery, sprite_character=1, sprite_pose=0, sprite_emotion=0)
            ns_launch_press(gallery, "sprite_pose_next")
        elif step == 14:
            ns_launch_state(gallery, sprite_pose=1)
            ns_launch_press(gallery, "sprite_emotion_next")
        elif step == 15:
            ns_launch_state(gallery, sprite_emotion=1)
            ns_launch_press(gallery, "sprite_wind")
        elif step == 16:
            ns_launch_state(gallery, sprite_calm=True)
            ns_launch_press(gallery, "sprite_zoom")
        elif step == 17:
            ns_launch_state(gallery, sprite_close=True)
            ns_launch_capture("sprites_9s_close")
            ns_launch_press(gallery, "sprite_animation")
        elif step == 18:
            assert persistent.ns_sprite_reduce_fx
            ns_launch_capture("sprites_static")
            persistent.ns_sprite_reduce_fx = ns_launch_original_sprite_fx
            renpy.save_persistent()
            ns_launch_press(gallery, "gallery_scenes")
            renpy.get_screen("ns_launch_driver").scope["step"] = 34
            return
        elif step == 34:
            ns_launch_state(gallery, category="scenes", picture=0)
            assert len(ns_cg_gallery_items) == 17
            assert all(renpy.loadable(f.filename) for _, number in ns_cg_gallery_items for f in NsAnimatedCg(number).visit())
            ns_launch_capture("cg_gallery_a")
        elif step == 35:
            ns_launch_capture("cg_gallery_b")
            ns_launch_press(gallery, "gallery_next_page")
        elif step == 36:
            ns_launch_state(gallery, category="scenes", picture=6)
            ns_launch_press(gallery, "gallery_fullscreen")
        elif step == 37:
            ns_launch_state(gallery, fullscreen=True)
            ns_launch_capture("cg_fullscreen")
            ns_launch_press(gallery, "gallery_restore")
        elif step == 38:
            ns_launch_state(gallery, fullscreen=False, picture=6)
            ns_launch_press(gallery, "gallery_music")
            renpy.get_screen("ns_launch_driver").scope["step"] = 40
            return
        elif step == 40:
            ns_launch_state(gallery, category="music")
            source = ns_launch_button(gallery, "gallery_source_frolic").clicked
            assert isinstance(source, OpenURL) and source.url == "https://archive.org/details/purrplecat-bloom"
            ns_launch_press(gallery, "gallery_track_frolic")
        elif step == 41:
            assert renpy.music.get_playing(channel="music") == ns611_ost_path + "frolic.ogg"
            ns_launch_capture("music_gallery")
            ns_launch_press(gallery, "gallery_close")
        elif step == 42:
            assert renpy.music.get_playing(channel="music") == nier_menu_music
            renpy.get_screen("ns_launch_driver").scope["step"] = 19
            return
        elif step == 19:
            assert renpy.get_screen(gallery) is None
            ns_launch_press(menu, "nier_credits_button")
        elif 20 <= step <= 23:
            page = step - 20
            ns_launch_state(credits, credit_page=page)
            for index, row in enumerate(ns_v33_credits[page*3:(page+1)*3], page*3):
                if row[3]:
                    button = ns_launch_button(credits, "credits_source_%d" % index)
                    assert isinstance(button.clicked, OpenURL) and button.clicked.url == row[3]
            ns_launch_capture("credits_%d" % (page + 1))
            if step < 23:
                ns_launch_press(credits, "credits_next")
            else:
                assert ns_launch_button(credits, "credits_next").clicked is None
                ns_launch_press(credits, "credits_previous")
        elif step == 24:
            ns_launch_state(credits, credit_page=2)
            ns_launch_press(credits, "credits_ost")
        elif 25 <= step <= 29 or step == 39:
            page = 5 if step == 39 else step - 25
            ns_launch_state(ost_credits, ost_page=page)
            if page in (0, 5):
                ns_launch_capture("ost_credits_%d" % (page + 1))
            if page < 5:
                ns_launch_press(ost_credits, "ost_credits_next")
                if page == 4:
                    renpy.get_screen("ns_launch_driver").scope["step"] = 39
                    return
            else:
                assert ns_launch_button(ost_credits, "ost_credits_next").clicked is None
                ns_launch_press(ost_credits, "ost_credits_previous")
                renpy.get_screen("ns_launch_driver").scope["step"] = 30
                return
        elif step == 30:
            ns_launch_state(ost_credits, ost_page=4)
            ns_launch_press(ost_credits, "ost_credits_close")
        elif step == 31:
            assert renpy.get_screen(ost_credits) is None
            ns_launch_press(credits, "credits_close")
        elif step == 32:
            assert renpy.get_screen(credits) is None
            assert renpy.music.get_playing(channel="music") == nier_menu_music
            store.min = store.ns_launch_original_min
            store.ns_launch_first_dialogue_seen = False
            renpy.get_screen("ns_launch_driver").scope["step"] = 33
            return ns_launch_press(menu, "nier_start_button")
        elif step == 33:
            if renpy.get_screen(menu):
                return
            if ns_v611_scene == "V3P00" and (ns_v611_first_bg or not renpy.get_screen("say")):
                return
            assert ns_v611_scene == "V3P00"
            assert renpy.get_screen("say") is not None
            if not ns_launch_first_dialogue_seen:
                store.ns_launch_first_dialogue_seen = True
                return
            ns_launch_capture("story_start")
            renpy.hide_screen("ns_launch_driver")
            renpy.jump("ns_launch_audio_probe")
            return

        renpy.get_screen("ns_launch_driver").scope["step"] = step + 1

init python:
    class NsLaunchStoryHooks(object):
        pass

    def ns_launch_fast_story():
        hooks = NsLaunchStoryHooks
        hooks.background = staticmethod(ns_v611_bg)
        store.ns_launch_prologue_bgs = []

        def capture_background(key, mode, keep_cast=False):
            if store.ns_v611_scene in ("V3P00", "V3P01"):
                store.ns_launch_prologue_bgs.append(key)
            return hooks.background(key, mode, keep_cast=keep_cast)

        store.ns_v611_bg = capture_background
        hooks.say = staticmethod(renpy.exports.say)
        hooks.menu = staticmethod(renpy.exports.menu)
        hooks.transition = staticmethod(renpy.exports.with_statement)
        hooks.public_transition = staticmethod(renpy.with_statement)
        store.ns_launch_story_choices = []
        renpy.exports.say = lambda *args, **kwargs: None
        renpy.exports.with_statement = lambda *args, **kwargs: None
        renpy.with_statement = renpy.exports.with_statement
        renpy.exports.menu = ns_launch_choose_first
        config.label_overrides["ns_day_intro"] = "ns_launch_fast_day"
        config.label_overrides["ns_v611_end"] = "ns_launch_story_reached_end"
        # Complete a native route, starting from the actual first dialogue.
        renpy.jump("ns611_V3P00")

    def ns_launch_choose_first(items, *args, **kwargs):
        caption, value = next((label, value) for label, condition, value in items
                              if value is not None and renpy.python.py_eval(condition))
        store.ns_launch_story_choices.append((store.ns_v611_scene, caption))
        return value

label ns_launch_audio_probe:
    $ ns_v611_bg("ext_square_sunset", "dissolve")
    $ ns_v33_show("b2", "arms_crossed_neutral", "left")
    $ assert ns_revision_positions[ns_v33_cast_map["b2"]] == .5
    $ ns_v611_bg("ext_camp_entrance_day", "dissolve", keep_cast=True)
    $ assert renpy.showing("ns_d1_" + ns_v33_cast_map["b2"])
    $ ns_v33_show("o6", "idle_happy", "right")
    $ assert ns_revision_positions[ns_v33_cast_map["b2"]] == .28
    $ assert ns_revision_positions[ns_v33_cast_map["o6"]] == .72
    $ renpy.pause(.15, hard=True)
    $ ns_launch_capture("smooth_sprite_pair")
    $ ns_v33_hide("o6")
    $ assert not renpy.showing("ns_d1_" + ns_v33_cast_map["o6"])
    $ assert ns_revision_positions[ns_v33_cast_map["b2"]] == .5
    $ ns_v33_hide("b2")
    $ ns_v611_bg("ext_square_sunset", "dissolve")
    $ ns_cg_cutaway(1)
    $ assert renpy.showing("ns611_cg_cutaway")
    $ renpy.pause(.6, hard=True)
    $ ns_launch_capture("cg_story_composite")
    $ ns_cg_cutaway()
    $ assert not renpy.showing("ns611_cg_cutaway") and renpy.showing("ns_d1_bg")
    $ renpy.pause(2.2, hard=True)
    $ assert renpy.music.get_playing(channel="music") == ns611_ost_path + "lullaby.ogg"
    $ assert not renpy.music.get_loop(channel="music")
    $ assert renpy.music.is_playing(channel="ambience")
    $ ns_v611_amb("ns_amb_park_birds")
    $ renpy.pause(1.1, hard=True)
    $ assert renpy.music.get_playing(channel="ambience") == ns_v611_ambience_files["ns_amb_park_birds"]
    $ assert renpy.music.get_playing(channel="music") == ns611_ost_path + "lullaby.ogg"
    $ ns_v611_amb("ns_amb_bus")
    $ renpy.pause(1.1, hard=True)
    $ assert renpy.music.get_playing(channel="ambience") == ns_v611_ambience_files["ns_amb_bus"]
    $ ns_v611_music("STOP", "fadeout 0.2")
    $ renpy.pause(.6, hard=True)
    $ assert not renpy.music.is_playing(channel="music")
    $ ns_v611_scene = "V3P02"
    $ ns_v611_music("a_promise_from_distant_days", "fadein 0.2")
    $ renpy.pause(0.9, hard=True)
    $ assert renpy.music.get_playing(channel="music") == ns611_ost_path + "remembering_all_the_good_times.ogg"
    $ ns_v611_scene = "V3D1B"
    $ ns_v611_music("my_daily_life", "fadein 0.2")
    $ renpy.pause(1.9, hard=True)
    $ assert renpy.music.get_playing(channel="music") == ns611_ost_path + "frolic.ogg"
    $ ns_v611_scene = "V6D5_POP_GARDEN"
    $ ns_v611_music("get_to_know_me_better", "fadein 0.2")
    $ renpy.pause(1.9, hard=True)
    $ assert renpy.music.get_playing(channel="music") == ns611_ost_path + "spring_showers.ogg"
    $ ns_v611_music("STOP", "fadeout 0.2")
    $ renpy.pause(.6, hard=True)
    $ assert not renpy.music.is_playing(channel="music")
    $ ns_v611_amb("ns_amb_park_birds")
    $ ns_v611_music("my_daily_life", "fadein 0.2")
    show screen ns_launch_day_probe
    call ns_day_intro(3, "Проверка перехода")
    hide screen ns_launch_day_probe
    $ assert ns_launch_day_captured
    $ assert not renpy.music.is_playing(channel="nier_intro")
    $ ns_launch_fast_story()

label ns_launch_fast_day(day_number, subtitle=""):
    $ ns_current_day = day_number
    return

label ns_launch_story_reached_end:
    python:
        assert ns_v33_day == 5 and ns_v611_ending.startswith("V6_B2_")
        assert ns_v611_scene == "V6D5_TAG"
        assert ns_launch_prologue_bgs == ["ext_square_sunset", "ext_clubs_day", "ext_camp_entrance_day", "ext_bus_sunset", "int_bus_people_sunset", "int_bus_window_sunset", "int_bus_people_sunset", "int_bus", "ext_bus"], ns_launch_prologue_bgs
        store.ns_v611_bg = NsLaunchStoryHooks.background
        assert len(ns_launch_story_choices) >= 6
        renpy.exports.say = NsLaunchStoryHooks.say
        renpy.exports.menu = NsLaunchStoryHooks.menu
        renpy.exports.with_statement = NsLaunchStoryHooks.transition
        renpy.with_statement = NsLaunchStoryHooks.public_transition
        config.label_overrides.pop("ns_day_intro", None)
        config.label_overrides.pop("ns_v611_end", None)
    hide screen ns_v33_clock
    jump ns_launch_sprite_story

screen ns_launch_driver():
    zorder 2000
    default step = 0
    timer 0.85 repeat True action Function(ns_launch_step, step)
    if step == 33 and renpy.get_screen("nier_sovyonok_main_menu"):
        timer .26 action Function(ns_launch_capture, "menu_fade")


label ns_launch_smoke:
    $ main_menu = False
    $ renpy.context()._main_menu = False
    show screen ns_launch_driver
    call nier_sovyonok_menu
    $ raise AssertionError("The mod entry returned before reaching the story")

label ns_launch_sprite_story:
    window hide
    $ ns_v611_bg("ext_camp_entrance_day", "cut")
    $ renpy.pause(.4, hard=True)
    $ ns_launch_capture("gate_static_a")
    $ renpy.pause(.7, hard=True)
    $ ns_launch_capture("gate_static_b")
    python:
        ns_bg_test_missing = [f for _, f in ns_background_gallery_items["static"] if not renpy.loadable(f)]
        assert not ns_bg_test_missing, ns_bg_test_missing
    python:
        with open(ns_launch_dir + "/result.json", "w") as f:
            ns_launch_json.dump({"ok": True, "cwd": ns_launch_os.getcwd(),
                "searchpath": config.searchpath, "static_gallery_count": len(ns_background_gallery_items["static"]),
                "credits_pages_checked": 4, "ost_credits_pages_checked": 6, "audio_checked": True, "animated_cg_count": len(ns_cg_gallery_items), "story_scene": "V3P00", "story_version": "6.1.3",
                "native_ending": ns_v611_ending, "native_choices": ns_launch_story_choices,
                "min_collision_reproduced": True, "sprite_controls_checked": True,
                "background_package": "original static JPG",
                "missing_originals": ns_bg_test_missing}, f)
    $ renpy.quit()


default ns_launch_day_captured = False

init python:
    def ns_launch_check_day():
        if not renpy.get_screen("ns_day_splash"):
            return
        for channel in ("music", "ambience", "sound", "nier_crowd", "nier_menu_video"):
            assert not renpy.music.is_playing(channel=channel), channel
        ns_launch_capture("day_three_splash")
        store.ns_launch_day_captured = True

screen ns_launch_day_probe():
    zorder 2000
    timer .7 repeat True action Function(ns_launch_check_day)

default ns_transition_frame = 0
default ns_transition_prefix = ""

init python:
    def ns_transition_capture():
        ns_launch_capture("%s_%02d" % (store.ns_transition_prefix, store.ns_transition_frame))
        store.ns_transition_frame += 1

screen ns_transition_recorder():
    zorder 2500
    timer .25 repeat True action Function(ns_transition_capture)

label ns_transition_qa:
    $ nier_enter_interface()
    $ ns_reset_day1()
    $ ns_v33_reset()
    $ ns_v611_first_bg = False
    $ config.skipping = None
    window hide
    $ ns_v611_bg("int_bus_people_day", "dissolve")
    $ renpy.pause(.4, hard=True)
    $ ns_launch_capture("bus_before")
    $ ns_transition_frame = 0
    $ ns_transition_prefix = "blackout"
    show screen ns_transition_recorder
    scene black
    $ ns_transition_begin = __import__("time").time()
    $ renpy.with_statement(Dissolve(2.5), always=True)
    $ ns_transition_duration = __import__("time").time() - ns_transition_begin
    hide screen ns_transition_recorder
    $ assert ns_transition_duration >= 2.3, ns_transition_duration
    $ renpy.pause(.2, hard=True)
    $ ns_launch_capture("black_after")
    $ ns_transition_frame = 0
    $ ns_transition_prefix = "background"
    show screen ns_transition_recorder
    $ ns_v611_bg("ext_square_day", "dissolve")
    hide screen ns_transition_recorder
    $ renpy.pause(.2, hard=True)
    $ ns_launch_capture("square_after")
    $ ns_transition_frame = 0
    $ ns_transition_prefix = "sprite_enter"
    show screen ns_transition_recorder
    $ ns_v33_show("b2", "arms_crossed_neutral", "center")
    hide screen ns_transition_recorder
    $ renpy.pause(.2, hard=True)
    $ ns_launch_capture("sprite_after")
    $ ns_transition_frame = 0
    $ ns_transition_prefix = "sprite_leave"
    show screen ns_transition_recorder
    $ ns_v33_hide("b2")
    hide screen ns_transition_recorder
    $ renpy.pause(.2, hard=True)
    $ ns_launch_capture("empty_after")
    python:
        with open(ns_launch_dir + "/transition_result.json", "w") as ns_transition_file:
            ns_launch_json.dump({"ok": True, "blackout_seconds": ns_transition_duration}, ns_transition_file)
    $ ns_v611_bg("ext_bus", "dissolve")
    $ renpy.pause(.3, hard=True)
    $ ns_launch_capture("arrival_outside")
    $ ns_slots_old_page = persistent._file_page
    $ FilePage("2")()
    show screen nier_slots("save")
    $ renpy.pause(.6, hard=True)
    $ ns_launch_capture("save_slots")
    hide screen nier_slots
    show screen nier_slots("load")
    $ renpy.pause(.6, hard=True)
    $ ns_launch_capture("load_slots")
    hide screen nier_slots
    $ FilePage(ns_slots_old_page)()
    $ renpy.quit()

init python:
    def ns_gate_capture_say(who, what, *args, **kwargs):
        shot = None
        sprite = renpy.showing("ns_d1_twob")
        cg = renpy.showing("ns611_cg_cutaway")
        if what.startswith((u"Сумка сползла с плеча", u"Сумка тут же")):
            assert not sprite and not cg
            shot = "01_empty_gates"
        elif what.startswith((u"А навстречу мне", u"От пустого автобуса")):
            assert cg and not sprite
            shot = "02_cg_entrance"
        elif what.startswith(u"Больше никого?"):
            assert sprite and not cg
            shot = "03_sprite_at_gates"
        if shot:
            renpy.pause(.15, hard=True)
            ns_launch_capture(shot)
            store.ns_gate_shots.append(shot)

label ns_gate_qa:
    $ nier_enter_interface()
    $ ns_reset_day1()
    $ ns_v33_reset()
    $ ns_v611_first_bg = False
    $ config.skipping = None
    $ ns_gate_shots = []
    $ NsLaunchStoryHooks.say = staticmethod(renpy.exports.say)
    $ NsLaunchStoryHooks.menu = staticmethod(renpy.exports.menu)
    $ renpy.exports.say = ns_gate_capture_say
    $ renpy.exports.menu = lambda *args, **kwargs: renpy.jump("ns_gate_qa_end")
    jump ns611_V3P02

label ns_gate_qa_end:
    python:
        renpy.exports.say = NsLaunchStoryHooks.say
        renpy.exports.menu = NsLaunchStoryHooks.menu
        assert ns_gate_shots == ["01_empty_gates", "02_cg_entrance", "03_sprite_at_gates"], ns_gate_shots
        with open(ns_launch_dir + "/gate_result.json", "w") as gate_report:
            ns_launch_json.dump({"ok":True, "shots":ns_gate_shots, "transitions_enabled":True}, gate_report)
    $ renpy.quit()

init python:
    def ns_route_say(who, what, *args, **kwargs):
        expected = None
        sprite = None
        name = None
        if what.startswith(u"Она дождалась, пока я поудобнее"):
            expected, sprite, name = "ext_camp_entrance_day", False, "turns_away"
        elif what.startswith(u"Я шагнул следом"):
            expected, sprite, name = "ext_clubs_day", False, "walking_past_clubs"
        elif what.startswith(u"2B дождалась, пока я поравняюсь"):
            expected, sprite, name = "ext_camp_entrance_day", False, "turns_away"
        elif what.startswith(u"За воротами ноги сами"):
            expected, sprite, name = "ext_clubs_day", False, "clubs"
        elif what.startswith(u"Я машинально свернул следом"):
            expected, sprite, name = "ext_square_day", False, "square"
        elif what.startswith(u"Чем ближе мы подходили"):
            expected, sprite, name = "ext_houses_day", False, "houses"
        elif what.startswith(u"У крыльца знакомого домика 2B"):
            expected, sprite, name = "ext_house_of_mt_day", True, "porch"
        if expected:
            assert store.ns_v33_background == expected, (what, store.ns_v33_background, expected)
            assert bool(renpy.showing("ns_d1_twob")) == sprite, (what, sprite)
            renpy.pause(.15, hard=True)
            ns_launch_capture(store.ns_route_phase + "_" + name)
            store.ns_route_checks.append((store.ns_route_phase, name))

label ns_gate_route_qa:
    $ nier_enter_interface()
    $ ns_reset_day1()
    $ ns_v33_reset()
    $ ns_v611_first_bg = False
    $ config.skipping = None
    $ ns_route_phase = "A"
    $ ns_route_checks = []
    $ NsLaunchStoryHooks.say = staticmethod(renpy.exports.say)
    $ renpy.exports.say = ns_route_say
    $ config.label_overrides["ns611_V3P05"] = "ns_gate_route_end"
    jump ns611_V3P03A

label ns_gate_route_end:
    if ns_route_phase == "A":
        $ ns_route_phase = "B"
        jump ns611_V3P03B
    python:
        renpy.exports.say = NsLaunchStoryHooks.say
        config.label_overrides.pop("ns611_V3P05", None)
        for phase in ("A", "B"):
            for checkpoint in ("turns_away", "clubs", "square", "houses", "porch"):
                assert (phase, checkpoint) in ns_route_checks, (phase, checkpoint)
        with open(ns_launch_dir + "/route_result.json", "w") as route_report:
            ns_launch_json.dump({"ok":True, "branches":["A","B"], "transitions_enabled":True,
                                "checkpoints":ns_route_checks}, route_report)
    $ renpy.quit()

init python:
    def ns_evening_say(who, what, *args, **kwargs):
        expected = None
        if what.startswith(u"В салоне было душно"):
            expected = "int_bus_people_sunset"
        elif what.startswith(u"За окном густели сумерки"):
            expected = "int_bus_window_sunset"
        elif what.startswith(u"Разгладил помятый край"):
            expected = "int_bus_people_sunset"
        if expected:
            assert store.ns_v33_background == expected, (what, store.ns_v33_background)
            renpy.pause(.15, hard=True)
            ns_launch_capture("prologue_" + expected)
            store.ns_evening_seen.add(expected)

label ns_evening_qa:
    $ ns_evening_seen = set()
    $ NsLaunchStoryHooks.say = staticmethod(renpy.exports.say)
    $ renpy.exports.say = ns_evening_say
    $ config.label_overrides["ns611_V3P01"] = "ns_evening_qa_end"
    jump ns_v611_start

label ns_evening_qa_end:
    $ renpy.exports.say = NsLaunchStoryHooks.say
    $ config.label_overrides.pop("ns611_V3P01", None)
    $ assert ns_evening_seen == set(("int_bus_people_sunset", "int_bus_window_sunset"))
    window hide
    python:
        for key in sorted(ns_evening_background_files):
            assert renpy.loadable(ns_evening_background_files[key]), key
            ns_v611_bg(key, "dissolve")
            renpy.pause(.15, hard=True)
            ns_launch_capture(key)
        with open(ns_launch_dir + "/evening_result.json", "w") as evening_report:
            ns_launch_json.dump({"ok":True,"rendered":sorted(ns_evening_background_files),
                                "prologue_shots":sorted(ns_evening_seen)}, evening_report)
    $ renpy.quit()

label ns_room_audio_qa:
    $ nier_enter_interface()
    $ ns_reset_day1()
    $ ns_v33_reset()
    $ ns_v611_first_bg = False
    window hide
    python:
        ns_room_mixer_before = dict(_preferences.volumes)
        ns_room_results = []
        for key, expected in (("int_house_of_un_day", .08), ("int_library_day", .08),
                              ("int_aidpost_day", .08), ("int_bus", .08),
                              ("int_library_sunset", .08), ("ext_square_day", 1.0),
                              ("int_cabin_sunset", .08), ("ext_camp_entrance_day", 1.0)):
            ns_v611_bg(key, "dissolve")
            ns_v611_amb("ns_amb_park_birds")
            renpy.pause(.8, hard=True)
            for channel in ("ambience", "nier_crowd"):
                actual = renpy.audio.audio.get_channel(channel).get_context().secondary_volume
                assert abs(actual - expected) < .001, (key, channel, actual)
            ns_room_results.append((key, expected))
        assert dict(_preferences.volumes) == ns_room_mixer_before
        with open(ns_launch_dir + "/room_audio_result.json", "w") as room_report:
            ns_launch_json.dump({"ok":True, "checks":ns_room_results, "mixer_preferences_preserved":True}, room_report)
    $ renpy.quit()

init python:
    def ns_rc4_choose(items, *args, **kwargs):
        options = [(label,value) for label,condition,value in items
                   if value is not None and renpy.python.py_eval(condition)]
        plan = store.ns_rc4_plans[store.ns_rc4_run]["choices"]
        index = plan[store.ns_rc4_choice]
        store.ns_rc4_choice += 1
        return options[index][1]

    def ns_rc4_end_check():
        if renpy.get_screen("ns_rc4_continued_card"):
            if not store.ns_rc4_card_seen:
                for channel in ("music", "ambience", "sound", "nier_crowd"):
                    assert not renpy.music.is_playing(channel=channel), channel
                ns_launch_capture("to_be_continued")
                store.ns_rc4_card_seen = True
        elif store.ns_rc4_card_seen and renpy.get_screen("nier_sovyonok_main_menu"):
            ns_launch_capture("returned_to_menu")
            with open(ns_launch_dir + "/rc4_result.json", "w") as rc4_report:
                ns_launch_json.dump({"ok":True, "completed_routes":store.ns_rc4_run,
                                    "source":"Day 01 RC4", "continued_card_checked":True,
                                    "day_two_excluded":not renpy.has_label("ns611_V5D2FIND")}, rc4_report)
            renpy.quit()

screen ns_rc4_end_driver():
    zorder 3000
    timer .6 repeat True action Function(ns_rc4_end_check)

label ns_rc4_qa:
    python:
        import json
        ns_rc4_plans = json.load(renpy.file("mods/Nier sovyonok/tests/rc4_choice_paths.json"))
        ns_rc4_run = 0
        ns_rc4_choice = 0
        ns_rc4_card_seen = False
        NsLaunchStoryHooks.say = staticmethod(renpy.exports.say)
        NsLaunchStoryHooks.menu = staticmethod(renpy.exports.menu)
        NsLaunchStoryHooks.transition = staticmethod(renpy.with_statement)
        renpy.exports.say = lambda *args, **kwargs: None
        renpy.exports.menu = ns_rc4_choose
        renpy.exports.with_statement = lambda *args, **kwargs: None
        renpy.with_statement = renpy.exports.with_statement
        config.label_overrides["ns_day_intro"] = "ns_launch_fast_day"
        config.label_overrides["ns_rc4_continued"] = "ns_rc4_qa_route_end"
    jump ns_v611_start

label ns_rc4_qa_route_end:
    python:
        plan = ns_rc4_plans[ns_rc4_run]
        assert ns_rc4_choice == len(plan["choices"]), (ns_rc4_run, ns_rc4_choice, plan["choices"])
        for key,value in plan["state"].items():
            assert getattr(store,key) == value, (ns_rc4_run,key,getattr(store,key),value)
        ns_rc4_run += 1
        ns_rc4_choice = 0
    if ns_rc4_run < len(ns_rc4_plans):
        jump ns_v611_start
    python:
        renpy.exports.say = NsLaunchStoryHooks.say
        renpy.exports.menu = NsLaunchStoryHooks.menu
        renpy.exports.with_statement = NsLaunchStoryHooks.transition
        renpy.with_statement = NsLaunchStoryHooks.transition
        config.label_overrides.pop("ns_day_intro", None)
        config.label_overrides.pop("ns_rc4_continued", None)
        config.skipping = None
    show screen ns_rc4_end_driver
    jump ns_rc4_continued

init python:
    def ns_rc4_review_tick():
        if renpy.get_screen("ns_rc4_continued_card"):
            ns_launch_capture("continued_frame_%02d" % store.ns_rc4_review_frames)
            store.ns_rc4_review_frames += 1
        elif store.ns_rc4_review_frames and renpy.get_screen("nier_sovyonok_main_menu"):
            assert store.ns_rc4_review_frames >= 5
            ns_launch_capture("final_menu")
            with open(ns_launch_dir + "/rc4_review_result.json", "w") as review:
                ns_launch_json.dump({"ok":True,"gate_sequence":store.ns_gate_shots,
                                    "continued_frames":store.ns_rc4_review_frames},review)
            renpy.quit()

screen ns_rc4_review_driver():
    zorder 3000
    timer .75 repeat True action Function(ns_rc4_review_tick)

label ns_rc4_review:
    $ config.label_overrides["ns_gate_qa_end"] = "ns_rc4_review_gate_end"
    jump ns_gate_qa

label ns_rc4_review_gate_end:
    $ renpy.exports.say = NsLaunchStoryHooks.say
    $ renpy.exports.menu = NsLaunchStoryHooks.menu
    $ config.label_overrides.pop("ns_gate_qa_end", None)
    $ assert ns_gate_shots == ["01_empty_gates", "02_cg_entrance", "03_sprite_at_gates"], ns_gate_shots
    $ ns_rc4_review_frames = 0
    show screen ns_rc4_review_driver
    jump ns_rc4_continued

label ns_bus_audio_qa:
    $ nier_enter_interface()
    $ ns_reset_day1()
    $ ns_v33_reset()
    $ ns_v611_first_bg = False
    window hide
    $ ns_v611_bg("ext_bus_sunset", "dissolve")
    $ ns_v611_amb("ns_amb_departure")
    $ renpy.pause(1.2, hard=True)
    $ assert renpy.music.get_playing(channel="ambience") == ns_bus_nature
    $ assert renpy.music.get_playing(channel="nier_crowd") == ns_pioneer_chatter
    $ assert renpy.audio.audio.get_channel("ambience").get_context().secondary_volume == 1.0
    $ ns_v611_bg("int_bus_people_sunset", "dissolve")
    $ ns_v611_amb("ns_amb_bus")
    $ renpy.pause(1.2, hard=True)
    $ assert renpy.music.get_playing(channel="ambience") == ns_bus_nature
    $ assert renpy.music.get_playing(channel="nier_crowd") == ns_pioneer_chatter
    $ assert renpy.audio.audio.get_channel("ambience").get_context().secondary_volume == .08
    $ ns_day_silence()
    $ renpy.pause(.8, hard=True)
    $ assert not renpy.music.is_playing(channel="ambience")
    $ assert not renpy.music.is_playing(channel="nier_crowd")
    $ ns_v611_bg("int_bus", "dissolve")
    $ ns_v611_amb("ns_amb_bus")
    $ renpy.pause(1.2, hard=True)
    $ assert renpy.music.get_playing(channel="ambience") == ns_bus_nature
    $ assert not renpy.music.is_playing(channel="nier_crowd")
    python:
        with open(ns_launch_dir + "/bus_audio_result.json", "w") as report:
            ns_launch_json.dump({"ok":True,"outside_nature_and_crowd":True,
                                "inside_nature_and_crowd":True,"empty_bus_nature":True,
                                "inside_volume":.08,"splash_silence":True},report)
    $ renpy.quit()
