# -*- coding: utf-8 -*-
label ns_lit_d5_o21a:
    $ save_name = "D5-O21A · Личное дело"
    $ ns_v611_scene = "D5-O21A"
    $ ns_d1_scene_name = "Личное дело"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 31787: BG ext_library_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_day', 'ext_library_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31787: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 31787: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 31787: MUSIC get_to_know_me_better
    $ ns_play_music('get_to_know_me_better', loop=True, restart=False, fadein=2.0)
    # DOCX 31787: SHOW 21O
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
    # DOCX 3.0: абзац 31788
    "У входа в библиотеку 21O остановилась и достала ключ."
    # DOCX 3.0: абзац 31788
    "На двери висела аккуратная табличка, выведенная её ровным, безошибочным почерком: «Учёт завершён»."
    # DOCX 3.0: абзац 31789
    ns_semyon "И что, правда завершён?"
    # DOCX 3.0: абзац 31790
    ns_twentyone "На сегодня — да."
    # DOCX 3.0: абзац 31791
    ns_semyon "Без внезапных сверок и дополнительных инвентаризаций?"
    # DOCX 3.0: абзац 31792
    ns_twentyone "Если ты продолжишь задавать такие вопросы, я начну сомневаться, что приняла верное решение."
    # DOCX 3.0: абзац 31794
    ns_semyon "Всё, молчу."
    # DOCX 3.0: абзац 31794
    ns_semyon "Ни слова про отчётность."
    # DOCX 3.0: абзац 31795
    "Она провернула ключ и распахнула дверь, пропуская меня внутрь."
    # DOCX 31796: BG int_library_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_library_day', 'int_library_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_library_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_library_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31796: AMB ambience_library_day
    $ ns_play_ambience('ambience_library_day')
    # DOCX 3.0: абзац 31797
    "На рабочем столе лежали знакомый блокнот, красная ручка и веер карточек."
    # DOCX 3.0: абзац 31797
    "21O убрала карточки в ящик, потянулась было к блокноту, но передумала и положила рядом ручку."
    # DOCX 3.0: абзац 31798
    ns_semyon "Оставляешь?"
    # DOCX 3.0: абзац 31799
    ns_twentyone "Да."
    # DOCX 3.0: абзац 31799
    ns_twentyone "Сегодня они мне ни к чему."
    # DOCX 3.0: абзац 31800
    "Она взяла только ключ."
    # DOCX 3.0: абзац 31800
    "На нижней полке шкафа стоял термос, рядом — бумажный пакет."
    # DOCX 3.0: абзац 31801
    ns_twentyone "Поможешь донести?"
    # DOCX 3.0: абзац 31802
    ns_semyon "Разумеется."
    # DOCX 3.0: абзац 31803
    "Она передала мне термос."
    # DOCX 3.0: абзац 31806
    "Из шкафа она достала две совершенно непохожие кружки: белую эмалированную с синей каёмкой и небольшую коричневую керамическую."
    # DOCX 3.0: абзац 31806
    "Обе кружки вместе с пакетом печенья отправились в хозяйственную сумку."
    # DOCX 3.0: абзац 31807
    ns_semyon "А я-то думал, мы просто устроим тихую экскурсию по стеллажам."
    # DOCX 3.0: абзац 31808
    ns_twentyone "Здесь я и без того провожу больше времени, чем следует."
    # DOCX 3.0: абзац 31809
    "Проверив окна, она направилась к выходу."
    # DOCX 31810: BG ext_library_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_day', 'ext_library_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31810: SFX поворот ключа в замке
    # DOCX 3.0: абзац 31811
    "Заперев дверь, 21O опустила ключ в карман юбки."
    # DOCX 3.0: абзац 31812
    ns_semyon "Куда держим путь?"
    # DOCX 3.0: абзац 31813
    ns_twentyone "Предлагаю дойти до лодочной станции."
    # DOCX 3.0: абзац 31813
    ns_twentyone "Только не через площадь — там сейчас слишком шумно."
    # DOCX 3.0: абзац 31814
    ns_semyon "Веди."
    # DOCX 3.0: абзац 31815
    "Она поправила ремень сумки на плече и свернула на узкую дорожку за библиотекой."
    # DOCX 31816: Пауза
    # DOCX 31817: BG тихая лагерная дорожка возле хозяйственных построек, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_camp_path_day', 'ext_ns_camp_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_ns_camp_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_camp_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31817: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 31818
    "Мы миновали склад и хозяйственные постройки."
    # DOCX 3.0: абзац 31818
    "Из подсобки доносилось радио, но через десяток шагов и оно растворилось в тишине."
    # DOCX 3.0: абзац 31818
    "21O шла рядом неторопливым шагом."
    # DOCX 3.0: абзац 31819
    ns_semyon "Удивительное дело."
    # DOCX 3.0: абзац 31821
    ns_twentyone "Что именно?"
    # DOCX 3.0: абзац 31822
    ns_semyon "Ты ещё ни разу не взглянула на часы."
    # DOCX 3.0: абзац 31823
    "Она рефлекторно дёрнула запястьем, но на полпути перехватила себя и опустила руку."
    # DOCX 3.0: абзац 31824
    ns_twentyone "Спасибо, что напомнил."
    # DOCX 3.0: абзац 31825
    ns_semyon "Виноват."
    # DOCX 3.0: абзац 31827
    ns_twentyone "Ничего страшного."
    # DOCX 3.0: абзац 31827
    ns_twentyone "Просто сегодня я сознательно не составляла график прогулки."
    # DOCX 3.0: абзац 31828
    ns_semyon "Даже ориентировочный?"
    # DOCX 3.0: абзац 31829
    ns_twentyone "Семён."
    # DOCX 3.0: абзац 31830
    ns_semyon "Понял, понял."
    # DOCX 3.0: абзац 31830
    ns_semyon "Не мешаю чистоте эксперимента."
    # DOCX 31832: Пауза
    # DOCX 31833: BG ext_apple_orchard_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_apple_orchard_day', 'ext_apple_orchard_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_apple_orchard_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_apple_orchard_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31833: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 3.0: абзац 31834
    "Дорожка вывела нас в старый яблоневый сад."
    # DOCX 3.0: абзац 31834
    "Под густыми кронами держалась прохлада, в траве лежали опавшие яблоки."
    # DOCX 3.0: абзац 31834
    "21O взглянула на ближайший ствол."
    # DOCX 3.0: абзац 31835
    ns_twentyone "Одна."
    # DOCX 3.0: абзац 31836
    "Мы сделали ещё несколько шагов."
    # DOCX 3.0: абзац 31837
    ns_twentyone "Две… три… четыре."
    # DOCX 3.0: абзац 31838
    "Она резко остановилась."
    # DOCX 3.0: абзац 31839
    ns_semyon "Что считаем?"
    # DOCX 3.0: абзац 31841
    ns_twentyone "Ничего."
    # DOCX 3.0: абзац 31842
    ns_semyon "Мне послышалось, что деревья."
    # DOCX 3.0: абзац 31844
    ns_twentyone "Именно их я и считала."
    # DOCX 3.0: абзац 31845
    ns_semyon "Зачем?"
    # DOCX 3.0: абзац 31847
    ns_twentyone "Хороший вопрос."
    # DOCX 3.0: абзац 31848
    "Повисла короткая пауза, а потом она тихо рассмеялась."
    # DOCX 3.0: абзац 31849
    ns_twentyone "Судя по всему, профессиональная деформация."
    # DOCX 3.0: абзац 31850
    ns_semyon "Может, вернёмся и пересчитаем?"
    # DOCX 3.0: абзац 31850
    ns_semyon "Вдруг ты отчёт по яблоням неправильно составила."
    # DOCX 3.0: абзац 31851
    ns_twentyone "Семён, я сегодня отдыхаю."
    # DOCX 3.0: абзац 31851
    ns_twentyone "Четырёх яблонь достаточно."
    # DOCX 3.0: абзац 31852
    "У следующего дерева я демонстративно повернулся к ней."
    # DOCX 3.0: абзац 31853
    ns_twentyone "Даже не думай."
    # DOCX 31855: Пауза
    # DOCX 31856: BG ext_boathouse_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_day', 'ext_boathouse_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 31856: AMB ambience_boat_station_day
    $ ns_play_ambience('ambience_boat_station_day')
    # DOCX 31856: SFX негромкий стук лодок о деревянные сваи
    # DOCX 3.0: абзац 31857
    "Когда мы вышли к лодочной станции, возле сарая возились с вёслами несколько пионеров."
    # DOCX 3.0: абзац 31857
    "21O кивнула на дальний край причала, где не было ни души."
    # DOCX 3.0: абзац 31858
    ns_twentyone "Пойдём туда."
    # DOCX 3.0: абзац 31859
    "По гулким доскам мы дошли до скамейки у перил."
    # DOCX 3.0: абзац 31859
    "Голоса ребят у сарая приглушал плеск воды."
    # DOCX 3.0: абзац 31859
    "Я поставил термос на сиденье, 21O достала кружки и печенье: белую мне, коричневую себе."
    # DOCX 3.0: абзац 31860
    ns_semyon "Вполне основательная логистика для прогулки без расписания."
    # DOCX 3.0: абзац 31861
    ns_twentyone "Отсутствие расписания не отменяет элементарной предусмотрительности."
    # DOCX 3.0: абзац 31862
    "Она отвинтила крышку."
    # DOCX 3.0: абзац 31862
    "Из термоса потянуло знакомым терпким ароматом."
    # DOCX 3.0: абзац 31863
    ns_semyon "Погоди."
    # DOCX 3.0: абзац 31863
    ns_semyon "Это что, настоящий чай?"
    # DOCX 3.0: абзац 31864
    ns_twentyone "Чёрный."
    # DOCX 3.0: абзац 31865
    ns_semyon "Не лагерный ячменный?"
    # DOCX 3.0: абзац 31866
    ns_twentyone "Нет."
    # DOCX 3.0: абзац 31868
    ns_semyon "Где ты его достала?"
    # DOCX 3.0: абзац 31869
    ns_twentyone "Попросила на кухне немного нормальной заварки."
    # DOCX 3.0: абзац 31869
    ns_twentyone "Решила, что сегодня можно сделать исключение."
    # DOCX 3.0: абзац 31870
    "Она достала из сумки аккуратный свёрток с кусковым сахаром."
    # DOCX 3.0: абзац 31871
    ns_twentyone "Тебе два?"
    # DOCX 3.0: абзац 31872
    ns_semyon "Да."
    # DOCX 3.0: абзац 31872
    ns_semyon "Откуда знаешь?"
    # DOCX 3.0: абзац 31873
    "21O опустила два кусочка в белую кружку."
    # DOCX 3.0: абзац 31874
    ns_twentyone "Заметила, что ты обычно кладёшь именно столько."
    # DOCX 3.0: абзац 31875
    ns_semyon "Ты и это запомнила?"
    # DOCX 3.0: абзац 31875
    ns_semyon "Ведёшь учёт?"
    # DOCX 3.0: абзац 31876
    ns_twentyone "Нет, Семён."
    # DOCX 3.0: абзац 31876
    ns_twentyone "Мы не раз сидели за одним столом."
    # DOCX 3.0: абзац 31876
    ns_twentyone "Я просто это заметила."
    # DOCX 3.0: абзац 31877
    "Она разлила чай."
    # DOCX 31878: SFX звук разливаемого чая
    # DOCX 3.0: абзац 31879
    "Я взял белую кружку."
    # DOCX 3.0: абзац 31880
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 31881
    ns_twentyone "Не за что."
    # DOCX 3.0: абзац 31882
    "Она завинтила термос и переставила его к краю скамейки."
    if ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 31884
        "21O сдвинула сумку и термос к краю и села ближе обычного, протянув мне пакет."
        # DOCX 3.0: абзац 31885
        ns_twentyone "Угощайся."
        # DOCX 3.0: абзац 31885
        ns_twentyone "Я специально взяла те, что почти не крошатся."
        # DOCX 3.0: абзац 31886
        "Я достал одно печенье."
        # DOCX 3.0: абзац 31887
        ns_semyon "Даже это предусмотрела?"
        # DOCX 3.0: абзац 31888
        ns_twentyone "Разумеется."
        # DOCX 3.0: абзац 31888
        ns_twentyone "Не хотелось бы потом отряхивать крошки с формы."
        # DOCX 3.0: абзац 31889
        "Она взяла печенье себе."
    else:
        if ns_edition_flags.get('v6_closeness', 0) >= 1:
            # DOCX 3.0: абзац 31891
            "21O села рядом, оставив между нами пакет, и убрала выбившуюся прядь за ухо."
            # DOCX 3.0: абзац 31892
            ns_twentyone "Здесь куда приятнее, чем за рабочим столом."
            # DOCX 3.0: абзац 31893
            ns_semyon "Особенно когда над душой не висят библиотечные карточки."
            # DOCX 3.0: абзац 31894
            ns_twentyone "Не напоминай."
            # DOCX 3.0: абзац 31895
            "Она взяла кружку."
        else:
            # DOCX 3.0: абзац 31897
            "21O устроилась на другом конце скамейки, оставив между нами термос и печенье."
            # DOCX 3.0: абзац 31898
            ns_twentyone "Надеюсь, чай вышел достаточно крепким."
            # DOCX 3.0: абзац 31899
            "Я сделал глоток."
            # DOCX 3.0: абзац 31900
            ns_semyon "В самый раз."
    # DOCX 31903: Пауза
    # DOCX 3.0: абзац 31904
    "Какое-то время мы просто пили чай и смотрели на спокойную гладь озера."
    # DOCX 31905: SFX тихий плеск воды под причалом
    # DOCX 3.0: абзац 31906
    "Я потянулся за печеньем."
    # DOCX 3.0: абзац 31907
    ns_semyon "Вот бы в столовой каждый день наливали такой чай."
    # DOCX 3.0: абзац 31908
    ns_twentyone "Тогда ты, скорее всего, быстро перестал бы воспринимать его как что-то особенное."
    # DOCX 3.0: абзац 31909
    ns_semyon "Возможно."
    # DOCX 3.0: абзац 31909
    ns_semyon "Хотя дома я пил его практически каждый день и ни разу не жаловался."
    # DOCX 3.0: абзац 31911
    ns_twentyone "Дома?"
    # DOCX 3.0: абзац 31912
    ns_semyon "Угу."
    # DOCX 3.0: абзац 31913
    "Я поставил пустую кружку на скамейку."
    # DOCX 3.0: абзац 31913
    "Под настилом волна ударилась о сваю, доска ответила сухим скрипом."
    # DOCX 3.0: абзац 31913
    "21O поставила недопитую кружку рядом."
    # DOCX 3.0: абзац 31914
    ns_twentyone "Семён, я давно хотела тебя спросить об одном деле."
    # DOCX 3.0: абзац 31914
    ns_twentyone "Не для архива и не для отчёта."
    # DOCX 3.0: абзац 31915
    "Она медленно крутнула кружку за ручку."
    # DOCX 3.0: абзац 31916
    ns_twentyone "Расскажешь, каким был твой обычный дом до того, как ты попал в лагерь?"
    jump ns_lit_d5_o21b
