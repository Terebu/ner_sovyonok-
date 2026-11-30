# -*- coding: utf-8 -*-
default ns_v33_track = None
default ns_v33_choice = ""
default ns_v33_routes_seen = []

init python:
    ns_v33_cast_map = {"b2":"twob", "n9":"nines", "a2":"a2", "o6":"sixo",
                      "o21":"twentyone", "dev":"devola", "pop":"popola", "white":"white"}
    for ns33_bg in ns_v33_assets["backgrounds_original"]:
        renpy.image("ns_d1_bg v33_" + ns33_bg, "images/bg/" + ns33_bg + ".jpg")
    for ns33_key, ns33_info in ns_v33_assets["sprites"].items():
        ns33_person, ns33_expression = ns33_key.split(" ", 1)
        ns33_path = "mods/Nier sovyonok/sp/" + ns33_info["archive_entry"]
        renpy.image("ns_d1_" + ns_v33_cast_map[ns33_person] + " v33_" + ns33_expression,
                    im.Scale(ns33_path, 945, 1680))

    def ns_v33_reset():
        for variable in ns_v33_variables:
            setattr(store, variable, "none")
        store.ns_v33_day = 0
        store.ns_v33_finished = False
        store.ns_v33_cg = None
        store.ns_v33_background = None
        store.ns_v33_track = None
        store.ns_v33_choice = ""
        renpy.music.stop(channel="nier_crowd")

    def ns_v33_scene_music(ident):
        data = ns_v33_meta[ident]
        day = data["day"]
        chapter = data["chapter"]
        # A small recurring OST: location changes do not restart the same cue.
        track = "lullaby" if day == 0 or chapter >= 4 else "gentle_breeze" if day == 1 or chapter == 1 else "going_with_the_flow"
        ns_v33_play_track(track)

    def ns_v33_play_track(track):
        if track != store.ns_v33_track:
            store.ns_v33_track = track
            if track:
                renpy.music.play(ns611_ost_path + track + ".ogg",
                                 channel="music", fadeout=1.0, fadein=1.5, relative_volume=0.32)
            else:
                renpy.music.stop(channel="music", fadeout=0.5)

    def ns_v33_music_cue(cue):
        # The PDF contains cue timing, not the referenced WAV/MIDI recordings.
        # Stock instrumental is explicitly a first-build replacement, no vocals.
        if cue == "STOP":
            ns_v33_play_track(None)
        else:
            ns_v33_play_track("going_with_the_flow")

    def ns_v33_bg(bg):
        ns_room_ambience(bg)
        store.ns_v33_background = bg
        operations = [("hide", p) for p in list(store.ns_d1_cast)]
        operations.append(("bg", "v33_" + bg))
        ns_revision_stage(operations)
        store.ns_v33_cg = None
        if bg == "int_bus":
            renpy.music.play(ns_bus_nature, channel="ambience", fadeout=0.5, fadein=0.7, relative_volume=ns_bus_exterior_gain)
        else:
            if bg.startswith("int_dining"):
                ambience = "dining_hall_full"
            elif bg.startswith("int_library"):
                ambience = "library_day"
            elif bg.startswith("int_"):
                ambience = "int_cabin_night" if "night" in bg else "int_cabin_day"
            elif "night" in bg:
                ambience = "camp_center_night"
            elif "sunset" in bg:
                ambience = "camp_center_evening"
            elif "beach" in bg or "boathouse" in bg:
                ambience = "lake_shore_day"
            else:
                ambience = "day_countryside_ambience"
            # Preserve the stock cue, unlike the legacy scene music helper.
            path = "sound/ambiences/" + ambience + ".ogg"
            if renpy.music.get_playing("ambience") != path:
                renpy.music.play(path, channel="ambience", fadeout=0.5, fadein=0.7, relative_volume=0.22)
        if store.ns_v33_scene in ("V3P00",):
            renpy.music.play(ns_pioneer_chatter, channel="nier_crowd", fadein=1.0, relative_volume=0.12, if_changed=True)
        else:
            renpy.music.stop(channel="nier_crowd", fadeout=0.8)
        if "library" in bg and store.ns_v33_scene in ("V3L2", "V3D1L2"):
            ns_v33_effect("page_turn")

    def ns_v33_show(person, mood, position):
        person = ns_v33_cast_map[person]
        x = {"left":0.25, "right":0.75, "center":0.5}[position]
        if store.ns_v33_cg:
            if person not in store.ns_d1_cast:
                store.ns_d1_cast = list(store.ns_d1_cast) + [person]
            store.ns_revision_moods = dict(store.ns_revision_moods, **{person: "v33_" + mood})
            store.ns_revision_positions = dict(store.ns_revision_positions, **{person: x})
        else:
            ns_revision_stage([("show", person, "v33_" + mood, x)])

    def ns_v33_hide(person):
        person = ns_v33_cast_map[person]
        if store.ns_v33_cg:
            store.ns_d1_cast = [p for p in store.ns_d1_cast if p != person]
        else:
            ns_revision_stage([("hide", person)])

    def ns_v33_show_cg(cg):
        if cg == "OFF":
            store.ns_v33_cg = None
            if store.ns_v33_background:
                ns_revision_stage([("bg", "v33_" + store.ns_v33_background)])
        else:
            store.ns_v33_cg = cg
            renpy.scene()
            renpy.show("black")
            renpy.with_statement(Dissolve(0.3))
            if cg in ("cg_2b_cards", "cg_6o_cards"):
                ns_v33_effect("cards")
            elif cg == "cg_21o_book_repair":
                ns_v33_effect("page_turn")

    def ns_v33_effect(name):
        renpy.music.play("mods/Nier sovyonok/audio/stock/" + name + ".ogg", channel="sound", relative_volume=0.30)

screen ns_v33_clock():
    zorder 5
    text ("ДЕНЬ %d" % ns_v33_day):
        xpos 0.035
        ypos 0.025
        size 20
        color "#eee7d3"
        outlines [(1, "#1b1e19", 0, 0)]

screen ns_v33_finished_screen():
    modal True
    add Solid("#1b1e19")
    vbox:
        align (0.5, 0.48)
        spacing 24
        text "Лето продолжалось.":
            style "nier_ui_text"
            color "#eee7d3"
            size 48
            xalign 0.5
        text "Пролог и три дня · версия 3.3":
            style "nier_ui_text"
            color "#c7c1ac"
            size 24
            xalign 0.5
        textbutton "В меню":
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action Return()
            xalign 0.5

label ns_v33_complete:
    $ ns_v33_finished = True
    window hide
    hide screen ns_v33_clock
    stop music fadeout 1.5
    stop ambience fadeout 1.5
    stop sound fadeout 0.5
    stop nier_crowd fadeout 0.5
    scene black with Dissolve(0.8)
    call screen ns_v33_finished_screen
    jump nier_sovyonok_menu

label ns_v33_missing_transition:
    $ renpy.error("Unfinished transition in scenario scene: " + ns_v33_scene)
