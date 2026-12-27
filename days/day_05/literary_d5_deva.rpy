# -*- coding: utf-8 -*-
label ns_lit_d5_deva:
    $ save_name = "D5-DEVA · Песня, которую не нужно заслуживать"
    $ ns_v611_scene = "D5-DEVA"
    $ ns_d1_scene_name = "Песня, которую не нужно заслуживать"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 33547: BG ext_apple_orchard_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_apple_orchard_day', 'ext_apple_orchard_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_apple_orchard_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_apple_orchard_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 33547: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 33547: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 33547: MUSIC get_to_know_me_better
    $ ns_play_music('get_to_know_me_better', loop=True, restart=False, fadein=2.0)
    # DOCX 33547: SHOW Девола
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
    # DOCX 3.0: абзац 33548
    "Захватив из домика гитару, мы свернули в старый яблоневый сад."
    # DOCX 3.0: абзац 33548
    "Девола несла чехол на плече и по дороге то и дело задирала голову к веткам."
    # DOCX 3.0: абзац 33548
    "Возле одной из раскидистых яблонь она резко затормозила."
    # DOCX 3.0: абзац 33549
    ns_devola "О, кажется, нашла!"
    # DOCX 3.0: абзац 33550
    "Я проследил за её взглядом."
    # DOCX 3.0: абзац 33550
    "В густой листве прятались несколько крупных зелёных яблок."
    # DOCX 3.0: абзац 33551
    ns_devola "Вон то, прямо у развилки."
    # DOCX 3.0: абзац 33551
    ns_devola "Дотянешься?"
    # DOCX 3.0: абзац 33552
    "Я шагнул ближе и прикинул высоту."
    # DOCX 3.0: абзац 33553
    ns_semyon "Оно же насквозь зелёное."
    # DOCX 3.0: абзац 33554
    ns_devola "Семён, оно зелёное, потому что это антоновка."
    # DOCX 3.0: абзац 33555
    ns_semyon "А я уж решил, ты проверяешь мой порог выносливости на кислоту."
    # DOCX 3.0: абзац 33556
    "Девола рассмеялась."
    # DOCX 3.0: абзац 33556
    "Скинув чехол с плеча, она бережно уложила его на сухую скамейку поблизости."
    # DOCX 3.0: абзац 33557
    ns_devola "Давай."
    # DOCX 3.0: абзац 33557
    ns_devola "Пока яблоко само не передумало."
    # DOCX 3.0: абзац 33558
    "Я встал под веткой и потянулся вверх правой рукой."
    # DOCX 3.0: абзац 33558
    "Кончики пальцев уже коснулись гладкого бока — но стоило мне пошевелить ветку, как плод вероломно сорвался сам."
    # DOCX 33559: SFX шелест ветвей
    # DOCX 3.0: абзац 33560
    "Яблоко звонко щёлкнуло меня прямо по лбу и шлёпнулось в траву."
    # DOCX 3.0: абзац 33561
    ns_semyon "Вот ведь зараза!"
    # DOCX 3.0: абзац 33562
    "Девола прижала ладонь ко рту, но через секунду уже хохотала в голос."
    # DOCX 3.0: абзац 33563
    ns_devola "Ты живой?"
    # DOCX 3.0: абзац 33564
    "Я потёр лоб правой рукой."
    # DOCX 3.0: абзац 33565
    ns_semyon "Похоже, раунд за антоновкой."
    # DOCX 3.0: абзац 33566
    "Она подошла и подобрала трофей из травы."
    # DOCX 3.0: абзац 33567
    ns_devola "Зато добыл."
    # DOCX 3.0: абзац 33568
    ns_semyon "Предпочёл бы менее контактный способ сбора урожая."
    # DOCX 3.0: абзац 33569
    "Она покрутила яблоко в пальцах и тщательно протёрла его носовым платком."
    # DOCX 3.0: абзац 33570
    ns_devola "Целёхонькое."
    # DOCX 3.0: абзац 33570
    ns_devola "Даже бочок не помялся."
    # DOCX 3.0: абзац 33571
    ns_semyon "Рад, что хотя бы один участник столкновения отделался без последствий."
    # DOCX 3.0: абзац 33572
    "Она снова рассмеялась."
    # DOCX 3.0: абзац 33573
    ns_devola "Попробуешь?"
    # DOCX 3.0: абзац 33574
    ns_semyon "После такого близкого знакомства — обязан."
    # DOCX 3.0: абзац 33574
    ns_semyon "Только потом придётся запить ведром чая."
    # DOCX 3.0: абзац 33575
    "Девола откусила кусочек и тут же зажмурилась."
    # DOCX 3.0: абзац 33576
    ns_semyon "Ну как?"
    # DOCX 3.0: абзац 33577
    ns_devola "Кислое."
    # DOCX 3.0: абзац 33578
    ns_semyon "Кто бы мог подумать."
    # DOCX 3.0: абзац 33579
    "Она протянула яблоко мне."
    # DOCX 3.0: абзац 33579
    "Я честно откусил и мгновенно сморщился."
    # DOCX 3.0: абзац 33580
    ns_devola "Вот теперь мы на одной волне."
    # DOCX 3.0: абзац 33581
    ns_semyon "Предлагаю отложить его к чаю."
    # DOCX 3.0: абзац 33581
    ns_semyon "Желательно неприлично сладкому."
    # DOCX 3.0: абзац 33582
    "Она аккуратно завернула яблоко в платок."
    # DOCX 3.0: абзац 33583
    ns_devola "Договорились."
    # DOCX 33584: Пауза
    # DOCX 3.0: абзац 33585
    "Мы вернулись к скамейке."
    # DOCX 3.0: абзац 33585
    "Девола сдвинула чехол с гитарой на край досок, освобождая место."
    # DOCX 3.0: абзац 33585
    "Я сел, оперевшись правой ладонью о сиденье, и поправил пластырь на левом запястье."
    # DOCX 3.0: абзац 33585
    "Девола устроилась рядом."
    # DOCX 3.0: абзац 33586
    ns_devola "Кстати, как спалось?"
    # DOCX 3.0: абзац 33587
    ns_semyon "На удивление хорошо."
    # DOCX 3.0: абзац 33587
    ns_semyon "Даже выспался."
    # DOCX 3.0: абзац 33588
    ns_devola "Вот и отлично."
    # DOCX 3.0: абзац 33588
    ns_devola "Значит, сегодня мне не придётся расталкивать сонного слушателя."
    # DOCX 3.0: абзац 33589
    ns_semyon "Это ещё зависит от репертуара."
    # DOCX 3.0: абзац 33590
    "Она скосила взгляд на гитарный чехол."
    # DOCX 3.0: абзац 33591
    ns_devola "Сейчас и проверим."
    if (('romance' if ns_edition_flags.get('day3_devola_listen', -1) == 0 else 'friendship')) == "romance":
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 33593
            "Девола положила завёрнутое яблоко рядом с чехлом и развернулась ко мне."
            # DOCX 3.0: абзац 33594
            ns_devola "Знаешь, мне вчера правда понравилось сидеть с тобой у воды."
            # DOCX 3.0: абзац 33595
            ns_semyon "Даже несмотря на скрипучие доски причала?"
            # DOCX 3.0: абзац 33596
            ns_devola "Вместе с ними."
            # DOCX 3.0: абзац 33597
            "Она улыбнулась."
            # DOCX 3.0: абзац 33598
            ns_devola "Обычно, стоит мне взять гитару, внутри сразу включается режим массовика."
            # DOCX 3.0: абзац 33598
            ns_devola "Рассмешить, спеть, заполнить любую паузу."
            # DOCX 3.0: абзац 33599
            ns_semyon "А вчера?"
            # DOCX 3.0: абзац 33600
            ns_devola "А вчера было спокойно даже тогда, когда мы просто молчали."
            # DOCX 3.0: абзац 33601
            "Она посмотрела мне в глаза."
            # DOCX 3.0: абзац 33602
            ns_devola "И сегодня я вытащила тебя сюда не только ради песни."
            # DOCX 3.0: абзац 33603
            ns_semyon "А я и не требую от прогулки обязательного саундтрека."
            # DOCX 3.0: абзац 33604
            "Она рассмеялась."
            # DOCX 3.0: абзац 33605
            ns_devola "Хорошо."
            # DOCX 3.0: абзац 33605
            ns_devola "Потому что мне просто хотелось снова побыть с тобой вдвоём."
            # DOCX 3.0: абзац 33606
            ns_semyon "В таком случае оба получили ровно то, чего хотели."
            # DOCX 3.0: абзац 33607
            "Она улыбнулась и подсела ближе."
        else:
            # DOCX 3.0: абзац 33609
            "Девола посмотрела на раскидистые яблони."
            # DOCX 3.0: абзац 33610
            ns_devola "Хорошо мы вчера посидели у воды."
            # DOCX 3.0: абзац 33611
            ns_semyon "Мне тоже понравилось."
            # DOCX 3.0: абзац 33612
            ns_devola "Сегодня захотелось повторить — только здесь, в саду."
            # DOCX 3.0: абзац 33613
            "Она похлопала по чехлу."
            # DOCX 3.0: абзац 33614
            ns_devola "Заодно покажу, что у меня набросалось по мелодии."
            # DOCX 3.0: абзац 33615
            ns_semyon "С удовольствием послушаю."
            # DOCX 3.0: абзац 33616
            "Она улыбнулась."
            # DOCX 3.0: абзац 33617
            ns_devola "Только пообещай говорить прямо, если что-то режет слух."
            # DOCX 3.0: абзац 33618
            ns_semyon "Даже если выяснится, что песня лучше всего заходит после кружки сладкого чая?"
            # DOCX 3.0: абзац 33619
            ns_devola "В первую очередь тогда."
    else:
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 33621
            "Девола глянула на гитару и рассмеялась."
            # DOCX 3.0: абзац 33622
            ns_devola "Помнишь, как мы вчера перепутали все куплеты?"
            # DOCX 3.0: абзац 33623
            ns_semyon "После того как в тексте всплыла пропавшая лодка, я вообще потерял нить исходного сюжета."
            # DOCX 3.0: абзац 33624
            ns_devola "Зато вышло весело."
            # DOCX 3.0: абзац 33625
            ns_semyon "Не спорю."
            # DOCX 3.0: абзац 33625
            ns_semyon "Особенно учитывая, что лодку мы так и не отыскали."
            # DOCX 3.0: абзац 33626
            ns_devola "Сегодня у меня другая вещь."
            # DOCX 3.0: абзац 33626
            ns_devola "Сначала сыграю то, что есть, а потом вместе прикинем, чего ей не хватает."
            # DOCX 3.0: абзац 33627
            ns_semyon "Только давай в этот раз без уголовных дел о хищении лагерного инвентаря."
            # DOCX 3.0: абзац 33628
            ns_devola "Ничего не обещаю."
            # DOCX 3.0: абзац 33629
            "Она улыбнулась."
        else:
            # DOCX 3.0: абзац 33631
            "Девола положила ладонь на гитарный чехол."
            # DOCX 3.0: абзац 33632
            ns_devola "У меня тут новый припев наметился."
            # DOCX 3.0: абзац 33632
            ns_devola "Хочу проверить, как он звучит со стороны."
            # DOCX 3.0: абзац 33633
            ns_semyon "Услуги независимого слушателя оплачиваются чаем."
            # DOCX 3.0: абзац 33634
            ns_devola "Выпишем из нашего стратегического чайного фонда."
            # DOCX 3.0: абзац 33635
            ns_semyon "Тогда весь во внимании."
            # DOCX 3.0: абзац 33636
            "Она рассмеялась."
    # DOCX 33638: Пауза
    # DOCX 33638: SFX негромкий шелест яблоневых ветвей
    # DOCX 3.0: абзац 33639
    "По саду пробежал свежий ветерок, и по скамейке заскользили пятна листвы."
    # DOCX 3.0: абзац 33639
    "Девола глянула вверх."
    # DOCX 3.0: абзац 33640
    ns_devola "Удачное место."
    # DOCX 3.0: абзац 33640
    ns_devola "И солнце прямо в глаза не бьёт."
    # DOCX 3.0: абзац 33641
    "Она расстегнула боковой карман чехла и вытащила тонкую тетрадь с потрёпанными уголками."
    # DOCX 3.0: абзац 33641
    "Следом появился короткий простой карандаш."
    # DOCX 3.0: абзац 33641
    "Я подвинулся на край скамейки, давая ей простор."
    # DOCX 3.0: абзац 33641
    "Девола положила тетрадь на колени и покрутила карандаш между пальцами."
    # DOCX 3.0: абзац 33642
    ns_semyon "Уже всё дописала?"
    # DOCX 3.0: абзац 33643
    ns_devola "Не совсем."
    # DOCX 3.0: абзац 33643
    ns_devola "Есть пара строчек, в которых я до сих пор не уверена."
    # DOCX 3.0: абзац 33644
    ns_semyon "Тогда разберёмся вдвоём."
    # DOCX 3.0: абзац 33645
    "Она привычным жестом разгладила загнутый уголок обложки."
    jump ns_lit_d5_devb
