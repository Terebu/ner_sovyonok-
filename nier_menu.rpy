# -*- coding: utf-8 -*-

init 10 python:
    mods["nier_sovyonok_menu"] = u"NieR: Совёнок"
    renpy.music.register_channel("nier_menu_video", mixer="sfx", loop=True,
        stop_on_mute=False, movie=True)

# Авторская тема главного меню. Сохранять при обновлениях OST.
define nier_menu_music = "mods/Nier sovyonok/mm_filess/The_Unremembered_Hours.ogg"
define nier_menu_movie = "mods/Nier sovyonok/mm_filess/menu_background.webm"
default persistent.ns_menu_motion = True
image nier_menu_background_static = im.Scale("mods/Nier sovyonok/mm_filess/menu_background_static.webp", config.screen_width, config.screen_height)

init python:
    def ns_set_menu_motion(enabled):
        persistent.ns_menu_motion = enabled
        if not enabled:
            renpy.music.stop(channel="nier_menu_video")
        renpy.save_persistent()

transform ns_menu_no_glitch:
    xoffset 0

# Separate movie channel: muting the video never mutes the menu music.
image nier_menu_background = Movie(play=nier_menu_movie,
    channel="nier_menu_video", loop=True,
    size=(config.screen_width, config.screen_height))

transform nier_menu_glitch:
    xoffset 0
    pause 3.1
    xoffset -4
    pause 0.045
    xoffset 5
    pause 0.035
    xoffset -2
    pause 0.05
    xoffset 0
    pause 0.08
    xoffset 3
    pause 0.04
    xoffset 0
    repeat

transform nier_menu_chromatic(direction=1, active=False):
    alpha 0.0
    pause (0.15 if active else 3.1)
    alpha 0.8
    xoffset (7 * direction)
    yoffset -1
    pause 0.045
    xoffset (-5 * direction)
    yoffset 1
    pause 0.035
    alpha 0.0
    pause 0.12
    alpha 0.6
    xoffset (3 * direction)
    pause 0.04
    alpha 0.0
    repeat

transform ns_v611_menu_fade:
    alpha 0.0
    ease 0.54 alpha 1.0

screen nier_sovyonok_main_menu():
    modal True
    default nier_button_hover = False
    default nier_social_hover = ""
    default nier_starting = False
    use nier_signal_background
    add Solid("#070b101c")

    button:
        id "nier_start_button"
        xalign 0.5
        yalign 0.87
        xsize int(config.screen_width * 0.40)
        ysize int(config.screen_height * 0.080)
        background Solid("#d8d2bfed")
        hover_background Solid("#292c29f2")
        padding (0, 0)
        hover_sound ns_ui_hover
        activate_sound ns_ui_confirm
        hovered SetScreenVariable("nier_button_hover", True)
        unhovered SetScreenVariable("nier_button_hover", False)
        sensitive not nier_starting
        action [SetScreenVariable("nier_starting", True), Function(renpy.music.stop, channel="music", fadeout=0.62)]
        mouse "nier_link"
        at (nier_menu_glitch if persistent.ns_menu_motion else ns_menu_no_glitch)

        fixed:
            # Inset hairline frame and side markers echo the game's UI.
            $ nier_ink = "#e9e2ce" if nier_button_hover else "#45483f"
            add Solid(nier_ink):
                xpos 7
                ypos 7
                xsize int(config.screen_width * 0.40) - 14
                ysize 1
            add Solid(nier_ink):
                xpos 7
                yalign 1.0
                yoffset -7
                xsize int(config.screen_width * 0.40) - 14
                ysize 1
            add Solid(nier_ink):
                xpos 7
                ypos 7
                xsize 1
                ysize int(config.screen_height * 0.080) - 14
            add Solid(nier_ink):
                xalign 1.0
                xoffset -7
                ypos 7
                xsize 1
                ysize int(config.screen_height * 0.080) - 14
            add Solid(nier_ink):
                xpos 0.065
                yalign 0.5
                xysize (10, 10)
                rotate 45
            add Solid(nier_ink):
                xalign 0.935
                yalign 0.5
                xysize (10, 10)
                rotate 45
            if persistent.ns_menu_motion:
                text "Начать путешествие":
                    align (0.5, 0.5)
                    size int(config.screen_height * 0.031)
                    kerning 2
                    color "#60e6ec"
                    at nier_menu_chromatic(-1, nier_button_hover)
                text "Начать путешествие":
                    align (0.5, 0.5)
                    size int(config.screen_height * 0.031)
                    kerning 2
                    color "#ec6584"
                    at nier_menu_chromatic(1, nier_button_hover)
            text "Начать путешествие":
                align (0.5, 0.5)
                size int(config.screen_height * 0.031)
                kerning 2
                color nier_ink

    textbutton "Фоны":
        id "nier_gallery_button"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        text_size 24
        xalign 0.5
        yalign 0.955
        padding (42, 10)
        sensitive not nier_starting
        action Show("ns_background_gallery")

    textbutton "Графика":
        id "nier_graphics_button"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        text_size 24
        xalign 0.72
        yalign 0.955
        padding (32, 10)
        sensitive not nier_starting
        action Show("nier_graphics")

    textbutton "Credits":
        id "nier_credits_button"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        text_size 24
        xalign 0.96
        yalign 0.955
        padding (32, 10)
        sensitive not nier_starting
        action Show("ns_v33_credits_screen")

    # ASNAM social links. External sites open only on an explicit press.
    hbox:
        xpos int(config.screen_width * 0.035)
        yalign 0.955
        spacing int(config.screen_height * 0.012)

        for social_id, social_idle, social_hover, social_url, social_alt in (
            ("nier_telegram_button", "mods/Nier sovyonok/ui/social_telegram_idle.png", "mods/Nier sovyonok/ui/social_telegram.png", "https://t.me/falling_into_silence", "Telegram ASNAM"),
            ("nier_github_button", "mods/Nier sovyonok/ui/social_github_idle.png", "mods/Nier sovyonok/ui/social_github.png", "https://github.com/Terebu/ner_sovyonok-", "GitHub NieR: Совёнок")):

            button:
                id social_id
                style "nier_ui_button"
                xysize (max(48, int(config.screen_height * 0.072)), max(48, int(config.screen_height * 0.072)))
                padding (0, 0)
                sensitive not nier_starting
                alt social_alt
                hovered SetScreenVariable("nier_social_hover", social_id)
                unhovered SetScreenVariable("nier_social_hover", "")
                action OpenURL(social_url)
                mouse "nier_link"

                add (social_hover if nier_social_hover == social_id else social_idle):
                    align (0.5, 0.5)
                    xysize (int(config.screen_height * 0.043), int(config.screen_height * 0.043))

    if nier_starting:
        add Solid("#000") at ns_v611_menu_fade
        timer 0.62 action Return("start")
        key "game_menu" action NullAction()
    else:
        key "game_menu" action Return("exit")

label nier_sovyonok_menu:
    $ nier_enter_interface()
    window hide
    stop ambience fadeout 0.5
    stop sound
    if not ns_studio_intro_seen:
        call ns_studio_intro
    $ renpy.music.set_volume(0.0, channel="nier_menu_video")
    $ ns_set_volume("music", 1.0, delay=0)
    play music nier_menu_music fadein 1.5 volume ns_edition_menu_gain
    call screen nier_sovyonok_main_menu
    stop music fadeout 1.0
    $ renpy.music.stop(channel="nier_menu_video")
    if _return == "start":
        jump nier_sovyonok_first
    $ nier_leave_interface()
    return

# Stable entry point retained for existing saves and the menu action.
label nier_sovyonok_first:
    jump ns_v611_start
