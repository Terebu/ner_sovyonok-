# -*- coding: utf-8 -*-
label ns_lit_d5_devseam:
    $ save_name = "D5-DEVSEAM · Выбор у шва: нота, которой он не знает"
    $ ns_v611_scene = "D5-DEVSEAM"
    $ ns_d1_scene_name = "Выбор у шва: нота, которой он не знает"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 33873: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 33873: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 33873: MUSIC just_think
    $ ns_play_music('just_think', loop=True, restart=False, fadein=2.0)
    # DOCX 33873: SHOW Девола
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(.5)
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
    # DOCX 3.0: абзац 33874
    "По дороге Девола напевала новую фразу, но у лесного поворота оборвала её на полуслове."
    # DOCX 33875: SFX низкий гул стабилизатора с постепенным изменением тона
    # DOCX 3.0: абзац 33877
    ns_devola "Слышишь?"
    # DOCX 3.0: абзац 33879
    ns_semyon "Гудит иначе, чем утром."
    # DOCX 3.0: абзац 33880
    "Возле стабилизатора дежурили двое, индикатор горел зелёным."
    # DOCX 3.0: абзац 33880
    "Девола посмотрела на сосны, между которыми утром тянулся проход."
    # DOCX 3.0: абзац 33881
    ns_devola "Знаешь, что мне это напоминает?"
    # DOCX 3.0: абзац 33882
    ns_semyon "Что?"
    # DOCX 3.0: абзац 33883
    ns_devola "Помнишь, вчера на дежурстве я задела открытую струну, а из-за ограды в ответ донёсся странный звук?"
    # DOCX 3.0: абзац 33884
    ns_semyon "Помню."
    # DOCX 3.0: абзац 33884
    ns_semyon "Только мы так и не поняли, было ли это ответом или простым совпадением."
    # DOCX 3.0: абзац 33885
    ns_devola "Вот именно."
    # DOCX 3.0: абзац 33886
    "Гул на мгновение пополз вверх, затем провалился обратно."
    # DOCX 3.0: абзац 33887
    ns_semyon "Думаешь, эта штука действительно ловит музыку?"
    # DOCX 3.0: абзац 33888
    ns_devola "Откуда я знаю?"
    # DOCX 3.0: абзац 33888
    ns_devola "Может, совпадение."
    # DOCX 3.0: абзац 33888
    ns_devola "Ещё фаната из-за леса не хватало..."
    # DOCX 3.0: абзац 33890
    ns_devola "Только сегодня мне как-то совсем не хочется устраивать тут концерт."
    # DOCX 3.0: абзац 33891
    ns_semyon "Тем более что песня ещё сырая."
    # DOCX 3.0: абзац 33892
    "Пальцы на обложке тетради сжались крепче."
    # DOCX 3.0: абзац 33893
    ns_semyon "Девола."
    # DOCX 3.0: абзац 33893
    ns_semyon "Ну хорош уже."
    # DOCX 3.0: абзац 33893
    ns_semyon "Тебе страшно?"
    # DOCX 3.0: абзац 33894
    "Дежурная улыбка сошла с лица."
    # DOCX 3.0: абзац 33895
    ns_devola "Да!"
    # DOCX 3.0: абзац 33895
    ns_devola "Я напевала — гул сразу пополз вверх."
    # DOCX 3.0: абзац 33895
    ns_devola "А что, если я опять какую-нибудь дрянь навлеку на всех?"
    # DOCX 3.0: абзац 33895
    ns_devola "Одной нотой."
    # DOCX 3.0: абзац 33895
    ns_devola "И знать-то не буду, кто там слушает."
    # DOCX 3.0: абзац 33896
    ns_semyon "Стой."
    # DOCX 3.0: абзац 33896
    ns_semyon "Пока ничего не случилось."
    # DOCX 3.0: абзац 33896
    ns_semyon "Давай решим, что делать, и не будем гадать на тебе."
    # DOCX 3.0: абзац 33898
    ns_devola "Спасибо."
    # DOCX 3.0: абзац 33898
    ns_devola "Хотя, если честно, где-то на задворках всё равно зудит вопрос: что будет, если оно услышит мелодию, которой раньше вообще не существовало?"
    # DOCX 3.0: абзац 33899
    "А оно вообще слышит музыку?"
    # DOCX 3.0: абзац 33899
    "Чёрт, вчера я бы над такой мыслью только поржал."
    window hide
    menu:
        "Дописать новую мелодию у причала":
            # DOCX 33900: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 33900: SET v6_dev_seam = "new_song"
            $ ns_edition_flags['v6_dev_seam'] = "new_song"
            # DOCX 3.0: абзац 33901
            ns_semyon "Предлагаю не дёргать судьбу за хвост, а дойти до причала и спокойно заняться нашей песней."
            # DOCX 3.0: абзац 33903
            ns_devola "А с этим что делать?"
            # DOCX 3.0: абзац 33904
            ns_semyon "Оставим Девятке."
            # DOCX 3.0: абзац 33904
            ns_semyon "Если там по ту сторону и правда какой-то архив, мы всё равно не знаем, что в нём лежит."
            # DOCX 3.0: абзац 33906
            ns_semyon "А сегодняшней песни там, по идее, быть не должно."
            # DOCX 3.0: абзац 33906
            ns_semyon "Мы её ещё не дописали."
            # DOCX 3.0: абзац 33907
            "Девола рассмеялась — на этот раз совершенно свободно."
            # DOCX 3.0: абзац 33908
            ns_devola "Представляю картину."
            # DOCX 3.0: абзац 33908
            ns_devola "Где-то существует гигантский вселенский архив, и в нём не хватает одного-единственного моего куплета."
            # DOCX 3.0: абзац 33909
            ns_semyon "Вот и не будем упрощать ему жизнь."
            # DOCX 3.0: абзац 33911
            ns_devola "Ладно."
            # DOCX 3.0: абзац 33911
            ns_devola "Не хочу превращать каждую свою мелодию в полевой тест аппаратуры."
            # DOCX 3.0: абзац 33912
            "Мы сообщили дежурному об изменении тона."
            # DOCX 3.0: абзац 33912
            "Он пообещал передать наблюдение Девятке."
            # DOCX 3.0: абзац 33913
            ns_devola "Пошли."
            # DOCX 3.0: абзац 33913
            ns_devola "Пока новый припев не выветрился из головы."
            # DOCX 3.0: абзац 33914
            "Мы оставили поворот за спиной и двинулись к лодочной станции."
            # DOCX 33915: Пауза
            # DOCX 33916: BG ext_boathouse_day
            $ ns_d1_time = "ДЕНЬ"
            hide ns_lit_caption
            hide ns_ed_frame
            hide black
            show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_day', 'ext_boathouse_day')) as ns_d1_bg zorder -10
            $ ns_v33_background = 'ext_boathouse_day'
            $ ns_v33_cg = None
            $ ns_room_ambience('ext_boathouse_day')
            $ renpy.with_statement(Dissolve(.75), always=True)
            # DOCX 33916: AMB ambience_boat_station_day
            $ ns_play_ambience('ambience_boat_station_day')
            # DOCX 3.0: абзац 33917
            "У причала нашлась свободная скамейка."
            # DOCX 3.0: абзац 33917
            "Я положил чехол на доски; Девола открыла тетрадь на строчке из сада."
            # DOCX 3.0: абзац 33918
            ns_devola "Так."
            # DOCX 3.0: абзац 33918
            ns_devola "Если ветер собьёт нам слова…"
            # DOCX 3.0: абзац 33919
            "Она пропела начало фразы и сделала пометку."
            # DOCX 3.0: абзац 33920
            ns_devola "Кажется, поймала, куда вести мелодию дальше."
            # DOCX 3.0: абзац 33921
            ns_semyon "Сыграешь?"
            # DOCX 3.0: абзац 33922
            "Она достала гитару и сыграла короткий переход."
            # DOCX 33923: SFX мягкий перебор гитарных струн
            # DOCX 3.0: абзац 33924
            "За знакомой фразой потянулась новая связка нот."
            # DOCX 3.0: абзац 33925
            ns_semyon "Вот это мне нравится."
            # DOCX 3.0: абзац 33926
            ns_devola "И никаких грабель?"
            # DOCX 3.0: абзац 33927
            ns_semyon "Дорожка идеально чистая."
            # DOCX 3.0: абзац 33928
            "Она набросала несколько значков в тетради и убрала гитару в чехол."
            # DOCX 3.0: абзац 33929
            ns_devola "Остальное добьём позже."
            # DOCX 3.0: абзац 33929
            ns_devola "Мне ещё надо покрутить это в голове."
            # DOCX 3.0: абзац 33930
            "Я подхватил чехол, она закрыла тетрадь."
            # DOCX 3.0: абзац 33930
            "Мы пошли вдоль берега."
        "Попробовать диссонанс":
            # DOCX 33931: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 33931: SET v6_dev_seam = "chord_test"
            $ ns_edition_flags['v6_dev_seam'] = "chord_test"
            # DOCX 3.0: абзац 33932
            ns_semyon "Помнишь тот резкий аккорд, который мы выкинули за кулисами?"
            # DOCX 3.0: абзац 33934
            ns_devola "Уменьшённый септаккорд?"
            # DOCX 3.0: абзац 33935
            ns_semyon "Именно он."
            # DOCX 3.0: абзац 33935
            ns_semyon "Может, попробуем один раз тронуть его здесь?"
            # DOCX 3.0: абзац 33937
            ns_devola "Семён, мы даже не знаем наверняка, реагирует ли эта штука на гитару."
            # DOCX 3.0: абзац 33938
            ns_semyon "Поэтому ровно один раз."
            # DOCX 3.0: абзац 33938
            ns_semyon "Если Белая примчится с разбором полётов, скажу, что я тебя подбил."
            # DOCX 3.0: абзац 33940
            ns_devola "Благородно."
            # DOCX 3.0: абзац 33940
            ns_devola "Только отчитывать она всё равно будет обоих."
            # DOCX 3.0: абзац 33942
            ns_devola "Хорошо."
            # DOCX 3.0: абзац 33942
            ns_devola "Одна короткая проба."
            # DOCX 3.0: абзац 33942
            ns_devola "Если хоть что-то шевельнётся — тут же сворачиваемся."
            # DOCX 3.0: абзац 33943
            "Мы остались на разрешённой стороне."
            # DOCX 3.0: абзац 33943
            "Девола предупредила дежурного: возьмёт один аккорд, попросила следить за индикатором."
            # DOCX 3.0: абзац 33944
            ns_pioneer "Только к коробке не приближайтесь."
            # DOCX 3.0: абзац 33945
            ns_devola "Даже шага не сделаем."
            # DOCX 3.0: абзац 33946
            "Я положил чехол на скамейку."
            # DOCX 3.0: абзац 33946
            "Девола достала гитару, оставила рядом тетрадь и села."
            # DOCX 3.0: абзац 33947
            ns_devola "Готов?"
            # DOCX 3.0: абзац 33948
            ns_semyon "Да."
            # DOCX 33949: SFX короткий диссонирующий гитарный аккорд
            # DOCX 3.0: абзац 33950
            "Резкий звон струн не успел растаять, как гул внезапно оборвался."
            # DOCX 3.0: абзац 33950
            "Зелёный индикатор не моргнул."
            # DOCX 3.0: абзац 33950
            "Девола погасила струны."
            # DOCX 3.0: абзац 33950
            "На мгновение остался только шум сосен."
            # DOCX 33951: SFX возобновление низкого гула стабилизатора
            # DOCX 3.0: абзац 33952
            "Привычный низкий гул вернулся."
            # DOCX 3.0: абзац 33953
            ns_semyon "Ты тоже это слышала?"
            # DOCX 3.0: абзац 33954
            ns_devola "Да."
            # DOCX 3.0: абзац 33956
            ns_devola "Лампочка не мигала?"
            # DOCX 3.0: абзац 33957
            ns_pioneer "Нет."
            # DOCX 3.0: абзац 33957
            ns_pioneer "Только гул на пару секунд пропал."
            # DOCX 3.0: абзац 33958
            "Между деревьями не было ни прохода, ни серой ряби."
            # DOCX 3.0: абзац 33959
            ns_semyon "Значит, аккорд действительно на что-то повлиял?"
            # DOCX 3.0: абзац 33961
            ns_devola "Не гони выводы."
            # DOCX 3.0: абзац 33961
            ns_devola "Мы взяли аккорд, и гул оборвался."
            # DOCX 3.0: абзац 33961
            ns_devola "Пока это единственный твёрдый факт."
            # DOCX 3.0: абзац 33962
            "Она уложила гитару в чехол."
            # DOCX 3.0: абзац 33963
            ns_semyon "Повторять не станем?"
            # DOCX 3.0: абзац 33964
            ns_devola "Ни за что."
            # DOCX 3.0: абзац 33964
            ns_devola "Одного раза более чем хватит."
            # DOCX 3.0: абзац 33964
            ns_devola "Пусть сначала Девятка поднимет свои графики."
            # DOCX 3.0: абзац 33965
            "Она записала, какой аккорд взяла и что произошло сразу после, показала запись дежурному."
            # DOCX 3.0: абзац 33966
            ns_devola "Передай, пожалуйста, Белой и Девятке."
            # DOCX 3.0: абзац 33966
            ns_devola "И добавь, что больше мы ничего проверять не будем."
            # DOCX 3.0: абзац 33967
            ns_pioneer "Понял."
            # DOCX 3.0: абзац 33967
            ns_pioneer "На смене сразу передам."
            # DOCX 3.0: абзац 33968
            ns_semyon "И отдельно уточни, что индикатор оставался зелёным."
            # DOCX 3.0: абзац 33969
            "Девола закрыла тетрадь и чехол; я взял гитару."
            # DOCX 3.0: абзац 33970
            ns_semyon "Вот тебе и музыкальные грабли."
            # DOCX 3.0: абзац 33972
            ns_devola "Только теперь у меня пропало всякое желание наступать на них второй раз."
            # DOCX 3.0: абзац 33973
            ns_semyon "Полностью разделяю."
            # DOCX 3.0: абзац 33974
            "Мы оставили стабилизатор под присмотром поста и пошли к лодочной станции."
            # DOCX 33975: Пауза
            # DOCX 33976: BG ext_boathouse_day
            $ ns_d1_time = "ДЕНЬ"
            hide ns_lit_caption
            hide ns_ed_frame
            hide black
            show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_day', 'ext_boathouse_day')) as ns_d1_bg zorder -10
            $ ns_v33_background = 'ext_boathouse_day'
            $ ns_v33_cg = None
            $ ns_room_ambience('ext_boathouse_day')
            $ renpy.with_statement(Dissolve(.75), always=True)
            # DOCX 33976: AMB ambience_boat_station_day
            $ ns_play_ambience('ambience_boat_station_day')
            # DOCX 3.0: абзац 33978
            ns_devola "Вечером сама найду Девятку и расскажу всё напрямую."
            # DOCX 3.0: абзац 33978
            ns_devola "Не хватало ещё, чтобы до него дошёл слух, будто мы вырубили стабилизатор гитарой."
            # DOCX 3.0: абзац 33979
            ns_semyon "Тем более что мы ничего такого не доказывали."
            # DOCX 3.0: абзац 33980
            "Мы пошли вдоль берега."
        "Записать ноту для Девятки":
            # DOCX 33981: SET v6_dev_seam = "note_for_9s"
            $ ns_edition_flags['v6_dev_seam'] = "note_for_9s"
            # DOCX 3.0: абзац 33982
            ns_semyon "А если просто запишешь, какую именно ноту сейчас слышишь?"
            # DOCX 3.0: абзац 33984
            ns_semyon "Девятка потом сверит со своими замерами."
            # DOCX 3.0: абзац 33984
            ns_semyon "И нам не придётся самим устраивать сомнительные эксперименты."
            # DOCX 3.0: абзац 33986
            ns_devola "Здравая идея."
            # DOCX 3.0: абзац 33987
            "Я поставил чехол на скамейку; Девола раскрыла тетрадь и прислушалась, определяя высоту на слух."
            # DOCX 3.0: абзац 33988
            ns_devola "Похоже на низкое ля."
            # DOCX 3.0: абзац 33989
            "Гул скользнул вверх и снова осел на прежнюю ступень."
            # DOCX 3.0: абзац 33990
            ns_devola "Причём тон ощутимо плавает."
            # DOCX 3.0: абзац 33991
            ns_semyon "Вот так и фиксируй."
            # DOCX 3.0: абзац 33992
            "Она записала: «Основной тон — ля, определено на слух. Кратковременное повышение тона»; ниже — точку наблюдения и примерное время."
            # DOCX 3.0: абзац 33993
            ns_devola "Точнее без приборов я не выдам."
            # DOCX 3.0: абзац 33994
            ns_semyon "Для точности у нас как раз есть Девятка."
            # DOCX 3.0: абзац 33996
            ns_devola "Кто бы мог подумать, что мой слух пригодится сегодня даже без гитары."
            # DOCX 3.0: абзац 33997
            ns_semyon "А инструмент целым и невредимым отлежался в чехле."
            # DOCX 3.0: абзац 33998
            ns_devola "И пускай себе лежит дальше."
            # DOCX 3.0: абзац 33999
            "Она подошла к ближайшему дежурному и показала запись."
            # DOCX 3.0: абзац 34000
            ns_devola "Мы услышали сдвиг тона."
            # DOCX 3.0: абзац 34000
            ns_devola "Передай Девятке, пожалуйста, что я зафиксировала для него небольшое наблюдение."
            # DOCX 3.0: абзац 34001
            ns_pioneer "Хорошо."
            # DOCX 3.0: абзац 34002
            ns_semyon "К прибору не лезли, ничего не трогали."
            # DOCX 3.0: абзац 34002
            ns_semyon "Просто послушали."
            # DOCX 3.0: абзац 34004
            ns_pioneer "Понял."
            # DOCX 3.0: абзац 34005
            "Девола заложила карандаш между страницами."
            # DOCX 3.0: абзац 34006
            ns_devola "Завтра сверим с его записями."
            # DOCX 3.0: абзац 34006
            ns_devola "Может, прояснится, почему тон скачет."
            # DOCX 3.0: абзац 34007
            ns_semyon "А сегодня?"
            # DOCX 3.0: абзац 34009
            ns_devola "А сегодня я всё-таки хочу добраться до воды."
            # DOCX 3.0: абзац 34010
            "Я подхватил чехол, мы попрощались с дежурными и пошли к лодочной по разрешённой тропе."
            # DOCX 34011: Пауза
            # DOCX 34012: BG ext_boathouse_day
            $ ns_d1_time = "ДЕНЬ"
            hide ns_lit_caption
            hide ns_ed_frame
            hide black
            show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_day', 'ext_boathouse_day')) as ns_d1_bg zorder -10
            $ ns_v33_background = 'ext_boathouse_day'
            $ ns_v33_cg = None
            $ ns_room_ambience('ext_boathouse_day')
            $ renpy.with_statement(Dissolve(.75), always=True)
            # DOCX 34012: AMB ambience_boat_station_day
            $ ns_play_ambience('ambience_boat_station_day')
            # DOCX 3.0: абзац 34013
            "У лодочной Девола закрыла тетрадь."
            # DOCX 3.0: абзац 34014
            ns_devola "Всё, отчётность закрыта."
            # DOCX 3.0: абзац 34014
            ns_devola "Теперь можно обратно к музыке."
            # DOCX 3.0: абзац 34015
            ns_semyon "Без научных задач?"
            # DOCX 3.0: абзац 34016
            ns_devola "Строго без них."
            # DOCX 3.0: абзац 34017
            "Мы пошли вдоль берега."
    window auto
    # DOCX 34019: Пауза
    # DOCX 34020: MUSIC reflection_on_water
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 34020: SFX негромкий плеск воды у берега
    # DOCX 3.0: абзац 34021
    "Гул уже растворился в шуме воды."
    # DOCX 3.0: абзац 34021
    "Завёрнутая в платок антоновка оттягивала карман."
    # DOCX 3.0: абзац 34022
    ns_devola "Кстати, вечером нам всё-таки придётся выпить чаю."
    # DOCX 3.0: абзац 34023
    ns_semyon "С антоновкой?"
    # DOCX 3.0: абзац 34025
    ns_devola "Обязательно."
    # DOCX 3.0: абзац 34025
    ns_devola "Не зря же ты сегодня получил ею по лбу."
    # DOCX 3.0: абзац 34026
    ns_semyon "Надеюсь, хотя бы заварка обойдётся без телесных повреждений."
    # DOCX 3.0: абзац 34027
    "Мы свернули на дорожку вдоль лодочной станции."
    # DOCX 34028: HIDE Девола
    hide ns_d1_devola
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
    # DOCX 34028: JUMP V6D5_DEV_CROSS
    jump ns_lit_d5_devcross
