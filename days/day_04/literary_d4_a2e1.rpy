# -*- coding: utf-8 -*-
label ns_lit_d4_a2e1:
    $ save_name = "D4-A2E1 · Слишком близко для часового"
    $ ns_v611_scene = "D4-A2E1"
    $ ns_d1_scene_name = "Слишком близко для часового"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 22559: BG дорожка возле лесной опушки, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path2_sunset', 'ext_path2_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path2_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path2_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22559: AMB шелест сосновых крон, отдалённые голоса пионеров
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 22559: MUSIC silhouette_in_sunset, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('silhouette_in_sunset', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 22560
    "Когда я добрался до опушки, солнце уже опустилось достаточно низко, чтобы между соснами легли длинные косые полосы света."
    # DOCX 3.0: абзац 22561
    "Старая скамейка стояла в стороне от основной дорожки, но всё ещё внутри разрешённого участка."
    # DOCX 3.0: абзац 22561
    "Дальше идти не требовалось."
    # DOCX 3.0: абзац 22562
    "Возле её ножек из земли выпирали толстые корни, а широкая доска сиденья давно посерела от дождей."
    # DOCX 3.0: абзац 22563
    "A2 устроилась на дальнем краю."
    # DOCX 3.0: абзац 22563
    "Оттуда хорошо просматривалась дорожка из лагеря и оставался виден просвет между стволами сосен."
    # DOCX 3.0: абзац 22564
    "Я перешагнул через корень."
    # DOCX 22565: SFX хруст сухой хвои
    # DOCX 3.0: абзац 22566
    "Она повернула голову на звук."
    # DOCX 22567: SHOW A2
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(.5)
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
    # DOCX 3.0: абзац 22568
    ns_semyon "Успел до теней?"
    # DOCX 3.0: абзац 22569
    ns_a2 "Впритык."
    # DOCX 3.0: абзац 22570
    "Я остановился возле противоположного края скамейки."
    # DOCX 3.0: абзац 22571
    ns_semyon "Не занято?"
    # DOCX 3.0: абзац 22572
    "A2 окинула взглядом пустую доску."
    # DOCX 3.0: абзац 22573
    ns_a2 "А ты здесь ещё кого-нибудь видишь?"
    # DOCX 3.0: абзац 22574
    ns_semyon "Мало ли."
    # DOCX 3.0: абзац 22574
    ns_semyon "Вдруг у тебя намечен третий кон с более достойным соперником."
    # DOCX 3.0: абзац 22575
    ns_a2 "Два раза тебя обыграть хватило."
    # DOCX 3.0: абзац 22576
    "Я уселся на край."
    # DOCX 22577: SFX скрип старой деревянной скамейки
    # DOCX 3.0: абзац 22578
    "Доска ощутимо прогнулась под моим весом."
    # DOCX 3.0: абзац 22579
    ns_semyon "Надеюсь, она доживёт хотя бы до заката."
    # DOCX 3.0: абзац 22580
    "A2 стукнула каблуком по ближайшей ножке."
    # DOCX 3.0: абзац 22581
    ns_a2 "Выдержит."
    # DOCX 3.0: абзац 22582
    ns_semyon "Убедительно."
    # DOCX 3.0: абзац 22583
    "Я положил левое предплечье на колено и посмотрел на деревья."
    # DOCX 3.0: абзац 22584
    "От земли уже тянуло вечерней сыростью."
    # DOCX 3.0: абзац 22584
    "Солнечный свет ещё цеплялся за верхушки сосен, но возле скамейки становилось ощутимо прохладнее."
    # DOCX 22585: SFX со стороны столовой доносится хлопок деревянной двери
    # DOCX 3.0: абзац 22586
    "Я машинально дёрнул головой на звук."
    # DOCX 3.0: абзац 22587
    "Между нами и лагерными постройками оставалось совсем немного места."
    # DOCX 3.0: абзац 22587
    "Но стоило голосам на пару мгновений стихнуть, как начинало казаться, будто мы забрались куда дальше от лагеря."
    # DOCX 3.0: абзац 22588
    ns_semyon "Слушай, тебе здесь не жутко?"
    # DOCX 3.0: абзац 22589
    "A2 посмотрела на меня."
    # DOCX 3.0: абзац 22590
    ns_a2 "На скамейке?"
    # DOCX 3.0: абзац 22591
    ns_semyon "Вообще."
    # DOCX 3.0: абзац 22591
    ns_semyon "Когда знаешь, что где-то совсем рядом может оказаться тот разрушенный город."
    # DOCX 3.0: абзац 22592
    "Она перевела взгляд на просвет между соснами."
    # DOCX 3.0: абзац 22593
    ns_a2 "В руинах хотя бы ясно, на что смотришь."
    # DOCX 3.0: абзац 22593
    ns_a2 "Видишь завал — обходишь."
    # DOCX 3.0: абзац 22593
    ns_a2 "Видишь дыру в перекрытии — не наступаешь."
    # DOCX 3.0: абзац 22594
    ns_semyon "А здесь?"
    # DOCX 3.0: абзац 22595
    "Ветер шевельнул её длинные волосы."
    # DOCX 3.0: абзац 22595
    "A2 убрала прядь, упавшую на лицо."
    # DOCX 3.0: абзац 22596
    ns_a2 "Здесь ветер тёплый, рубашка чистая, яблоки на завтрак."
    # DOCX 3.0: абзац 22596
    ns_a2 "Поначалу всё это казалось просто затишьем."
    # DOCX 3.0: абзац 22596
    ns_a2 "Таким, которое в любой миг оборвётся."
    # DOCX 3.0: абзац 22597
    "Я вспомнил два яблока на перевёрнутом деревянном ящике."
    # DOCX 3.0: абзац 22598
    ns_semyon "И долго ты ждала, когда оно оборвётся?"
    # DOCX 3.0: абзац 22599
    ns_a2 "Первое время — постоянно."
    # DOCX 3.0: абзац 22600
    "Она положила руку на колено и развернула предплечье внутренней стороной вверх."
    # DOCX 3.0: абзац 22601
    ns_a2 "Помнишь, ты сегодня на это смотрел?"
    # DOCX 3.0: абзац 22602
    "Возле запястья темнела тонкая полоска другого оттенка, которую я заметил ещё днём, пока она тасовала карты."
    # DOCX 3.0: абзац 22603
    ns_semyon "Помню."
    # DOCX 3.0: абзац 22604
    ns_a2 "Хотел спросить?"
    # DOCX 3.0: абзац 22605
    ns_semyon "Хотел."
    # DOCX 3.0: абзац 22605
    ns_semyon "Но решил, что расскажешь сама, если захочешь."
    # DOCX 3.0: абзац 22606
    "Она провела большим пальцем вдоль линии на коже."
    # DOCX 3.0: абзац 22607
    ns_a2 "В прежней жизни меня волновало только одно — насколько исправно работает рука."
    # DOCX 3.0: абзац 22607
    ns_a2 "А здесь иногда замечаешь такие вещи, когда просто сидишь без дела."
    # DOCX 3.0: абзац 22608
    "Я не стал отводить взгляд."
    # DOCX 3.0: абзац 22609
    "Она снова опустила предплечье на колено."
    # DOCX 3.0: абзац 22610
    ns_a2 "Я ведь прекрасно понимаю, что этот лагерь может оказаться временным."
    # DOCX 3.0: абзац 22611
    ns_semyon "Угу."
    # DOCX 3.0: абзац 22612
    ns_a2 "И всё равно сегодня утром поймала себя на том, что заглядываю в столовую."
    # DOCX 3.0: абзац 22612
    ns_a2 "Проверяла, вынесли ли свежие яблоки."
    # DOCX 3.0: абзац 22613
    "Я улыбнулся."
    # DOCX 3.0: абзац 22614
    ns_semyon "Значит, всё-таки понравились?"
    # DOCX 3.0: абзац 22615
    ns_a2 "Кислые попались."
    # DOCX 3.0: абзац 22616
    ns_semyon "Зато отлично годятся для утешения проигравшего в карты."
    # DOCX 3.0: абзац 22617
    "Она фыркнула."
    # DOCX 3.0: абзац 22618
    ns_a2 "Ты ещё и утешение требуешь?"
    # DOCX 3.0: абзац 22619
    ns_semyon "Нет."
    # DOCX 3.0: абзац 22619
    ns_semyon "Одного яблока и двух поражений на сегодня с головой хватит."
    # DOCX 3.0: абзац 22620
    "Она покачала головой и снова отвернулась к лесу."
    # DOCX 3.0: абзац 22621
    "Я заметил, что с нашего места между стволами всё ещё проглядывает освещённая дорожка."
    # DOCX 3.0: абзац 22621
    "По ней время от времени проходили пионеры."
    # DOCX 3.0: абзац 22622
    ns_semyon "Может, не обязательно каждый раз гадать, когда всё это закончится?"
    # DOCX 3.0: абзац 22623
    ns_a2 "Красивые слова."
    # DOCX 3.0: абзац 22624
    "Она произнесла это без привычной усмешки."
    # DOCX 3.0: абзац 22625
    ns_a2 "Только от них ничего не меняется."
    # DOCX 3.0: абзац 22626
    "Я ненадолго задумался."
    # DOCX 3.0: абзац 22627
    ns_semyon "Наверное."
    # DOCX 3.0: абзац 22628
    "Под моей подошвой лежала сухая сосновая шишка."
    # DOCX 3.0: абзац 22628
    "Я лениво перекатил её носком ботинка под скамейку."
    # DOCX 3.0: абзац 22629
    ns_semyon "Тогда не стану ничего выдумывать."
    # DOCX 3.0: абзац 22629
    ns_semyon "Сейчас я сижу здесь, рядом с тобой."
    # DOCX 3.0: абзац 22629
    ns_semyon "И уходить мне пока совершенно не хочется."
    # DOCX 3.0: абзац 22630
    "A2 повернулась ко мне."
    # DOCX 3.0: абзац 22631
    "Повернулась не сразу."
    # DOCX 3.0: абзац 22631
    "Тень от папоротника переползла на серую доску между нами; мне больше нечего было добавить."
    jump ns_lit_d4_a2e2
