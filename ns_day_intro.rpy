# -*- coding: utf-8 -*-

default ns_current_day = 1

init python:
    def ns_day_silence():
        store.ns_active_ambience_cue = "STOP"
        for channel in ("music", "ambience", "sound", "audio", "voice",
                        "nier_crowd", "nier_intro", "nier_menu_video"):
            if renpy.music.channel_defined(channel):
                ns_audio_stop(channel, fadeout=.55)
        store.ns_v611_last_underscore = None

    def ns_day_title(day):
        names = {1: u"ДЕНЬ ПЕРВЫЙ", 2: u"ДЕНЬ ВТОРОЙ",
                 3: u"ДЕНЬ ТРЕТИЙ", 4: u"ДЕНЬ ЧЕТВЁРТЫЙ",
                 5: u"ДЕНЬ ПЯТЫЙ", 6: u"ДЕНЬ ШЕСТОЙ",
                 7: u"ДЕНЬ СЕДЬМОЙ"}
        return names.get(day, u"ДЕНЬ %d" % day)


    def ns_day_glitch_clock(trans, st, at):
        # A brief entrance followed by two isolated signal breaks.
        elapsed = st
        if 1.70 <= st < 1.88:
            elapsed = st - 1.70
        elif 2.75 <= st < 2.90:
            elapsed = st - 2.75
        if renpy.get_renderer_info().get("models", False):
            trans.u_nier_reveal_time = elapsed
        else:
            strength = max(0.0, 1.0 - elapsed / 0.6)
            trans.xoffset = int(((-1) ** int(elapsed * 32)) * 8 * strength)
        return 1.0 / 30.0

transform ns_day_title_signal:
    mesh (renpy.get_renderer_info().get("models", False))
    shader ("nier.text_reveal" if renpy.get_renderer_info().get("models", False) else None)
    function ns_day_glitch_clock

transform ns_day_caption_in:
    alpha 0.0
    yoffset 12
    pause 0.35
    easeout 0.45 alpha 1.0 yoffset 0

screen ns_day_splash(day_number, subtitle="", duration=3.8):
    modal True
    zorder 100
    add Solid("#1b1e19")
    add "mods/Nier sovyonok/ui/signal_grid.png":
        xysize (config.screen_width, config.screen_height)
        alpha 0.45

    # Thin parallel rules recall the staff-line motif of the menu design.
    for ns_rule in range(5):
        add Solid("#d8d2bf"):
            xpos 0.13
            ypos int(config.screen_height * 0.29) + ns_rule * 5
            xsize int(config.screen_width * 0.74)
            ysize 1
            alpha 0.18
        add Solid("#d8d2bf"):
            xpos 0.13
            ypos int(config.screen_height * 0.71) + ns_rule * 5
            xsize int(config.screen_width * 0.74)
            ysize 1
            alpha 0.18

    text ns_day_title(day_number):
        style "nier_ui_text"
        size 95
        kerning 12
        color "#eee7d3"
        align (0.5, 0.44)
        at ns_day_title_signal
    if subtitle:
        text subtitle:
            style "nier_ui_text"
            size 31
            kerning 2
            color "#c7c1ac"
            align (0.5, 0.59)
            at ns_day_caption_in

    timer duration action Return()
    key "dismiss" action NullAction()

# Every new day calls this once, before showing its first scene.
# Examples: call ns_day_intro(1, "Слава человечеству и котлетам")
#           call ns_day_intro(2)
label ns_day_intro(day_number, subtitle=""):
    $ ns_current_day = day_number
    window hide
    hide screen ns_v33_clock
    hide screen ns_day1_clock
    $ ns_day_silence()
    scene black with Dissolve(1.0)
    $ renpy.pause(.25, hard=True)
    play nier_intro ns_ui_start volume 0.5
    call screen ns_day_splash(day_number, subtitle)
    stop nier_intro fadeout 0.25
    scene black
    $ renpy.with_statement(Dissolve(.5), always=True)
    $ renpy.pause(.15, hard=True)
    return
