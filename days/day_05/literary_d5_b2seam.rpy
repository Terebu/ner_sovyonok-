# -*- coding: utf-8 -*-
label ns_lit_d5_b2seam:
    $ save_name = "D5-B2SEAM · Выбор у шва: черта на песке"
    $ ns_v611_scene = "D5-B2SEAM"
    $ ns_d1_scene_name = "Выбор у шва: черта на песке"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 28134: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 28134: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 28134: MUSIC just_think
    $ ns_play_music('just_think', loop=True, restart=False, fadein=2.0)
    # DOCX 28134: SHOW 2B
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(.5)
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
    # DOCX 3.0: абзац 28135
    "По дороге к лесному повороту я несколько раз перехватывал ручку термоса из пальцев в ладонь."
    # DOCX 3.0: абзац 28135
    "Ручка оказалась узкой, жёсткой и к повороту уже успела продавить на коже заметную красную полосу."
    # DOCX 3.0: абзац 28136
    "2B шла рядом, придерживая холщовую сумку сбоку, чтобы ткань не цеплялась за сухие ветки кустарника, торчавшие над тропой."
    # DOCX 3.0: абзац 28137
    ns_semyon "Надеюсь, сегодня нашему радио не захочется снова вступать в разговор."
    # DOCX 3.0: абзац 28138
    ns_twob "Стабилизатор должен держать фон."
    # DOCX 3.0: абзац 28138
    ns_twob "Перед ужином Белая собиралась проверить его работу."
    # DOCX 3.0: абзац 28139
    ns_semyon "Вот и славно."
    # DOCX 3.0: абзац 28139
    ns_semyon "Предпочитаю, чтобы единственным источником шума сегодня оказался термос, из которого наливают чай."
    # DOCX 3.0: абзац 28140
    "Она улыбнулась — коротко, одними уголками губ, но в плечах у неё заметно спало напряжение."
    # DOCX 3.0: абзац 28141
    "Вскоре за очередным изгибом между соснами показался знакомый поворот."
    # DOCX 3.0: абзац 28141
    "Возле плоского камня, на котором стоял корпус старого ВЭФа, нас уже ждали двое дежурных."
    # DOCX 3.0: абзац 28141
    "Один из них кивнул на приёмник."
    # DOCX 3.0: абзац 28142
    ns_pioneer "Индикатор зелёный."
    # DOCX 3.0: абзац 28142
    ns_pioneer "Иногда гудит погромче, потом снова затихает, но больше ничего странного не было."
    # DOCX 3.0: абзац 28143
    ns_twob "Понятно."
    # DOCX 3.0: абзац 28143
    ns_twob "Спасибо."
    # DOCX 3.0: абзац 28143
    ns_twob "Можете возвращаться в лагерь."
    # DOCX 3.0: абзац 28144
    "Дежурные переглянулись, кивнули и зашагали обратно по тропе."
    # DOCX 3.0: абзац 28145
    "Я подошёл к широкому пню в нескольких шагах от камня и поставил на него термос."
    # DOCX 3.0: абзац 28146
    ns_semyon "Пусть здесь постоит."
    # DOCX 3.0: абзац 28147
    "2B глянула на пень, проверила, устойчиво ли стоит термос, и сразу перевела взгляд на стабилизатор."
    # DOCX 3.0: абзац 28147
    "Зелёный огонёк горел ровно, не мигая."
    # DOCX 3.0: абзац 28147
    "Из деревянного корпуса тянулся знакомый низкий гул."
    # DOCX 28148: SFX негромкий гул работающего стабилизатора
    # DOCX 3.0: абзац 28149
    "Я посмотрел туда, где ещё утром между соснами проступала серая бетонная стена."
    # DOCX 3.0: абзац 28149
    "Сейчас там не было ничего, кроме обычного леса: утоптанная земля, кусты, редкие камни и сосновые иголки в песке."
    # DOCX 3.0: абзац 28150
    ns_semyon "Даже странно смотреть на это место после всего, что здесь было утром."
    # DOCX 3.0: абзац 28151
    ns_twob "Согласна."
    # DOCX 3.0: абзац 28152
    "Она прошла несколько шагов вдоль тропы, не спеша осматривая землю под ногами."
    # DOCX 3.0: абзац 28152
    "В этот момент гул стабилизатора стал ниже и заметно громче — вибрация отозвалась даже в подошвах."
    # DOCX 28153: SFX кратковременное усиление низкочастотного гула
    # DOCX 3.0: абзац 28154
    "Я резко обернулся к камню."
    # DOCX 3.0: абзац 28155
    ns_semyon "Слышала?"
    # DOCX 3.0: абзац 28156
    ns_twob "Да."
    # DOCX 3.0: абзац 28156
    ns_twob "Оставайся пока у пня."
    # DOCX 3.0: абзац 28157
    "Она присела у края тропы, где из-под сбитого мха проглядывал тонкий кабель."
    # DOCX 3.0: абзац 28157
    "Руками его не трогала — просто прикинула взглядом, как близко провод лежит к натоптанной колее."
    # DOCX 3.0: абзац 28158
    ns_twob "Кабель проходит слишком близко к краю."
    # DOCX 3.0: абзац 28158
    ns_twob "В сумерках кто-нибудь из дежурных может задеть его ногой."
    # DOCX 3.0: абзац 28159
    "Она поднялась и расстегнула холщовую сумку."
    # DOCX 3.0: абзац 28159
    "Достала кусочек белого мела, подошла к ровному участку утоптанного песка и уверенным движением провела поперёк дорожки отчётливую белую черту."
    # DOCX 3.0: абзац 28159
    "Один конец линии упёрся в край плоского камня, другой дошёл до выступающих корней сосны."
    # DOCX 3.0: абзац 28159
    "Мел вернулся обратно в сумку."
    # DOCX 3.0: абзац 28160
    ns_semyon "Новая граница?"
    # DOCX 3.0: абзац 28161
    ns_twob "Предосторожность."
    # DOCX 3.0: абзац 28161
    ns_twob "До самого места разрыва отсюда ещё несколько шагов."
    # DOCX 3.0: абзац 28161
    ns_twob "Не хочется, чтобы кто-то по невнимательности наступил на провод или подошёл ближе, чем нужно."
    # DOCX 3.0: абзац 28162
    "Она снова посмотрела на стабилизатор."
    # DOCX 3.0: абзац 28162
    "Гул выровнялся и стал тише, но 2B ещё несколько мгновений не отводила взгляда от зелёного огонька."
    # DOCX 3.0: абзац 28162
    "Пальцы её задержались на застёжке сумки, хотя та давно была закрыта."
    # DOCX 3.0: абзац 28163
    ns_twob "Семён, возможно, тебе стоит дежурить на другом участке."
    # DOCX 3.0: абзац 28164
    "Голос у неё звучал ровно, почти отчётно — слишком ровно для обычного предложения."
    # DOCX 3.0: абзац 28165
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 28166
    ns_twob "Утром показания менялись в зависимости от твоего положения."
    # DOCX 3.0: абзац 28166
    ns_twob "Пока мы не понимаем, как это работает, я не могу исключить, что шов снова отреагирует именно на тебя."
    # DOCX 3.0: абзац 28167
    "В этой сухой формулировке не было ни командирского нажима, ни желания отмахнуться."
    # DOCX 3.0: абзац 28167
    "Зато в том, как она держала подбородок и старалась смотреть на стабилизатор, а не мне в глаза, читалась простая, плохо спрятанная тревога — страх не успеть перехватить беду, если здесь снова что-то пойдёт не так."
    # DOCX 3.0: абзац 28168
    ns_semyon "А ты останешься здесь?"
    # DOCX 3.0: абзац 28169
    ns_twob "Если потребуется, попрошу Белую назначить мне другого напарника."
    # DOCX 3.0: абзац 28170
    "Я посмотрел на белую черту на песке."
    # DOCX 3.0: абзац 28170
    "Она провела её между нами и камнем, но сейчас казалось, что линия легла и между нами двумя."
    # DOCX 3.0: абзац 28170
    "Возвращаться в домик и сидеть там в четырёх стенах, пока остальные — и прежде всего она — продолжают держать этот поворот, совсем не хотелось."
    # DOCX 3.0: абзац 28170
    "Но и видеть, как она вжимает в себя тревогу из-за каждого моего шага рядом со швом, было тяжело."
    window hide
    menu:
        "Проверить тропу вместе":
            # DOCX 28171: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 28171: SET v6_b2_seam = "together"
            $ ns_edition_flags['v6_b2_seam'] = "together"
            # DOCX 3.0: абзац 28172
            ns_semyon "Нет."
            # DOCX 3.0: абзац 28172
            ns_semyon "Давай останемся вдвоём."
            # DOCX 3.0: абзац 28173
            "2B быстро повернулась ко мне."
            # DOCX 3.0: абзац 28174
            ns_twob "Ты уверен?"
            # DOCX 3.0: абзац 28175
            ns_semyon "Уверен."
            # DOCX 3.0: абзац 28175
            ns_semyon "Не собираюсь сваливать на тебя весь ночной караул, а сам отсиживаться в домике и гадать, что здесь происходит."
            # DOCX 3.0: абзац 28176
            "Я кивнул на белую линию на песке."
            # DOCX 3.0: абзац 28177
            ns_semyon "Будем держать дистанцию."
            # DOCX 3.0: абзац 28177
            ns_semyon "Если фон снова поплывёт или гул усилится — отойдём вместе и сразу предупредим Белую."
            # DOCX 3.0: абзац 28178
            "2B несколько секунд молча смотрела на меня, оценивая не столько аргумент, сколько мою готовность не лезть вперёд сломя голову."
            # DOCX 3.0: абзац 28179
            ns_twob "При условии, что ты не подходишь к оборудованию без необходимости."
            # DOCX 3.0: абзац 28180
            ns_semyon "Договорились."
            # DOCX 3.0: абзац 28181
            "Она перевела взгляд на отрезок тропы, ведущий обратно в сторону лагеря."
            # DOCX 3.0: абзац 28182
            ns_twob "Тогда пройдём до ближайшей сосны и проверим края дорожки."
            # DOCX 3.0: абзац 28182
            ns_twob "Дальше нашего участка не пойдём."
            # DOCX 3.0: абзац 28183
            "Я поравнялся с ней."
            # DOCX 3.0: абзац 28183
            "Мы не спеша прошли вдоль тропы, осматривая обочины."
            # DOCX 3.0: абзац 28183
            "Возле торчащего корня 2B наклонилась и отбросила в сторону сухую ветку, о которую легко было споткнуться в темноте следующей смене."
            # DOCX 3.0: абзац 28183
            "Когда мы вернулись к пню, стабилизатор продолжал тянуть прежний ровный, негромкий гул."
            # DOCX 3.0: абзац 28184
            "2B остановилась рядом и выдохнула свободнее."
            # DOCX 3.0: абзац 28185
            ns_twob "Знаешь, мне правда важно, что ты не пытаешься переложить всё на остальных."
            # DOCX 3.0: абзац 28186
            ns_semyon "Мы же не ради этого договаривались держаться вместе."
            # DOCX 3.0: абзац 28187
            "На этот раз она улыбнулась без всякой настороженности."
            # DOCX 3.0: абзац 28188
            ns_twob "Хорошо."
            # DOCX 3.0: абзац 28188
            ns_twob "Тогда этой договорённости и будем держаться дальше."
        "Оставить 2B на посту":
            # DOCX 28189: SET v6_b2_seam = "guard"
            $ ns_edition_flags['v6_b2_seam'] = "guard"
            # DOCX 3.0: абзац 28190
            "Я посмотрел на ровный зелёный огонёк на корпусе ВЭФа."
            # DOCX 3.0: абзац 28191
            ns_semyon "Наверное, ты права."
            # DOCX 3.0: абзац 28191
            ns_semyon "Если моё присутствие и правда сдвигает показания, лучше мне здесь подолгу не торчать."
            # DOCX 3.0: абзац 28192
            ns_twob "Это разумная мера предосторожности."
            # DOCX 3.0: абзац 28193
            ns_semyon "Значит, в ночном обходе этого участка я участвовать не буду."
            # DOCX 3.0: абзац 28193
            ns_semyon "Не хочу, чтобы тебе приходилось рисковать или дёргаться лишний раз из-за меня."
            # DOCX 3.0: абзац 28194
            "Она поправила ремень сумки на плече."
            # DOCX 3.0: абзац 28195
            ns_twob "Хорошо."
            # DOCX 3.0: абзац 28195
            ns_twob "Я возьму наблюдение за этим поворотом на себя."
            # DOCX 3.0: абзац 28195
            ns_twob "Попрошу Белую поставить со мной другого напарника."
            # DOCX 3.0: абзац 28196
            "Я кивнул."
            # DOCX 3.0: абзац 28197
            ns_semyon "Только одна здесь не оставайся."
            # DOCX 3.0: абзац 28198
            ns_twob "Разумеется."
            # DOCX 3.0: абзац 28198
            ns_twob "Правила дежурства никто не отменял."
            # DOCX 3.0: абзац 28199
            "Она снова опустила взгляд на меловую черту."
            # DOCX 3.0: абзац 28199
            "Тишина между нами стала заметно холоднее, чем пять минут назад."
            # DOCX 3.0: абзац 28200
            ns_semyon "Надеюсь, ты не думаешь, что я просто решил слинять от дежурства."
            # DOCX 3.0: абзац 28201
            "2B тут же повернулась ко мне."
            # DOCX 3.0: абзац 28202
            ns_twob "Нет."
            # DOCX 3.0: абзац 28202
            ns_twob "Ты согласился снизить риск, когда это действительно имеет смысл."
            # DOCX 3.0: абзац 28202
            ns_twob "В этом нет ничего постыдного."
            # DOCX 3.0: абзац 28203
            ns_semyon "Спасибо."
            # DOCX 3.0: абзац 28204
            ns_twob "До конца нашей смены остаёмся здесь вместе."
            # DOCX 3.0: абзац 28204
            ns_twob "Потом вернёмся в лагерь и сразу обсудим замену с Белой."
            # DOCX 3.0: абзац 28205
            ns_semyon "Хорошо."
            # DOCX 3.0: абзац 28206
            "Она отошла на пару шагов в сторону, чтобы лучше просматривать оба направления тропы."
            # DOCX 3.0: абзац 28206
            "Я остался стоять у пня."
            # DOCX 3.0: абзац 28206
            "Разговор вышел суше, чем хотелось бы, но спорить с её тревогой я сейчас не стал."
        "Проверить черту, держась за руки":
            # DOCX 28207: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 28207: SET v6_b2_seam = "step"
            $ ns_edition_flags['v6_b2_seam'] = "step"
            # DOCX 3.0: абзац 28208
            "Я посмотрел на белую черту, перечеркнувшую песок."
            # DOCX 3.0: абзац 28209
            ns_semyon "А если проверим небольшой отрезок прямо сейчас?"
            # DOCX 3.0: абзац 28210
            "2B нахмурилась."
            # DOCX 3.0: абзац 28211
            ns_twob "Семён…"
            # DOCX 3.0: абзац 28212
            ns_semyon "Не сам разрыв."
            # DOCX 3.0: абзац 28212
            ns_semyon "Всего один шаг за твою отметку."
            # DOCX 3.0: абзац 28212
            ns_semyon "До места, где утром стояла стена, всё равно останется приличный запас."
            # DOCX 3.0: абзац 28213
            "Она перевела взгляд на землю за меловой линией, взвешивая риски."
            # DOCX 3.0: абзац 28214
            ns_twob "Один шаг."
            # DOCX 3.0: абзац 28214
            ns_twob "К оборудованию не подходим и ничего не трогаем."
            # DOCX 3.0: абзац 28214
            ns_twob "Если фон дрогнет — сразу отступаем."
            # DOCX 3.0: абзац 28215
            "Я протянул ей правую руку."
            # DOCX 3.0: абзац 28216
            ns_semyon "Тогда вместе?"
            # DOCX 3.0: абзац 28217
            "Она посмотрела на мою ладонь, потом мне в глаза."
            # DOCX 3.0: абзац 28218
            ns_twob "Вместе."
            # DOCX 3.0: абзац 28219
            "Её пальцы легли в мою руку — прохладные, но уверенные."
            # DOCX 3.0: абзац 28219
            "Мы подошли к самой линии, я дождался, пока она поравняется со мной, и посмотрел под ноги."
            # DOCX 3.0: абзац 28219
            "Одновременно сделали один шаг за белую черту, оставаясь на лагерной стороне, далеко от провода."
            # DOCX 3.0: абзац 28220
            "Я поднял голову."
            # DOCX 3.0: абзац 28220
            "Между стволами сосен зеленел всё тот же обычный лес."
            # DOCX 3.0: абзац 28220
            "Стабилизатор гудел ровно."
            # DOCX 3.0: абзац 28220
            "Зелёный индикатор горел без единого сбоя."
            # DOCX 3.0: абзац 28221
            ns_semyon "Пока тихо."
            # DOCX 3.0: абзац 28222
            ns_twob "Да."
            # DOCX 3.0: абзац 28222
            ns_twob "Дальше не идём."
            # DOCX 28223: SFX внезапный шелест кустарника
            # DOCX 3.0: абзац 28224
            "В стороне резко зашуршали ветки."
            # DOCX 3.0: абзац 28224
            "Я вздрогнул и раньше, чем успел подумать, потянул её за руку назад."
            # DOCX 3.0: абзац 28224
            "2B отступила в тот же миг, без сопротивления, в такт моему движению."
            # DOCX 3.0: абзац 28224
            "Мы снова оказались по безопасную сторону меловой черты."
            # DOCX 3.0: абзац 28225
            "Она всмотрелась в кусты."
            # DOCX 3.0: абзац 28225
            "Несколько веток качались от порыва ветра — больше в зарослях никто не двигался."
            # DOCX 3.0: абзац 28226
            ns_semyon "Извини."
            # DOCX 3.0: абзац 28226
            ns_semyon "Рефлекс."
            # DOCX 3.0: абзац 28227
            "2B обернулась ко мне, и в её взгляде мелькнуло тихое удивление."
            # DOCX 3.0: абзац 28228
            ns_twob "Знакомое явление."
            # DOCX 3.0: абзац 28229
            "Я опустил глаза на наши руки и разжал пальцы, чтобы не сжимать её ладонь так крепко."
            # DOCX 3.0: абзац 28230
            ns_semyon "Ну что, держится?"
            # DOCX 3.0: абзац 28231
            "2B снова посмотрела на стабилизатор."
            # DOCX 3.0: абзац 28232
            ns_twob "Сейчас держится."
            # DOCX 3.0: абзац 28232
            ns_twob "Но одной короткой проверки мало, чтобы считать этот поворот безопасным."
            # DOCX 3.0: абзац 28233
            ns_semyon "Значит, правила Белой остаются в силе?"
            # DOCX 3.0: абзац 28234
            ns_twob "Без изменений."
            # DOCX 3.0: абзац 28235
            "Она бережно отпустила мою руку и поправила ремень холщовой сумки."
            # DOCX 3.0: абзац 28236
            ns_twob "И на сегодня больше никаких проверок."
            # DOCX 3.0: абзац 28237
            ns_semyon "Обещаю."
    window auto
    # DOCX 28239: Пауза
    # DOCX 3.0: абзац 28240
    "Оставшееся время смены мы провели возле пня, откуда хорошо просматривались и лесная дорожка, и камень со стабилизатором."
    # DOCX 3.0: абзац 28240
    "Гул корпуса больше не скакал."
    # DOCX 3.0: абзац 28240
    "Где-то высоко в кронах перекликались птицы, а ветер перекатывал по песку сухие сосновые иголки."
    # DOCX 3.0: абзац 28241
    "Я покосился на термос."
    # DOCX 3.0: абзац 28242
    ns_semyon "Чай, наверное, уже остыл."
    # DOCX 3.0: абзац 28243
    ns_twob "В хорошем термосе должен оставаться горячим."
    # DOCX 3.0: абзац 28244
    ns_semyon "А плюшки?"
    # DOCX 3.0: абзац 28245
    "Она приложила ладонь к боку холщовой сумки."
    # DOCX 3.0: абзац 28246
    ns_twob "Целы и на месте."
    # DOCX 3.0: абзац 28247
    ns_semyon "Приятно знать, что хотя бы за некоторые вещи сегодня можно не переживать."
    # DOCX 3.0: абзац 28248
    "Она улыбнулась."
    # DOCX 28249: Пауза
    # DOCX 28250: SFX приближающиеся шаги по лесной тропинке
    # DOCX 3.0: абзац 28251
    "Со стороны лагеря между деревьями показалась следующая пара дежурных."
    # DOCX 3.0: абзац 28251
    "2B шагнула им навстречу и указала на белую черту на песке."
    # DOCX 3.0: абзац 28252
    ns_twob "Оборудование работает штатно, индикатор зелёный."
    # DOCX 3.0: абзац 28252
    ns_twob "В начале нашей смены гул ненадолго усилился, потом вернулся в норму."
    # DOCX 3.0: абзац 28253
    "Один из пионеров посмотрел под ноги на меловую линию."
    # DOCX 3.0: абзац 28254
    ns_pioneer "За неё не заходить?"
    # DOCX 3.0: абзац 28255
    ns_twob "Да."
    # DOCX 3.0: абзац 28255
    ns_twob "Наблюдайте отсюда."
    # DOCX 3.0: абзац 28255
    ns_twob "Под мхом проходит кабель, поэтому ближе к камню лучше не подходить."
    # DOCX 3.0: абзац 28256
    ns_pioneer "Понял, учтём."
    # DOCX 3.0: абзац 28257
    "2B дождалась, пока оба займут места у пня, и вернулась ко мне."
    # DOCX 3.0: абзац 28258
    ns_twob "Теперь можем идти."
    # DOCX 3.0: абзац 28259
    "Я подхватил термос правой рукой."
    # DOCX 3.0: абзац 28259
    "Она проверила застёжку холщовой сумки и перекинула ремень поудобнее."
    # DOCX 3.0: абзац 28260
    ns_semyon "Ну что, поищем место, где можно наконец выпить этот чай?"
    # DOCX 3.0: абзац 28261
    "2B посмотрела на тропу, ведущую обратно к лагерю."
    # DOCX 3.0: абзац 28262
    ns_twob "Думаю, мы его заслужили."
    # DOCX 3.0: абзац 28263
    "Я улыбнулся."
    # DOCX 3.0: абзац 28263
    "Оставив стабилизатор под присмотром новой смены, мы зашагали обратно в лагерь."
    # DOCX 28264: HIDE 2B
    hide ns_d1_twob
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
    # DOCX 28264: JUMP V6D5_B2_CROSS
    jump ns_lit_d5_b2cross
