# -*- coding: utf-8 -*-
label ns_lit_d5_o21l:
    $ save_name = "D5-O21L · Обед без дежурного журнала"
    $ ns_v611_scene = "D5-O21L"
    $ ns_d1_scene_name = "Обед без дежурного журнала"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 32047: BG ext_dining_hall_near_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_near_day', 'ext_dining_hall_near_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_near_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_near_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32047: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 32047: MUSIC get_to_know_me_better, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('get_to_know_me_better', loop=True, restart=False, fadein=2.0)
    # DOCX 32047: MUSIC my_daily_life
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 32047: SHOW 21O
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(.5)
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
    # DOCX 3.0: абзац 32048
    "Возле столовой стояла непривычная тишина."
    # DOCX 3.0: абзац 32048
    "Обычно на крыльце всегда кто-нибудь толпился, но сейчас даже лавки у входа пустовали."
    # DOCX 3.0: абзац 32048
    "21O поднялась по ступенькам и заглянула в приоткрытую дверь."
    # DOCX 3.0: абзац 32049
    ns_twentyone "Похоже, на кухне ещё кто-то есть."
    # DOCX 3.0: абзац 32050
    "Она придержала створку, пропуская меня с термосом внутрь."
    # DOCX 32051: BG интерьер столовой, тихий час
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_day', 'int_dining_hall_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_dining_hall_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_dining_hall_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32051: AMB негромкий звон посуды со стороны кухни
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 32052
    "В раздаточном окне показалась повариха."
    # DOCX 3.0: абзац 32053
    "Повариха" "А вы чего так припозднились?"
    # DOCX 3.0: абзац 32054
    ns_twentyone "Загулялись и пропустили обед."
    # DOCX 3.0: абзац 32054
    ns_twentyone "Осталось что-нибудь?"
    # DOCX 3.0: абзац 32055
    "Повариха" "Обед уже убрали."
    # DOCX 3.0: абзац 32055
    "Повариха" "Но можете сами себе сообразить перекус."
    # DOCX 3.0: абзац 32055
    "Повариха" "Хлеб, сыр, помидоры и яйца на месте."
    # DOCX 3.0: абзац 32056
    ns_twentyone "Спасибо."
    # DOCX 3.0: абзац 32056
    ns_twentyone "Мы после себя всё приберём."
    # DOCX 3.0: абзац 32057
    "Повариха" "Главное — плиту выключить не забудьте."
    # DOCX 3.0: абзац 32058
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 32059
    "Она махнула рукой в сторону столов с продуктами и вернулась к своим делам."
    # DOCX 32060: BG кухня столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_day', 'ext_dining_hall_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 32061
    "Я поставил термос возле мойки."
    # DOCX 3.0: абзац 32061
    "21O выложила из сумки обе кружки рядом, а пакет с остатками печенья пристроила на свободную полку."
    # DOCX 3.0: абзац 32061
    "После этого мы вытащили продукты на рабочий стол."
    # DOCX 3.0: абзац 32061
    "21O взяла деревянную разделочную доску."
    # DOCX 3.0: абзац 32062
    ns_twentyone "Предлагаю сделать обычные бутерброды."
    # DOCX 3.0: абзац 32062
    ns_twentyone "Яйца можно не трогать."
    # DOCX 3.0: абзац 32063
    "Я покосился на чугунную сковородку возле плиты."
    # DOCX 3.0: абзац 32064
    ns_semyon "А давай поджарим хлеб с сыром и яйцами?"
    # DOCX 3.0: абзац 32065
    ns_twentyone "Зачем?"
    # DOCX 3.0: абзац 32066
    ns_semyon "Затем, что так вкуснее."
    # DOCX 3.0: абзац 32067
    "Она перевела взгляд с продуктов на плиту."
    # DOCX 3.0: абзац 32068
    ns_twentyone "Это потребует лишнего времени."
    # DOCX 3.0: абзац 32068
    ns_twentyone "Плюс потом придётся отмывать сковородку."
    # DOCX 3.0: абзац 32069
    ns_semyon "Не беда."
    # DOCX 3.0: абзац 32069
    ns_semyon "Отмоем."
    # DOCX 3.0: абзац 32070
    "Я взял нож правой рукой и положил перед собой кусок сыра."
    # DOCX 3.0: абзац 32071
    ns_twentyone "Холодные бутерброды можно собрать в три раза быстрее."
    # DOCX 3.0: абзац 32072
    ns_semyon "Мы и так уже пропустили обед."
    # DOCX 3.0: абзац 32072
    ns_semyon "Куда нам теперь спешить?"
    # DOCX 3.0: абзац 32073
    "Она бросила взгляд на часы."
    # DOCX 3.0: абзац 32074
    ns_twentyone "До конца тихого часа осталось не так уж много времени."
    # DOCX 3.0: абзац 32075
    ns_semyon "Вполне достаточно, чтобы спокойно пожарить себе нормальную еду."
    # DOCX 3.0: абзац 32076
    "Я начал резать сыр."
    # DOCX 3.0: абзац 32076
    "Лезвие скользнуло по твёрдому краю; я без труда перехватил нож и опустил его на доску, но 21O заметила движение мгновенно."
    # DOCX 3.0: абзац 32077
    ns_twentyone "Осторожнее!"
    # DOCX 3.0: абзац 32077
    ns_twentyone "Дай сюда, я сама нарежу."
    # DOCX 3.0: абзац 32078
    ns_semyon "Всё нормально с рукой."
    # DOCX 3.0: абзац 32079
    ns_twentyone "Тем не менее тебе следовало бы сначала…"
    # DOCX 3.0: абзац 32080
    "Она оборвала себя на полуслове."
    # DOCX 3.0: абзац 32080
    "Я ждал продолжения, но вместо него она опустила глаза на нож."
    # DOCX 3.0: абзац 32081
    ns_twentyone "Извини."
    # DOCX 3.0: абзац 32082
    ns_semyon "За что?"
    # DOCX 3.0: абзац 32083
    ns_twentyone "Снова начала командовать."
    # DOCX 3.0: абзац 32084
    "Она немного отодвинула от себя разделочную доску."
    # DOCX 3.0: абзац 32085
    ns_twentyone "Ты просто предложил приготовить обед, а я уже принялась расписывать регламент и считать минуты."
    # DOCX 3.0: абзац 32086
    ns_semyon "Я вообще-то хотел сделать вкуснее."
    # DOCX 3.0: абзац 32086
    ns_semyon "Для нас обоих."
    # DOCX 3.0: абзац 32087
    "21O посмотрела на разложенные на столе продукты."
    # DOCX 3.0: абзац 32088
    ns_twentyone "Понимаю."
    # DOCX 3.0: абзац 32089
    "Повисла короткая пауза."
    # DOCX 3.0: абзац 32090
    ns_twentyone "Тогда давай просто поделим задачи."
    # DOCX 3.0: абзац 32090
    ns_twentyone "Если ты не против."
    # DOCX 3.0: абзац 32091
    ns_semyon "Не против."
    # DOCX 3.0: абзац 32092
    ns_twentyone "Я нарежу продукты, а ты возьмёшь на себя сковородку."
    # DOCX 3.0: абзац 32093
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 32094
    "Она взяла оставленный мной нож и придвинула доску."
    # DOCX 3.0: абзац 32094
    "Я подхватил сковородку здоровой рукой и шагнул к плите."
    # DOCX 32095: Пауза
    # DOCX 32096: SFX негромкий стук ножа о разделочную доску
    # DOCX 3.0: абзац 32097
    "Пока сковородка грелась, 21O нарезала хлеб, сыр и помидоры."
    # DOCX 3.0: абзац 32097
    "Готовые ломтики легли на тарелку идеальным веером."
    # DOCX 3.0: абзац 32097
    "Я покосился на результат."
    # DOCX 3.0: абзац 32098
    ns_semyon "Такое чувство, что ты заранее промерила толщину каждого куска."
    # DOCX 3.0: абзац 32099
    ns_twentyone "На глаз."
    # DOCX 3.0: абзац 32100
    ns_semyon "И даже без линейки?"
    # DOCX 3.0: абзац 32101
    ns_twentyone "Семён, я умею делать бутерброды."
    # DOCX 3.0: абзац 32102
    "Я рассмеялся."
    # DOCX 3.0: абзац 32102
    "Она поставила тарелку рядом с плитой."
    # DOCX 3.0: абзац 32103
    ns_twentyone "Что-нибудь ещё нужно?"
    # DOCX 3.0: абзац 32104
    ns_semyon "Пока нет."
    # DOCX 3.0: абзац 32104
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 32105
    "Через минуту по кухне поплыл уютный запах поджаривающегося хлеба."
    # DOCX 32106: SFX тихое шипение на сковородке
    # DOCX 3.0: абзац 32107
    "21O заглянула через моё плечо."
    # DOCX 3.0: абзац 32108
    ns_twentyone "Пахнет уже вполне убедительно."
    # DOCX 3.0: абзац 32109
    ns_semyon "А ведь мы даже не дошли до финала."
    # DOCX 3.0: абзац 32110
    "Она отошла к столу и достала две чистые тарелки."
    # DOCX 3.0: абзац 32110
    "Когда хлеб схватился золотистой корочкой, я добавил сыр и яйца."
    # DOCX 3.0: абзац 32110
    "21O вовремя подала нарезанные помидоры, а сама отнесла доску и нож к мойке."
    # DOCX 3.0: абзац 32110
    "Спустя несколько минут наш поздний обед был готов."
    # DOCX 3.0: абзац 32110
    "Я выключил конфорку и разложил горячие гренки по тарелкам."
    # DOCX 3.0: абзац 32111
    ns_semyon "Прошу к столу."
    # DOCX 3.0: абзац 32112
    "21O придирчиво изучила свою порцию."
    # DOCX 3.0: абзац 32113
    ns_twentyone "Выглядит достойно."
    # DOCX 3.0: абзац 32114
    ns_semyon "Для объективного заключения придётся всё-таки попробовать."
    # DOCX 3.0: абзац 32115
    "Она улыбнулась."
    # DOCX 3.0: абзац 32115
    "Мы устроились за небольшим столом у окна."
    # DOCX 3.0: абзац 32115
    "21O взяла горячий бутерброд и осторожно откусила уголок."
    # DOCX 3.0: абзац 32115
    "Я принялся за свой."
    # DOCX 3.0: абзац 32115
    "Поджаренный хлеб аппетитно хрустел, сыр успел расплавиться, а помидоры остались свежими и сочными."
    # DOCX 3.0: абзац 32116
    ns_semyon "Ну как?"
    # DOCX 3.0: абзац 32117
    "21O прожевала и подняла на меня взгляд."
    # DOCX 3.0: абзац 32118
    ns_twentyone "Действительно вкуснее."
    # DOCX 3.0: абзац 32119
    ns_semyon "Даже с учётом лишних минут и грядущего мытья сковородки?"
    # DOCX 3.0: абзац 32120
    ns_twentyone "Даже с учётом этого."
    # DOCX 3.0: абзац 32121
    "Она откусила ещё раз."
    # DOCX 3.0: абзац 32122
    ns_twentyone "Пожалуй, торопиться и правда не стоило."
    # DOCX 3.0: абзац 32123
    ns_semyon "О чём я и говорил."
    # DOCX 3.0: абзац 32124
    "Она улыбнулась."
    # DOCX 32125: Пауза
    # DOCX 3.0: абзац 32126
    "Расправившись с обедом, я отодвинул пустую тарелку."
    # DOCX 3.0: абзац 32127
    ns_semyon "Ну что, заслужил я положительную отметку за кулинарию?"
    # DOCX 3.0: абзац 32128
    "21O внимательно посмотрела на меня."
    # DOCX 3.0: абзац 32129
    ns_twentyone "Нет."
    # DOCX 3.0: абзац 32130
    ns_semyon "Даже короткую запись в дежурном журнале?"
    # DOCX 3.0: абзац 32131
    ns_twentyone "Семён, я оставила журнал в библиотеке не ради того, чтобы ты вспоминал о нём каждые десять минут."
    # DOCX 3.0: абзац 32132
    ns_semyon "Всё, принял."
    # DOCX 3.0: абзац 32132
    ns_semyon "Больше ни слова."
    # DOCX 3.0: абзац 32133
    "Она негромко рассмеялась и встала из-за стола."
    # DOCX 3.0: абзац 32134
    ns_twentyone "Давай лучше приберёмся."
    # DOCX 3.0: абзац 32135
    "Я собрал тарелки и по очереди перенёс их к раковине."
    # DOCX 3.0: абзац 32135
    "21O проверила, точно ли выключена плита, дождалась, пока сковородка остынет, и принялась её отмывать."
    # DOCX 32136: SFX шум текущей воды, звон посуды
    # DOCX 3.0: абзац 32137
    "Я сполоснул наши кружки, стараясь держать левое запястье с пластырем подальше от струи, и насухо вытер их полотенцем."
    # DOCX 3.0: абзац 32137
    "21O быстро разобралась с ножом, доской и тарелками."
    # DOCX 3.0: абзац 32137
    "Оставшиеся продукты мы вернули туда, куда показывала повариха, а стол протёрли влажной тряпкой."
    # DOCX 3.0: абзац 32137
    "Она снова уложила чистые кружки и печенье в сумку."
    # DOCX 3.0: абзац 32137
    "Я забрал термос правой рукой."
    # DOCX 3.0: абзац 32137
    "21O окинула кухню контрольным взглядом."
    # DOCX 3.0: абзац 32138
    ns_twentyone "Вроде бы порядок."
    # DOCX 3.0: абзац 32139
    ns_semyon "И заметь — никакого письменного акта приёмки."
    # DOCX 3.0: абзац 32140
    "Она покачала головой."
    # DOCX 3.0: абзац 32141
    ns_twentyone "Неисправим."
    # DOCX 32142: Пауза
    # DOCX 32143: BG ext_dining_hall_near_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_near_day', 'ext_dining_hall_near_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_near_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_near_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32143: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 32144
    "Выйдя из столовой, мы ненадолго присели на лавку под навесом веранды."
    # DOCX 3.0: абзац 32144
    "Я поставил термос у ноги и вытянул ноги в тени."
    # DOCX 3.0: абзац 32144
    "21O села рядом и повернулась ко мне."
    # DOCX 3.0: абзац 32145
    ns_semyon "Отличный всё-таки вышел обед."
    # DOCX 3.0: абзац 32146
    ns_twentyone "Согласна."
    # DOCX 3.0: абзац 32147
    "Она посмотрела на закрытую дверь столовой."
    # DOCX 3.0: абзац 32148
    ns_twentyone "Знаешь, приди я сюда одна, точно ограничилась бы холодными бутербродами."
    # DOCX 3.0: абзац 32149
    ns_semyon "Потому что быстрее?"
    # DOCX 3.0: абзац 32150
    ns_twentyone "Да."
    # DOCX 3.0: абзац 32150
    ns_twentyone "Хотя сейчас вижу, что экономить эти десять минут не было вообще никакого смысла."
    # DOCX 3.0: абзац 32151
    ns_semyon "Зато теперь знаешь, куда их можно потратить с пользой."
    # DOCX 3.0: абзац 32152
    "Она улыбнулась."
    # DOCX 3.0: абзац 32153
    ns_twentyone "На мытьё сковородки?"
    # DOCX 3.0: абзац 32154
    ns_semyon "В том числе."
    # DOCX 3.0: абзац 32155
    "Мы рассмеялись."
    # DOCX 32156: Пауза
    # DOCX 3.0: абзац 32157
    "Со стороны площади постепенно потянулся знакомый гул голосов — тихий час заканчивался."
    # DOCX 3.0: абзац 32157
    "21O перевела взгляд в сторону библиотеки."
    # DOCX 3.0: абзац 32158
    ns_twentyone "Пойдём?"
    # DOCX 3.0: абзац 32158
    ns_twentyone "Я хотела ещё кое-что тебе показать."
    # DOCX 3.0: абзац 32159
    ns_semyon "Что именно?"
    # DOCX 3.0: абзац 32160
    ns_twentyone "Помнишь книгу, которую ты взял почитать?"
    # DOCX 3.0: абзац 32160
    ns_twentyone "Без учётного номера?"
    # DOCX 3.0: абзац 32161
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 32162
    ns_twentyone "Она всё ещё там."
    # DOCX 3.0: абзац 32162
    ns_twentyone "И моя книга тоже."
    # DOCX 3.0: абзац 32163
    "Она поднялась и поправила ремень сумки на плече."
    # DOCX 3.0: абзац 32164
    ns_twentyone "Думаю, пора к ним вернуться."
    # DOCX 3.0: абзац 32165
    "Я подхватил термос правой рукой и встал следом."
    # DOCX 32166: BG лагерная дорожка к библиотеке, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_day', 'ext_library_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32166: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 32167
    "Мы неспешно пошли обратно к библиотеке."
    # DOCX 3.0: абзац 32168
    ns_semyon "Надеюсь, хоть книги не потребуют от нас соблюдения строгого графика."
    # DOCX 3.0: абзац 32169
    "21O покосилась на меня."
    # DOCX 3.0: абзац 32170
    ns_twentyone "Учитывая, сколько часов мы сегодня прогуляли, подозреваю, что они уже смирились и научились ждать."
    # DOCX 3.0: абзац 32171
    "Я улыбнулся."
    # DOCX 3.0: абзац 32171
    "Впереди показалось знакомое крыльцо с табличкой «Учёт завершён»."
    # DOCX 3.0: абзац 32171
    "21O достала ключ из кармана и поднялась по ступенькам."
    # DOCX 3.0: абзац 32171
    "Я пошёл за ней."
    # DOCX 32172: HIDE 21O
    hide ns_d1_twentyone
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
    # DOCX 32172: JUMP V6D5_O21_SEAM
    jump ns_lit_d5_o21seam
