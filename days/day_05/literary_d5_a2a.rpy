# -*- coding: utf-8 -*-
label ns_lit_d5_a2a:
    $ save_name = "D5-A2A · Яблочный сад и честная игра"
    $ ns_v611_scene = "D5-A2A"
    $ ns_d1_scene_name = "Яблочный сад и честная игра"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 29767: BG ext_apple_orchard_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_apple_orchard_day', 'ext_apple_orchard_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_apple_orchard_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_apple_orchard_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29767: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 29767: MUSIC so_good_to_be_careless
    $ ns_play_music('so_good_to_be_careless', loop=True, restart=False, fadein=2.0)
    # DOCX 29767: SHOW A2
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
    # DOCX 3.0: абзац 29768
    "В старом саду трава местами вымахала почти по колено."
    # DOCX 3.0: абзац 29768
    "Ветви яблонь тяжело прогнулись под спелыми плодами, а из земли у самых стволов вылезали узловатые корни."
    # DOCX 3.0: абзац 29768
    "A2 свернула с основной тропы и пошла к ближней яблоне."
    # DOCX 3.0: абзац 29768
    "Я шагал следом, придерживая правой рукой карман шорт, чтобы не вывалилось яблоко, которое она сунула мне ещё на площади."
    if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "distance":
        if ns_edition_flags.get('v6_closeness', 0) >= 1:
            # DOCX 3.0: абзац 29770
            "A2 остановилась под деревом и оглянулась."
            # DOCX 3.0: абзац 29771
            ns_a2 "Не отставай."
            # DOCX 3.0: абзац 29771
            ns_a2 "Тут есть одно тихое место."
            # DOCX 3.0: абзац 29772
            ns_semyon "Часто сюда ходишь?"
            # DOCX 3.0: абзац 29773
            ns_a2 "Бывает."
            # DOCX 3.0: абзац 29773
            ns_a2 "Когда хочется посидеть без лишней болтовни."
            # DOCX 3.0: абзац 29774
            "Я сбавил шаг."
            # DOCX 3.0: абзац 29775
            ns_semyon "Надеюсь, сегодня болтовня не считается лишней?"
            # DOCX 3.0: абзац 29776
            "Она глянула на меня через плечо."
            # DOCX 3.0: абзац 29777
            ns_a2 "Сегодня можешь говорить."
            # DOCX 3.0: абзац 29778
            ns_semyon "Щедро."
            # DOCX 3.0: абзац 29779
            "Уголки её губ коротко дрогнули в усмешке."
        else:
            # DOCX 3.0: абзац 29781
            "A2 остановилась у ствола и кивнула под ноги, на толстый корень в траве."
            # DOCX 3.0: абзац 29782
            ns_a2 "Смотри, куда наступаешь."
            # DOCX 3.0: абзац 29783
            "Я аккуратно перешагнул."
            # DOCX 3.0: абзац 29784
            ns_semyon "Спасибо."
            # DOCX 3.0: абзац 29785
            "Она дождалась, пока я пройду, и двинулась дальше, держа между нами привычные пару шагов."
            # DOCX 3.0: абзац 29785
            "Я не стал лезть вперёд и сокращать дистанцию."
            # DOCX 3.0: абзац 29785
            "В конце концов, уже сам факт, что она позвала прогуляться вдвоём, дорогого стоил."
    elif (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "romance":
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 29787
            "A2 перехватила низкую ветку, пропуская меня вперёд."
            # DOCX 3.0: абзац 29788
            ns_a2 "Осторожнее."
            # DOCX 3.0: абзац 29788
            ns_a2 "Не хватало ещё, чтобы ты испортил свою причёску."
            # DOCX 3.0: абзац 29789
            "Я пригнулся и проскользнул под листьями."
            # DOCX 3.0: абзац 29790
            ns_semyon "Неужели тебе нравится моя причёска?"
            # DOCX 3.0: абзац 29791
            "Она отпустила ветку."
            # DOCX 3.0: абзац 29792
            ns_a2 "Иногда даже ты выглядишь вполне сносно."
            # DOCX 3.0: абзац 29793
            ns_semyon "Только иногда?"
            # DOCX 3.0: абзац 29794
            ns_a2 "Не вынуждай меня пересматривать статистику."
            # DOCX 3.0: абзац 29795
            "Я рассмеялся."
            # DOCX 3.0: абзац 29795
            "Она поравнялась со мной и улыбнулась."
        else:
            # DOCX 3.0: абзац 29797
            "A2 приподняла свисавшую над тропой ветку."
            # DOCX 3.0: абзац 29798
            ns_a2 "Проходи."
            # DOCX 3.0: абзац 29799
            "Я пригнулся, стараясь не задеть плечом листву."
            # DOCX 3.0: абзац 29800
            ns_semyon "Спасибо, Ашечка."
            # DOCX 3.0: абзац 29801
            "Она покосилась на меня."
            # DOCX 3.0: абзац 29802
            ns_a2 "Не привыкай."
            # DOCX 3.0: абзац 29802
            ns_a2 "Следующую держишь сам."
            # DOCX 3.0: абзац 29803
            ns_semyon "Замётано."
            # DOCX 3.0: абзац 29804
            "У соседней яблони я честно придержал ветку правой рукой, пропуская её вперёд."
            # DOCX 3.0: абзац 29805
            ns_a2 "Гляди-ка."
            # DOCX 3.0: абзац 29805
            ns_a2 "Быстро учишься."
    else:
        # DOCX 3.0: абзац 29807
        "A2 остановилась под ветвями и задрала голову."
        # DOCX 3.0: абзац 29808
        ns_a2 "Неплохо налились."
        # DOCX 3.0: абзац 29809
        "Я тоже посмотрел вверх."
        # DOCX 3.0: абзац 29810
        ns_semyon "Ты сюда за яблоками шла или за реваншем в карты?"
        # DOCX 3.0: абзац 29811
        "Она хлопнула ладонью по карману юбки, где угадывались ровные грани колоды."
        # DOCX 3.0: абзац 29812
        ns_a2 "Одно другому вообще не мешает."
        # DOCX 3.0: абзац 29813
        ns_semyon "Здравый подход."
        # DOCX 3.0: абзац 29814
        ns_a2 "Особенно если опять проиграешь."
        # DOCX 3.0: абзац 29814
        ns_a2 "Хоть будет чем заесть обиду."
        # DOCX 3.0: абзац 29815
        ns_semyon "Рано ты начала праздновать."
        # DOCX 3.0: абзац 29816
        "Она усмехнулась."
    # DOCX 29818: Пауза
    # DOCX 3.0: абзац 29819
    "Мы вышли к раскидистой яблоне неподалёку от облезлой садовой скамейки."
    # DOCX 3.0: абзац 29819
    "Высоко на одной из верхних веток висело крупное, налитое красное яблоко."
    # DOCX 3.0: абзац 29819
    "Я прищурился, глядя вверх."
    # DOCX 3.0: абзац 29820
    ns_semyon "Вот это выглядит особенно прилично."
    # DOCX 3.0: абзац 29821
    "A2 проследила за моим взглядом."
    # DOCX 3.0: абзац 29822
    ns_a2 "Хочешь достать?"
    # DOCX 3.0: абзац 29823
    ns_semyon "А почему бы и нет?"
    # DOCX 3.0: абзац 29824
    "Она прикинула высоту ветки и перевела взгляд на меня."
    # DOCX 3.0: абзац 29825
    ns_a2 "Давай на спор."
    # DOCX 3.0: абзац 29825
    ns_a2 "Кто первым снимет именно это яблоко, тот сегодня не тасует карты."
    # DOCX 3.0: абзац 29826
    ns_semyon "Только играем честно."
    # DOCX 3.0: абзац 29827
    ns_a2 "Это ещё что значит?"
    # DOCX 3.0: абзац 29828
    ns_semyon "Никаких прыжков на два метра в высоту и прочих боевых бонусов андроида."
    # DOCX 3.0: абзац 29829
    "Она рассмеялась."
    # DOCX 3.0: абзац 29830
    ns_a2 "Ладно."
    # DOCX 3.0: абзац 29830
    ns_a2 "Ноги от земли не отрываем."
    # DOCX 3.0: абзац 29831
    ns_semyon "Вот теперь всё по-честному."
    # DOCX 3.0: абзац 29832
    "Я шагнул ближе к стволу и вытянулся с поднятой правой рукой."
    # DOCX 3.0: абзац 29832
    "До ветки оставалось ещё с полметра — пришлось встать на самые носки."
    # DOCX 3.0: абзац 29832
    "A2 сложила руки на груди и с явным удовольствием наблюдала за представлением."
    # DOCX 3.0: абзац 29833
    ns_a2 "Ну как успехи?"
    # DOCX 3.0: абзац 29834
    ns_semyon "Сейчас, только найду правильную точку опоры."
    # DOCX 3.0: абзац 29835
    "Я шагнул в сторону, рассчитывая дотянуться хотя бы до кончика ветки."
    # DOCX 3.0: абзац 29835
    "Подошва сразу попала на скользкий корень, спрятанный в высокой траве."
    # DOCX 3.0: абзац 29835
    "Нога поехала, и земля ушла из-под меня."
    # DOCX 3.0: абзац 29836
    ns_semyon "Чёрт!"
    # DOCX 29837: SFX шорох травы, глухой звук падения
    # DOCX 3.0: абзац 29838
    "Я рухнул в траву, в последний миг успев завалиться на правый бок, чтобы не ударить левое запястье."
    # DOCX 3.0: абзац 29838
    "A2 сразу шагнула ко мне."
    # DOCX 3.0: абзац 29839
    ns_a2 "Живой?"
    # DOCX 3.0: абзац 29840
    "Я пошевелил ногой и глянул на левую руку: пластырь держался на месте."
    # DOCX 3.0: абзац 29841
    ns_semyon "Вроде цел."
    # DOCX 3.0: абзац 29842
    "В этот самый миг с соседней ветки сорвалось яблоко."
    # DOCX 29843: SFX негромкий удар яблока о землю
    # DOCX 3.0: абзац 29844
    "Оно глухо стукнулось в траву прямо у моего колена."
    # DOCX 3.0: абзац 29844
    "Я уставился на него, потом задрал голову — наше призовое яблоко по-прежнему спокойно висело наверху."
    # DOCX 3.0: абзац 29845
    ns_semyon "Засчитывается?"
    # DOCX 3.0: абзац 29846
    "A2 перевела взгляд с упавшего плода на верхнюю ветку."
    # DOCX 3.0: абзац 29847
    ns_a2 "Нет."
    # DOCX 3.0: абзац 29848
    ns_semyon "Но оно же само ко мне пришло!"
    # DOCX 3.0: абзац 29849
    "Она рассмеялась."
    # DOCX 3.0: абзац 29850
    ns_a2 "Просто пожалело тебя."
    # DOCX 3.0: абзац 29851
    "Я поднял яблоко правой рукой и покрутил — один бок оказался прилично отбит."
    # DOCX 3.0: абзац 29852
    ns_semyon "Даже утешительный приз и тот бракованный."
    # DOCX 3.0: абзац 29853
    "Я отложил его под ствол и проверил карман шорт: яблоко с площади благополучно пережило моё приземление."
    # DOCX 3.0: абзац 29853
    "Тем временем A2 подобрала в траве длинную сухую палку."
    # DOCX 3.0: абзац 29853
    "Я поднялся, опёршись правой рукой о колено, и отступил на пару шагов."
    # DOCX 3.0: абзац 29854
    ns_semyon "А вспомогательный инвентарь правилами разрешён?"
    # DOCX 3.0: абзац 29855
    ns_a2 "Про палки уговора не было."
    # DOCX 3.0: абзац 29856
    "Она подняла палку и аккуратно толкнула ветку рядом с красным яблоком."
    # DOCX 3.0: абзац 29856
    "Плод качнулся, но удержался."
    # DOCX 3.0: абзац 29856
    "A2 перехватила палку поудобнее и поддела ветку ещё раз."
    # DOCX 29857: SFX шелест ветвей
    # DOCX 3.0: абзац 29858
    "Яблоко оторвалось и мягко шлёпнулось в высокую траву."
    # DOCX 3.0: абзац 29858
    "A2 опустила палку, подошла и подняла трофей."
    # DOCX 3.0: абзац 29859
    ns_a2 "Чистая победа."
    # DOCX 3.0: абзац 29860
    "Я перевёл взгляд с яблока на проклятый корень в траве."
    # DOCX 3.0: абзац 29861
    ns_semyon "Требую пересмотра регламента."
    # DOCX 3.0: абзац 29862
    "A2 отбросила палку обратно к стволу."
    # DOCX 3.0: абзац 29863
    ns_a2 "Поздно."
    # DOCX 3.0: абзац 29863
    ns_a2 "Тасуешь ты."
    # DOCX 3.0: абзац 29864
    "Она снова рассмеялась, заметив налипшую на мои шорты траву."
    # DOCX 3.0: абзац 29865
    ns_a2 "И отряхнись."
    # DOCX 3.0: абзац 29865
    ns_a2 "А то уже сам на часть газона смахиваешь."
    # DOCX 3.0: абзац 29866
    "Я оглядел себя и смахнул правой ладонью сухие травинки."
    # DOCX 3.0: абзац 29867
    ns_semyon "Зато ноги от земли я оторвал исключительно по независящим от меня обстоятельствам."
    # DOCX 3.0: абзац 29868
    ns_a2 "Да уж, я видела."
    # DOCX 29869: Пауза
    # DOCX 3.0: абзац 29870
    "Мы перебрались к старой садовой скамейке под яблоней."
    # DOCX 3.0: абзац 29870
    "A2 смахнула с досок сухие листья и положила добытое яблоко на край."
    # DOCX 3.0: абзац 29870
    "Я сел, оставив между нами ровное место под карты."
    # DOCX 3.0: абзац 29870
    "Она вытянула из кармана юбки потёртую колоду и протянула мне."
    # DOCX 3.0: абзац 29871
    ns_a2 "Отрабатывай проигрыш."
    # DOCX 3.0: абзац 29872
    ns_semyon "Да уж."
    # DOCX 3.0: абзац 29872
    ns_semyon "А начиналось всё с мирной прогулки."
    # DOCX 3.0: абзац 29873
    "Я положил колоду на доски, придерживая её кончиками пальцев левой руки, и начал аккуратно перекладывать небольшими стопками правой, чтобы не нагружать запястье."
    # DOCX 3.0: абзац 29873
    "A2 тем временем вытерла яблоко чистым платком, достала складной нож, ловко разрезала плод на две неравные половины и сразу сложила лезвие."
    # DOCX 3.0: абзац 29873
    "Одну половинку она протянула мне."
    # DOCX 3.0: абзац 29874
    ns_semyon "Делишься призом?"
    # DOCX 3.0: абзац 29875
    ns_a2 "Ага."
    # DOCX 3.0: абзац 29875
    ns_a2 "Заслужил хотя бы за артистизм."
    # DOCX 3.0: абзац 29876
    "Я закончил тасовать, положил колоду между нами и взял яблоко правой рукой."
    # DOCX 3.0: абзац 29877
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 29878
    "Я откусил — яблоко и правда оказалось сочным и сладким."
    # DOCX 3.0: абзац 29878
    "A2 устроилась на другом краю скамейки и попробовала свою половину."
    # DOCX 3.0: абзац 29879
    ns_a2 "Ну что, Семён, на этот раз без жалоб на мои методы игры?"
    # DOCX 3.0: абзац 29880
    "Я глянул на аккуратно выровненную колоду."
    # DOCX 3.0: абзац 29881
    ns_semyon "Посмотрим ещё, насколько честно ты собираешься играть."
    # DOCX 3.0: абзац 29882
    "Она улыбнулась, накрыла колоду ладонью, но раздавать пока не стала."
    jump ns_lit_d5_a2b
