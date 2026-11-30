# -*- coding: utf-8 -*-
default ns_v611_last_underscore = None

define ns_v611_machine = Character(u"Машина", screen="say")
define ns_v611_voice = Character(u"Голос", screen="say")
define ns_v611_door_voice = Character(u"Голос за дверью", screen="say")

init python:
    def ns_v611_cg_transition():
        return Dissolve(.75)

    def ns_v611_bg(key, mode, keep_cast=False):
        location = ns_v611_backgrounds[key]
        keep_cast = keep_cast and not store.ns_v33_cg
        ns_room_ambience(location)
        store.ns_v33_background = location
        store.ns_v33_cg = None
        operations = [] if keep_cast else [("hide", person) for person in store.ns_d1_cast]
        operations.append(("bg", "v611_" + location, keep_cast))
        transition = None if store.ns_v611_first_bg else Dissolve(.75)
        ns_revision_stage(operations, transition)

    def ns_v611_reveal_opening():
        if store.ns_v611_first_bg:
            renpy.with_statement(Dissolve(.76), always=True)
            store.ns_v611_first_bg = False

    def ns_v611_amb(cue, volume=1.0, fadein=.9, fadeout=None, loop=True,
                    restart=False, crowd_volume=None):
        fadeout = (.45 if cue == "STOP" else .85) if fadeout is None else fadeout
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if crowd_volume is not None:
            crowd_volume = _ns_audio_number(crowd_volume, "crowd_volume", 1.0)
        if cue == "STOP":
            ns_audio_stop("ambience", fadeout)
            ns_audio_stop("nier_crowd", fadeout)
            return
        nature_cue = "ns_amb_bus" if cue == "ns_amb_departure" else cue
        path, gain = _ns_audio_resolve(nature_cue, ns_v611_ambience_files, ns_v611_amb_gains)
        store.ns_active_ambience_cue = cue
        if cue == "ns_amb_departure":
            crowd = volume if crowd_volume is None else crowd_volume
            _ns_audio_play(cue, ns_pioneer_chatter, "nier_crowd", ns_v611_amb_gains[cue],
                           crowd, fadein, fadeout, loop, restart)
        elif cue != "ns_amb_bus" or store.ns_v33_background not in ("int_bus_people_day", "int_bus_people_sunset", "int_bus_window_sunset"):
            ns_audio_stop("nier_crowd", fadeout)
        elif crowd_volume is not None:
            ns_audio_volume("nier_crowd", crowd_volume, fadein)
        _ns_audio_play(nature_cue, path, "ambience", gain, volume, fadein, fadeout, loop, restart)

    def ns_v611_music(cue, direction=None, volume=1.0, fadein=None,
                      fadeout=None, loop=False, restart=False):
        if not isinstance(cue, ns_audio_string):
            raise ValueError("Music cue must be a library key or a game-relative file path")
        legacy_kind = None
        legacy_time = None
        if direction is not None:
            if not isinstance(direction, ns_audio_string):
                raise ValueError("Use direction='fadein 2' or keyword arguments")
            parts = direction.split()
            if len(parts) != 2 or parts[0] not in ("fadein", "fadeout"):
                raise ValueError("direction must be 'fadein N' or 'fadeout N'")
            legacy_kind, legacy_time = parts[0], _ns_audio_number(parts[1], "direction time")
        if fadein is None:
            fadein = legacy_time if legacy_kind == "fadein" else .6
        if fadeout is None:
            fadeout = legacy_time if legacy_kind == "fadeout" else (.6 if cue == "STOP" else .45 if cue.startswith("dev_") else 1.5)
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if cue == "STOP":
            ns_audio_stop("music", fadeout)
            return
        track = ns611_ost_scenes.get(store.ns_v611_scene, {}).get(cue, ns611_ost_defaults.get(cue))
        if track is None:
            path, gain = _ns_audio_resolve(cue, {}, {})
            track = path
        else:
            path = ns611_ost_path + track + ".ogg"
            path, gain = _ns_audio_resolve(path, {}, {path: ns_v611_music_gains[track]})
        previous = store.ns_audio_channels.get("music", {})
        if (not cue.startswith("dev_") and not restart and not loop
                and previous.get("loop", False) is False
                and store.ns_v611_last_underscore in (track, path)
                and renpy.music.get_playing(channel="music") is None):
            ns_audio_volume("music", volume, fadein)
            return
        _ns_audio_play(cue, path, "music", gain, volume, fadein, fadeout, loop, restart)
        store.ns_v611_last_underscore = None if cue.startswith("dev_") else path

    def ns_v611_sfx(cue, volume=1.0, fadein=0, fadeout=0, loop=False, restart=True):
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if cue == "STOP":
            ns_audio_stop("sound", fadeout)
            return
        path, gain = _ns_audio_resolve(cue, ns_v611_sfx_files, ns_v611_sfx_gains)
        _ns_audio_play(cue, path, "sound", gain, volume, fadein, fadeout, loop, restart)

    def ns_v611_cg(cue, mode):
        transition = ns_v611_cg_transition()
        if cue == "OFF":
            store.ns_v33_cg = None
            if store.ns_v33_background:
                ns_revision_stage([("bg", "v611_" + store.ns_v33_background)], transition)
            return
        store.ns_v33_cg = cue
        renpy.scene()
        cg = ns_v611_cg_files.get(cue)
        renpy.show("black")
        if cg:
            renpy.show("ns611_cg", what=renpy.easy.displayable(cg))
        if transition is not None:
            renpy.with_statement(transition, always=True)

screen ns_v611_end_screen():
    modal True
    add Solid("#1b1e19")
    vbox:
        align (.5, .48)
        spacing 24
        text "Лето продолжалось.":
            style "nier_ui_text"
            color "#eee7d3"
            size 48
            xalign .5
        textbutton "В меню":
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action Return()
            xalign .5

label ns_v611_end:
    $ ns_v33_finished = True
    window hide
    hide screen ns_v33_clock
    stop ambience fadeout 0.9
    stop sound fadeout 0.5
    stop nier_crowd fadeout 0.5
    scene black with Dissolve(0.8)
    call screen ns_v611_end_screen
    stop music fadeout 0.8
    jump nier_sovyonok_menu

label ns_v611_invalid_exit:
    $ renpy.error("Missing transition in v6.1.1 scene: " + ns_v611_scene)
