# -*- coding: utf-8 -*-
label ns_lit_d5_wa:
    $ save_name = "D5-WA · Вне должности"
    $ ns_v611_scene = "D5-WA"
    $ ns_d1_scene_name = "Вне должности"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 32659: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32659: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 32659: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 32659: MUSIC reflection_on_water
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 32659: SHOW Белая
    show ns_ed_white pioneer_reserved_neutral as ns_d1_white at ns_middle(.5)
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
    # DOCX 3.0: абзац 32660
    "За поворотом голоса пионеров постепенно остались позади."
    # DOCX 3.0: абзац 32660
    "Белая шла рядом со мной, по привычке время от времени скашивая взгляд на боковые ответвления тропы."
    # DOCX 3.0: абзац 32660
    "Где-то за деревьями вспыхнул громкий смех."
    # DOCX 3.0: абзац 32660
    "Она тут же притормозила и повернула голову на звук."
    # DOCX 3.0: абзац 32660
    "Следом донеслись ещё несколько перекликающихся голосов — судя по всему, ребята просто затеяли какую-то беготню."
    # DOCX 3.0: абзац 32660
    "Белая выждала пару мгновений, убедилась, что никто никого не зовёт на помощь, и шагнула дальше."
    # DOCX 3.0: абзац 32661
    ns_semyon "Тяжело не срываться на каждый посторонний звук?"
    # DOCX 3.0: абзац 32662
    ns_white "Скорее непривычно."
    # DOCX 3.0: абзац 32663
    "Она машинально коснулась левого запястья, собираясь поправить ремешок часов."
    # DOCX 3.0: абзац 32663
    "Нащупав пустую кожу, Белая удивлённо посмотрела на собственные пальцы."
    # DOCX 3.0: абзац 32664
    ns_semyon "Уже не хватает ремешка на руке?"
    # DOCX 3.0: абзац 32665
    ns_white "Они в кармане."
    # DOCX 3.0: абзац 32666
    "Она легко хлопнула ладонью по карману юбки."
    # DOCX 3.0: абзац 32667
    ns_white "Сама же сняла, а рука всё равно продолжает их искать."
    # DOCX 3.0: абзац 32668
    ns_semyon "Видимо, запястью ещё не спустили официальное распоряжение."
    # DOCX 3.0: абзац 32669
    "Она негромко рассмеялась."
    # DOCX 3.0: абзац 32670
    ns_white "Похоже на то."
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal" and ns_edition_flags.get('v6_closeness', 0) >= 3:
        # DOCX 3.0: абзац 32672
        "У развилки Белая кивнула на узкую дорожку, уходящую между высокими соснами."
        # DOCX 3.0: абзац 32673
        ns_white "Пойдём здесь."
        # DOCX 3.0: абзац 32673
        ns_white "Хочу показать тебе одно тихое место."
        # DOCX 3.0: абзац 32674
        "Я по привычке притормозил, чтобы пропустить её вперёд, но она остановилась рядом."
        # DOCX 3.0: абзац 32675
        ns_white "Не обязательно идти следом, Семён."
        # DOCX 3.0: абзац 32676
        "Она дождалась, пока я поравняюсь с ней, и только тогда двинулась дальше."
        # DOCX 3.0: абзац 32676
        "Тропинка оказалась достаточно широкой, чтобы спокойно идти плечом к плечу."
        # DOCX 3.0: абзац 32676
        "Из-за поворота навстречу вышли двое пионеров с пустой плетёной корзиной."
        # DOCX 3.0: абзац 32676
        "Один из них узнал Белую и дружелюбно махнул рукой."
        # DOCX 3.0: абзац 32676
        "Она ответила таким же коротким жестом."
        # DOCX 3.0: абзац 32676
        "Ребята прошли мимо и скрылись за соснами."
        # DOCX 3.0: абзац 32676
        "Белая проводила их взглядом."
        # DOCX 3.0: абзац 32677
        ns_white "Смотри-ка."
        # DOCX 3.0: абзац 32677
        ns_white "Никто даже не затормозил, чтобы уточнить, что делать дальше."
        # DOCX 3.0: абзац 32678
        ns_semyon "Разочарована?"
        # DOCX 3.0: абзац 32679
        ns_white "Наоборот."
        # DOCX 3.0: абзац 32680
        "Она улыбнулась."
        # DOCX 3.0: абзац 32681
        ns_white "Приятно убедиться, что лагерь вполне способен жить без моего ежеминутного надзора."
        # DOCX 3.0: абзац 32682
        ns_semyon "Значит, можем спокойно погулять?"
        # DOCX 3.0: абзац 32683
        ns_white "Именно этого мне сейчас и хочется."
        # DOCX 3.0: абзац 32684
        "Она перевела взгляд на дорожку и пошла дальше, незаметно подстраиваясь под мой шаг."
    elif ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 32686
        "Возле одного из жилых домиков Белая заметила метлу, брошенную прямо поперёк дорожки."
        # DOCX 3.0: абзац 32686
        "Она уже сделала шаг в ту сторону, когда с крыльца сбежала пионерка."
        # DOCX 3.0: абзац 32687
        "Пионерка" "Ой!"
        # DOCX 3.0: абзац 32687
        "Пионерка" "Сейчас уберу!"
        # DOCX 3.0: абзац 32688
        "Девочка подхватила метлу и прислонила её к стене домика."
        # DOCX 3.0: абзац 32688
        "Белая остановилась."
        # DOCX 3.0: абзац 32689
        ns_white "Спасибо."
        # DOCX 3.0: абзац 32690
        "Пионерка улыбнулась и скрылась обратно на крыльце."
        # DOCX 3.0: абзац 32690
        "Я покосился на Белую."
        # DOCX 3.0: абзац 32691
        ns_semyon "А ведь вы уже собрались наводить порядок лично."
        # DOCX 3.0: абзац 32692
        ns_white "Собиралась."
        # DOCX 3.0: абзац 32693
        "Она посмотрела на чистую дорожку."
        # DOCX 3.0: абзац 32694
        ns_white "Хотя, как видишь, без моего вмешательства всё решилось нисколько не хуже."
        # DOCX 3.0: абзац 32695
        ns_semyon "И даже замечание выписывать не пришлось."
        # DOCX 3.0: абзац 32696
        "Белая улыбнулась."
        # DOCX 3.0: абзац 32697
        ns_white "Пожалуй, иногда действительно стоит оставлять людям пространство для исправления собственных промахов."
        # DOCX 3.0: абзац 32698
        ns_semyon "Особенно если у вас сегодня выходной."
        # DOCX 3.0: абзац 32699
        ns_white "Хотя бы несколько свободных часов."
        # DOCX 3.0: абзац 32700
        "Она повернулась ко мне."
        # DOCX 3.0: абзац 32701
        ns_white "Не будем тратить их на метлу."
        # DOCX 3.0: абзац 32702
        "Я усмехнулся, и мы двинулись дальше."
    else:
        # DOCX 3.0: абзац 32704
        "У развилки Белая притормозила и бросила взгляд в сторону центральной площади."
        # DOCX 3.0: абзац 32705
        ns_white "Надеюсь, никому не придёт в голову самовольно переписать график дежурств."
        # DOCX 3.0: абзац 32706
        ns_semyon "Например, назначить вас ответственной за перепись всех лагерных скамеек?"
        # DOCX 3.0: абзац 32707
        "Она обернулась ко мне."
        # DOCX 3.0: абзац 32708
        ns_white "Не подавай идей."
        # DOCX 3.0: абзац 32709
        ns_semyon "Тогда придётся повесить на доске объявление: «По всем вопросам обращаться завтра»."
        # DOCX 3.0: абзац 32710
        ns_white "Боюсь, к вечеру рядом появится второе — с подробным списком вопросов."
        # DOCX 3.0: абзац 32711
        "Я рассмеялся."
        # DOCX 3.0: абзац 32711
        "Со стороны жилых домиков донёсся глухой хлопок деревянной двери."
        # DOCX 3.0: абзац 32711
        "Белая посмотрела туда, но разворачиваться не стала."
        # DOCX 3.0: абзац 32712
        ns_white "Ладно."
        # DOCX 3.0: абзац 32712
        ns_white "Если действительно понадоблюсь, меня сумеют найти."
        # DOCX 3.0: абзац 32713
        "Она кивнула на дорожку, спускавшуюся к озеру."
        # DOCX 3.0: абзац 32714
        ns_white "Пойдёмте, Семён."
        # DOCX 3.0: абзац 32715
        "Я пошёл за ней."
    # DOCX 32717: Пауза
    # DOCX 32718: BG дорожка вдоль озера, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_beach_day', 'ext_beach_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_beach_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_beach_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32718: AMB ambience_lake_shore_day
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 32719
    "Между стволами блеснула вода."
    # DOCX 3.0: абзац 32719
    "С озера потянуло свежим ветром, а у самой кромки берега лениво раскачивались высокие стебли камыша."
    # DOCX 3.0: абзац 32719
    "Белая сбавила шаг."
    # DOCX 3.0: абзац 32719
    "В стороне от тропы, под раскидистой кроной старого дерева, стояла потемневшая от времени деревянная скамья."
    # DOCX 3.0: абзац 32719
    "Она остановилась прямо напротив неё."
    # DOCX 3.0: абзац 32720
    ns_white "Знаешь, я прохожу здесь почти каждый день."
    # DOCX 3.0: абзац 32721
    ns_semyon "И часто присаживаетесь?"
    # DOCX 3.0: абзац 32722
    "Белая посмотрела на потёртые доски."
    # DOCX 3.0: абзац 32723
    ns_white "Практически никогда."
    # DOCX 3.0: абзац 32723
    ns_white "Всё время куда-то спешу."
    # DOCX 3.0: абзац 32724
    "Я подошёл ближе и придирчиво оглядел сиденье."
    # DOCX 3.0: абзац 32725
    ns_semyon "Тогда предлагаю провести внеплановую проверку прочности."
    # DOCX 3.0: абзац 32726
    "Белая удивлённо приподняла бровь."
    # DOCX 3.0: абзац 32727
    ns_semyon "Нужно экспериментально установить, выдержит ли эта скамья начальницу лагеря, решившую наконец передохнуть."
    # DOCX 3.0: абзац 32728
    "Она рассмеялась."
    # DOCX 3.0: абзац 32729
    ns_white "Семён, я просто хочу посидеть."
    # DOCX 3.0: абзац 32730
    ns_semyon "В таком случае обойдёмся без акта осмотра."
    # DOCX 3.0: абзац 32731
    "Она смахнула с досок сухой лист, аккуратно расправила юбку и опустилась на скамью."
    # DOCX 3.0: абзац 32731
    "Я сел рядом, оперевшись правой ладонью о край сиденья, чтобы не дёрнуть левое запястье."
    # DOCX 3.0: абзац 32731
    "Белая вытянула ноги и перевела взгляд на озеро."
    # DOCX 3.0: абзац 32731
    "Я устроился поудобнее."
    # DOCX 32732: SFX тихий плеск воды у берега
    # DOCX 3.0: абзац 32733
    "Где-то вдалеке ещё долетали приглушённые голоса пионеров, но скоро их полностью перекрыли шелест камыша и ровный шум листвы над головой."
    # DOCX 3.0: абзац 32733
    "Белая спокойно положила ладони на колени."
    # DOCX 3.0: абзац 32733
    "Я не стал нарушать тишину."
    # DOCX 3.0: абзац 32733
    "Мы просто сидели под деревом и смотрели на воду."
    jump ns_lit_d5_wb
