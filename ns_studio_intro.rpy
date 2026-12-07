# -*- coding: utf-8 -*-
default ns_studio_intro_seen = False

screen ns_studio_card():
    modal True
    zorder 100
    add Solid("#171a16")
    add "mods/Nier sovyonok/ui/signal_grid.webp":
        xysize (config.screen_width, config.screen_height)
        alpha 0.35
    add Solid("#d8d2bf"):
        xpos 0.15
        ypos 0.34
        xsize int(config.screen_width * 0.70)
        ysize 1
        alpha 0.35
    add Solid("#d8d2bf"):
        xpos 0.15
        ypos 0.66
        xsize int(config.screen_width * 0.70)
        ysize 1
        alpha 0.35
    vbox:
        align (0.5, 0.5)
        spacing 25
        text "A Studio Named After Me":
            style "nier_ui_text"
            color "#eee7d3"
            size 61
            kerning 4
            xalign 0.5
            at ns_day_title_signal
        text "Presents":
            style "nier_ui_text"
            color "#c7c1ac"
            size 34
            kerning 10
            xalign 0.5
            at ns_day_title_signal
    timer 3.5 action Return()
    key "dismiss" action Return()

label ns_studio_intro:
    window hide
    stop music fadeout 0.4
    stop ambience fadeout 0.4
    stop nier_crowd fadeout 0.4
    scene black
    $ renpy.with_statement(Dissolve(0.3), always=True)
    play nier_intro ns_ui_start volume 0.5
    call screen ns_studio_card
    $ ns_studio_intro_seen = True
    scene black
    $ renpy.with_statement(Dissolve(0.35), always=True)
    return
