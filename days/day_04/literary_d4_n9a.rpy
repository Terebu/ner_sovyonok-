# -*- coding: utf-8 -*-
label ns_lit_d4_n9a:
    $ save_name = "D4-N9A · 9S: сборка в мастерской"
    $ ns_v611_scene = "D4-N9A"
    $ ns_d1_scene_name = "9S: сборка в мастерской"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 21314: BG дорожка возле клубов, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_clubs_day', 'ext_clubs_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_clubs_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_clubs_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21314: AMB пение птиц, шелест листвы, звуки работы в мастерской
    $ ns_play_ambience('ambience_int_clubs_day')
    # DOCX 21314: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 21315
    "Чем ближе я подходил к клубам, тем отчётливее доносилось металлическое постукивание."
    # DOCX 3.0: абзац 21316
    "У открытой двери технического кружка я остановился и заглянул внутрь."
    # DOCX 3.0: абзац 21317
    "Девятка стоял за верстаком, склонившись над разобранным радиоприёмником."
    # DOCX 3.0: абзац 21317
    "Рукава рубашки были закатаны, а возле локтя лежал раскрытый блокнот."
    # DOCX 3.0: абзац 21318
    "Он примерил к скобе металлическую планку."
    # DOCX 3.0: абзац 21318
    "Планка качнулась, и Девятка придержал её пальцем, чтобы не стучала о столешницу."
    # DOCX 3.0: абзац 21319
    ns_semyon "Не помешаю?"
    # DOCX 3.0: абзац 21320
    "Девятка поднял голову."
    # DOCX 21321: SHOW 9S
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(.5)
    if renpy.showing('ns_d1_twob'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twob as ns_d1_twob at Transform(xpos=(.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twob as ns_d1_twob at ns_middle((.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_nines'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_nines as ns_d1_nines at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_nines as ns_d1_nines at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_a2'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_a2 as ns_d1_a2 at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_a2 as ns_d1_a2 at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_sixo'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_sixo as ns_d1_sixo at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_sixo as ns_d1_sixo at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_twentyone'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twentyone as ns_d1_twentyone at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twentyone as ns_d1_twentyone at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_white'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_white as ns_d1_white at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_white as ns_d1_white at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_devola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_devola as ns_d1_devola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_devola as ns_d1_devola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_popola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_popola as ns_d1_popola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_popola as ns_d1_popola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 21322
    ns_nines "О, Семён!"
    # DOCX 3.0: абзац 21322
    ns_nines "Заходи."
    # DOCX 21323: BG интерьер технического клуба, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_clubs_male_day', 'int_clubs_male_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_clubs_male_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_clubs_male_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 21324
    "Я шагнул в мастерскую и придвинул табурет к свободному краю верстака."
    # DOCX 3.0: абзац 21325
    "Перед Девяткой лежал потёртый корпус старого советского приёмника «ВЭФ»."
    # DOCX 3.0: абзац 21325
    "Задняя крышка была аккуратно снята, а часть внутренних деталей уже разложена ровным рядом на деревянном столе."
    # DOCX 3.0: абзац 21326
    "Немного в стороне стоял знакомый чехол с прибором."
    # DOCX 3.0: абзац 21327
    ns_semyon "Что, решил восстановить советскую радиопромышленность в отдельно взятом пионерлагере?"
    # DOCX 3.0: абзац 21328
    ns_nines "Пока только приспособить этот приёмник под наши нужды."
    # DOCX 3.0: абзац 21329
    "Я наклонился над верстаком."
    # DOCX 3.0: абзац 21330
    "Среди разноцветных проводов и мелких металлических деталей мелькнуло сразу несколько элементов, которые я ещё смутно помнил по старым школьным урокам физики."
    # DOCX 3.0: абзац 21331
    ns_semyon "Если честно, на физике примерно в этом месте я обычно переставал понимать, что происходит."
    # DOCX 3.0: абзац 21332
    ns_nines "А электрические цепи вы проходили?"
    # DOCX 3.0: абзац 21333
    ns_semyon "Проходили."
    # DOCX 3.0: абзац 21333
    ns_semyon "Даже лампочку как-то подключали."
    # DOCX 3.0: абзац 21334
    ns_nines "И получилось?"
    # DOCX 3.0: абзац 21335
    ns_semyon "Судя по тому, что школа до сих пор стоит, видимо, получилось."
    # DOCX 3.0: абзац 21336
    "Девятка рассмеялся."
    # DOCX 3.0: абзац 21337
    "Он развернул корпус приёмника открытой стороной ко мне."
    # DOCX 3.0: абзац 21338
    ns_nines "На самом деле восстанавливать его целиком не нужно."
    # DOCX 3.0: абзац 21338
    ns_nines "В основном пригодятся корпус и динамик."
    # DOCX 3.0: абзац 21338
    ns_nines "Остальное можно переделать под подключение антенны."
    # DOCX 3.0: абзац 21339
    ns_semyon "А сам приёмник не сможет поймать то, что мы вчера слышали?"
    # DOCX 3.0: абзац 21340
    ns_nines "Обычные помехи — вполне."
    # DOCX 3.0: абзац 21340
    ns_nines "Но выделить из них нужную последовательность и считать данные он не сумеет."
    # DOCX 3.0: абзац 21341
    "Девятка кивнул на чехол."
    # DOCX 3.0: абзац 21342
    ns_nines "Для этого всё равно нужен мой прибор."
    # DOCX 3.0: абзац 21343
    ns_semyon "Понятно."
    # DOCX 3.0: абзац 21343
    ns_semyon "Только предупреждаю: если эта штука заговорит со мной человеческим голосом, я сразу выдерну вилку из розетки."
    # DOCX 3.0: абзац 21344
    ns_nines "Он на батарейках."
    # DOCX 3.0: абзац 21345
    "Я покосился на приёмник."
    # DOCX 3.0: абзац 21346
    ns_semyon "Вот ведь предусмотрительные люди."
    # DOCX 3.0: абзац 21347
    "Девятка улыбнулся и вернулся к работе."
    # DOCX 3.0: абзац 21348
    "Он открыл невысокий хозяйственный шкаф возле верстака и достал оттуда несколько блестящих алюминиевых деталей."
    # DOCX 3.0: абзац 21348
    "Разложив их перед собой на бумаге, отобрал самую подходящую и осторожно приложил к боковой стенке корпуса."
    # DOCX 3.0: абзац 21349
    "Из лотка на верстаке вытащил моток проволоки, за которым мы заходили после совета."
    # DOCX 3.0: абзац 21350
    ns_semyon "Так вот зачем она тебе понадобилась."
    # DOCX 3.0: абзац 21351
    ns_nines "Да."
    # DOCX 3.0: абзац 21351
    ns_nines "Хочу попробовать поднять антенну повыше."
    # DOCX 3.0: абзац 21351
    ns_nines "Здесь, между корпусами, слишком много помех."
    # DOCX 3.0: абзац 21352
    "Он отложил проволоку и раскрыл блокнот на заложенной странице."
    # DOCX 3.0: абзац 21353
    ns_nines "Кстати, я ещё немного поработал с утренними данными."
    if (('saved' if ns_edition_flags.get('day3_save_record', -1) == 0 else 'lost')) == "saved":
        # DOCX 3.0: абзац 21355
        "Девятка указал на несколько отметок рядом со схематичной цепочкой сигналов."
        # DOCX 3.0: абзац 21356
        ns_nines "В записи твоего прибытия есть не только картинка."
        # DOCX 3.0: абзац 21356
        ns_nines "После просмотра я внимательнее прогнал сохранившиеся данные и нашёл временной след сигнала."
        # DOCX 3.0: абзац 21357
        ns_semyon "В записи с воротами?"
        # DOCX 3.0: абзац 21358
        ns_nines "Да."
        # DOCX 3.0: абзац 21358
        ns_nines "Не все отметки уцелели, но часть интервалов между ними можно восстановить."
        # DOCX 3.0: абзац 21359
        "Он провёл карандашом вдоль нарисованной линии."
        # DOCX 3.0: абзац 21360
        ns_nines "Поймаем похожий сигнал здесь — сверим с этими отметками."
        # DOCX 3.0: абзац 21361
        ns_semyon "И поймём, кто тогда наблюдал за воротами?"
        # DOCX 3.0: абзац 21362
        ns_nines "Необязательно."
        # DOCX 3.0: абзац 21362
        ns_nines "Это ничего не скажет о том, кто вёл запись."
        # DOCX 3.0: абзац 21362
        ns_nines "Зато покажет, связан ли новый сигнал с тем, который остался в сохранённом фрагменте."
        # DOCX 3.0: абзац 21363
        "Я ещё раз глянул на карандашные пометки."
        # DOCX 3.0: абзац 21364
        ns_semyon "Значит, хотя бы будем представлять, что ищем?"
        # DOCX 3.0: абзац 21365
        ns_nines "Именно."
    else:
        # DOCX 3.0: абзац 21367
        "Девятка перелистнул пару страниц и подвинул блокнот ко мне."
        # DOCX 3.0: абзац 21368
        ns_nines "Смотри."
        # DOCX 3.0: абзац 21368
        ns_nines "Здесь записи с первого завтрака, а рядом — вчерашние данные."
        # DOCX 3.0: абзац 21369
        "Я попробовал сравнить два столбца цифр."
        # DOCX 3.0: абзац 21370
        ns_semyon "Так значения же разные."
        # DOCX 3.0: абзац 21371
        ns_nines "Частота немного плавает."
        # DOCX 3.0: абзац 21371
        ns_nines "Но посмотри на интервалы между повторами."
        # DOCX 3.0: абзац 21372
        "Он ткнул карандашом в нужные строки."
        # DOCX 3.0: абзац 21373
        ns_nines "Они практически одинаковые."
        # DOCX 3.0: абзац 21374
        ns_semyon "Будто кто-то через равные промежутки шлёт одно и то же сообщение?"
        # DOCX 3.0: абзац 21375
        ns_nines "Да."
        # DOCX 3.0: абзац 21375
        ns_nines "Пока это больше похоже на маяк."
        # DOCX 3.0: абзац 21375
        ns_nines "По крайней мере, у нас есть узнаваемая последовательность, которую можно снова поискать."
        # DOCX 3.0: абзац 21376
        ns_semyon "Уже лучше, чем просто сидеть у приёмника и ждать непонятно чего."
        # DOCX 3.0: абзац 21377
        ns_nines "Вот и я так думаю."
    # DOCX 21379: Общая ветка
    # DOCX 3.0: абзац 21380
    "Девятка захлопнул блокнот и придвинул к себе корпус «ВЭФа»."
    # DOCX 3.0: абзац 21381
    ns_nines "Выйдет ловить сигнал отсюда — не придётся каждый раз бегать к пересечению ради проверки."
    # DOCX 3.0: абзац 21382
    ns_semyon "Вот это мне нравится больше всего."
    # DOCX 3.0: абзац 21383
    "Я оглядел разложенные на верстаке детали."
    # DOCX 3.0: абзац 21384
    ns_semyon "Помочь чем-нибудь?"
    # DOCX 3.0: абзац 21385
    ns_nines "Придержишь корпус?"
    # DOCX 3.0: абзац 21385
    ns_nines "Он едет по столу, когда я затягиваю крепёж."
    # DOCX 3.0: абзац 21386
    "Я подтянул табурет ближе и упёрся правой ладонью в бок приёмника."
    # DOCX 3.0: абзац 21387
    "Девятка завёл алюминиевую деталь внутрь и взялся за отвёртку."
    # DOCX 21388: SFX негромкий металлический скрежет
    # DOCX 3.0: абзац 21389
    "Когда он закончил с креплением, я попытался слегка развернуть корпус, чтобы ему было удобнее подобраться с другой стороны."
    # DOCX 3.0: абзац 21390
    "Край повязки на левом запястье тут же задел торчащий угол металлической пластины."
    # DOCX 3.0: абзац 21391
    "Почувствовав натяжение, я замер."
    # DOCX 3.0: абзац 21392
    ns_semyon "Погоди."
    # DOCX 3.0: абзац 21392
    ns_semyon "Зацепился."
    # DOCX 3.0: абзац 21393
    "Девятка мгновенно отложил отвёртку."
    # DOCX 3.0: абзац 21394
    ns_nines "Не дёргай рукой."
    # DOCX 3.0: абзац 21395
    "Я аккуратно отцепил нитку правыми пальцами и отвёл предплечье подальше от корпуса."
    # DOCX 3.0: абзац 21396
    "Девятка наклонился, разглядывая острый край, за который я зацепился."
    # DOCX 3.0: абзац 21397
    ns_nines "Тут заусенец остался."
    # DOCX 3.0: абзац 21398
    ns_semyon "Ничего страшного."
    # DOCX 3.0: абзац 21398
    ns_semyon "Бинт вроде целый."
    # DOCX 3.0: абзац 21399
    "Я проверил повязку — с поверхности просто вытянулась одна нитка."
    # DOCX 3.0: абзац 21400
    ns_nines "Всё равно надо сточить."
    # DOCX 3.0: абзац 21400
    ns_nines "Кто-нибудь ещё зацепится."
    # DOCX 3.0: абзац 21401
    "Он спокойно вытащил из нижнего ящика верстака плоский напильник."
    # DOCX 3.0: абзац 21401
    "Развернул металлический корпус острым краем к себе, а я немного отодвинул свой табурет, чтобы больше не тесниться и не задевать стол."
    # DOCX 21402: SFX короткий скрежет напильника по металлу
    # DOCX 3.0: абзац 21403
    "Закончив, Девятка смахнул мелкую стружку на лист бумаги и провёл пальцем по сточенной кромке."
    # DOCX 3.0: абзац 21404
    ns_nines "Теперь гладко."
    # DOCX 3.0: абзац 21405
    ns_semyon "Хорошо, что у тебя самого голова не на защёлках держится."
    # DOCX 3.0: абзац 21406
    "Он удивлённо поднял брови."
    # DOCX 3.0: абзац 21407
    ns_nines "Почему?"
    # DOCX 3.0: абзац 21408
    ns_semyon "А то, зная твою страсть к доработкам, ты бы уже раза три её разобрал."
    # DOCX 3.0: абзац 21409
    ns_nines "Зачем разбирать исправное устройство?"
    # DOCX 3.0: абзац 21410
    ns_semyon "Вот это я и хотел услышать."
    # DOCX 3.0: абзац 21410
    ns_semyon "Запомни собственные слова."
    # DOCX 3.0: абзац 21411
    "Он рассмеялся и вернул напильник в ящик."
    # DOCX 21412: Пауза
    # DOCX 3.0: абзац 21413
    "Какое-то время я молча подавал Девятке нужные детали, придерживал корпус правой рукой и старался не лезть с лишними вопросами именно в те моменты, когда он особенно сосредоточенно работал отвёрткой."
    # DOCX 3.0: абзац 21414
    "Постепенно верстак освобождался."
    # DOCX 3.0: абзац 21415
    "Девятка закрепил динамик, уложил провода внутрь и вернул на место заднюю крышку."
    # DOCX 3.0: абзац 21416
    "Из неё теперь тянулся кабель для внешней антенны."
    # DOCX 3.0: абзац 21417
    "Он несильно дёрнул за него, проверяя контакт."
    # DOCX 3.0: абзац 21418
    ns_nines "Так."
    # DOCX 3.0: абзац 21418
    ns_nines "Основное готово."
    # DOCX 3.0: абзац 21419
    ns_semyon "Уже?"
    # DOCX 3.0: абзац 21420
    ns_nines "Осталось поставить антенну и проверить, как она ловит."
    # DOCX 3.0: абзац 21421
    "Я оглядел собранный аппарат."
    # DOCX 3.0: абзац 21422
    "На одном из креплений красовалась полоска синей изоленты."
    # DOCX 3.0: абзац 21423
    ns_semyon "Ну, теперь точно заработает."
    # DOCX 3.0: абзац 21424
    ns_nines "Почему?"
    # DOCX 3.0: абзац 21425
    "Я ткнул пальцем в изоленту."
    # DOCX 3.0: абзац 21426
    ns_semyon "Синяя."
    # DOCX 3.0: абзац 21426
    ns_semyon "Без неё ни один серьёзный ремонт не считается законченным."
    # DOCX 3.0: абзац 21427
    "Девятка глянул на оставшийся моток."
    # DOCX 3.0: абзац 21428
    ns_nines "Она просто лежала под рукой."
    # DOCX 3.0: абзац 21429
    ns_semyon "Не ломай мне веру в отечественную инженерную мысль."
    # DOCX 3.0: абзац 21430
    "Он улыбнулся и убрал моток на полку."
    # DOCX 3.0: абзац 21431
    "Я снова посмотрел на провод, выходивший из корпуса."
    # DOCX 3.0: абзац 21432
    ns_semyon "Слушай, а что вообще рассчитываешь услышать?"
    # DOCX 3.0: абзац 21432
    ns_semyon "Допустим, мы поймаем такой же сигнал."
    # DOCX 3.0: абзац 21432
    ns_semyon "И что дальше?"
    # DOCX 3.0: абзац 21433
    "Девятка положил отвёртку на стол."
    # DOCX 3.0: абзац 21434
    ns_nines "Зависит от источника."
    # DOCX 3.0: абзац 21435
    ns_semyon "Есть версии?"
    # DOCX 3.0: абзац 21436
    "Он задумался и подтянул блокнот."
    # DOCX 3.0: абзац 21437
    ns_nines "Может быть, это остаточный сигнал старой сети."
    # DOCX 3.0: абзац 21437
    ns_nines "Вроде эха."
    # DOCX 3.0: абзац 21437
    ns_nines "Какой-то узел по инерции шлёт запрос, хотя остальные устройства давно молчат."
    # DOCX 3.0: абзац 21438
    ns_semyon "И поэтому мы его то и дело ловим?"
    # DOCX 3.0: абзац 21439
    ns_nines "Возможно."
    # DOCX 3.0: абзац 21440
    "Он неспешно прокрутил простой деревянный карандаш между пальцами, подбирая нужные слова."
    # DOCX 3.0: абзац 21441
    ns_nines "Но есть и второй вариант."
    # DOCX 3.0: абзац 21441
    ns_nines "Сигнал может быть связан с самим пересечением."
    # DOCX 3.0: абзац 21441
    ns_nines "Допустим, источник каким-то образом удерживает связь между двумя пространствами."
    # DOCX 3.0: абзац 21442
    ns_semyon "Как якорь?"
    # DOCX 3.0: абзац 21443
    ns_nines "Примерно."
    # DOCX 3.0: абзац 21443
    ns_nines "Только пока я не готов сказать, существует ли такой механизм вообще."
    # DOCX 3.0: абзац 21444
    "Я глянул на готовый приёмник."
    # DOCX 3.0: абзац 21445
    ns_semyon "Значит, сначала слушаем, а потом уже гадаем, что именно поймали."
    # DOCX 3.0: абзац 21446
    ns_nines "Да."
    # DOCX 3.0: абзац 21446
    ns_nines "И хорошо бы снять несколько замеров, а не один."
    # DOCX 3.0: абзац 21447
    "Он закрыл блокнот и сунул в карман шорт."
    # DOCX 3.0: абзац 21448
    "Потом поднял голову к потолку."
    # DOCX 3.0: абзац 21449
    "Над нами виднелся квадратный деревянный люк, к которому вела прибитая у стены лестница."
    # DOCX 3.0: абзац 21450
    ns_nines "Для начала проверим выход на чердак."
    # DOCX 3.0: абзац 21450
    ns_nines "Оттуда выберемся на крышу."
    # DOCX 3.0: абзац 21451
    "Я проследил взглядом вдоль перекладин."
    # DOCX 3.0: абзац 21452
    ns_semyon "А она нас вообще выдержит?"
    # DOCX 3.0: абзац 21453
    ns_nines "Лестница?"
    # DOCX 3.0: абзац 21454
    ns_semyon "Ну да."
    # DOCX 3.0: абзац 21455
    "Девятка подошёл и проверил нижнее крепление."
    # DOCX 3.0: абзац 21456
    ns_nines "Должна."
    # DOCX 3.0: абзац 21456
    ns_nines "Но первым полезу я."
    # DOCX 3.0: абзац 21457
    ns_semyon "Не веришь в мои навыки скалолаза?"
    # DOCX 3.0: абзац 21458
    "Он бросил взгляд на моё забинтованное запястье."
    # DOCX 3.0: абзац 21459
    ns_nines "Просто в последнее время ты какой-то особенно хрупкий."
    # DOCX 3.0: абзац 21460
    ns_semyon "Между прочим, весьма обидная характеристика для добровольца советской радиопромышленности."
    # DOCX 3.0: абзац 21461
    ns_nines "Зато ценного помощника надо беречь."
    # DOCX 3.0: абзац 21462
    "Я рассмеялся."
    # DOCX 3.0: абзац 21463
    "Девятка осторожно оставил собранный приёмник на краю верстака рядом с зачехлённым прибором и уверенно шагнул к деревянной лестнице у стены."
    # DOCX 3.0: абзац 21464
    "Я встал с табурета и подошёл следом."
    # DOCX 3.0: абзац 21465
    "Девятка поставил ногу на нижнюю перекладину и потянулся к закрытому люку."
    jump ns_lit_d4_n9b
