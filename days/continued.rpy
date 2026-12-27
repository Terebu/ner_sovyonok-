# -*- coding: utf-8 -*-
init python:
    def ns_continued_glitch_clock(trans, st, at):
        phase = st % .53
        trans.xoffset = (int(st * 24) % 5) - 2
        if renpy.get_renderer_info().get("models", False):
            trans.u_nier_reveal_time = .23 + phase * .65
        return 1.0 / 30.0

transform ns_continued_title_signal:
    mesh (renpy.get_renderer_info().get("models", False))
    shader ("nier.text_reveal" if renpy.get_renderer_info().get("models", False) else None)
    function ns_continued_glitch_clock

screen ns_rc4_continued_card():
    modal True
    zorder 100
    add Solid("#1b1e19")
    add "mods/Nier sovyonok/ui/signal_grid.webp":
        xysize (config.screen_width, config.screen_height)
        alpha .45
    for line_y in (.29, .71):
        add Solid("#d8d2bf"):
            xpos .13
            ypos line_y
            xsize int(config.screen_width * .74)
            ysize 1
            alpha .35
    text "TO BE CONTINUED":
        style "nier_ui_text"
        size 88
        kerning 9
        color "#eee7d3"
        align (.5, .45)
        at ns_continued_title_signal
    text ("ПЯТЫЙ ДЕНЬ ЗАВЕРШЁН" if ns_current_day == 5 else ("ТРЕТИЙ ДЕНЬ ЗАВЕРШЁН" if ns_v611_scene.startswith("D3-") else "ПЕРВЫЙ ДЕНЬ ЗАВЕРШЁН")):
        id "continued_day_caption"
        style "nier_ui_text"
        size 28
        kerning 3
        color "#c7c1ac"
        align (.5, .59)
        at ns_day_caption_in
    timer 5.0 action Return()
    key "dismiss" action NullAction()

label ns611_V3C2M:
    jump ns_rc4_continued

label ns_rc4_continued:
    $ ns_v33_finished = True
    window hide
    hide screen ns_v33_clock
    hide screen ns_day1_clock
    $ ns_day_silence()
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    play nier_intro ns_ui_start volume .5
    call screen ns_rc4_continued_card
    stop nier_intro fadeout .3
    scene black
    $ renpy.with_statement(Dissolve(.6), always=True)
    jump nier_sovyonok_menu
