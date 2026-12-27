# -*- coding: utf-8 -*-
label ns_lit_d5_o6walk:
    $ save_name = "D5-O6WALK · Цветные мелки на утреннем асфальте"
    $ ns_v611_scene = "D5-O6WALK"
    $ ns_d1_scene_name = "Цветные мелки на утреннем асфальте"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 30771: BG ext_square_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_square_day', 'ext_square_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_square_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_square_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 30771: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 30771: MUSIC so_good_to_be_careless
    $ ns_play_music('so_good_to_be_careless', loop=True, restart=False, fadein=2.0)
    # DOCX 30771: SHOW 6O
    show ns_ed_sixo pioneer_idle_neutral as ns_d1_sixo at ns_middle(.5)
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
    # DOCX 3.0: абзац 30772
    "Мы свернули с площади в сторону клубов."
    # DOCX 3.0: абзац 30772
    "В правой руке я нёс бумажный пакет с булочками, который мне торжественно вручила 6O — от тёплой бумаги до сих пор тянуло свежей сдобой."
    # DOCX 3.0: абзац 30773
    "У края площади несколько пионеров гоняли в бадминтон."
    # DOCX 30774: SFX удары ракеток по воланчику
    # DOCX 3.0: абзац 30775
    "После очередной кривой подачи воланчик перемахнул через дорожку и шлёпнулся прямо нам под ноги."
    # DOCX 3.0: абзац 30775
    "6O мигом подбежала, подхватила его и протянула догнавшему воланчик пионеру."
    # DOCX 3.0: абзац 30776
    ns_sixo "Держи!"
    # DOCX 3.0: абзац 30777
    ns_pioneer "Спасибо!"
    # DOCX 3.0: абзац 30778
    "Он убежал обратно к друзьям."
    # DOCX 3.0: абзац 30778
    "6O уже шагнула дальше, но вдруг замерла, заметив возле скамейки раскрытую картонную коробку с цветными мелками."
    # DOCX 3.0: абзац 30779
    ns_sixo "Ой, Семён, смотри!"
    # DOCX 3.0: абзац 30780
    "Я подошёл ближе."
    # DOCX 3.0: абзац 30780
    "В коробке лежали разномастные обломки красного, зелёного, белого и розового мелков."
    # DOCX 3.0: абзац 30780
    "6O тут же выудила из нагрудного кармана свои — жёлтый и голубой."
    # DOCX 3.0: абзац 30781
    ns_sixo "Теперь у нас почти вся палитра!"
    # DOCX 3.0: абзац 30782
    ns_semyon "А мы разве не за бумагой шли?"
    # DOCX 3.0: абзац 30783
    "6O окинула взглядом широкий свободный пятачок асфальта рядом со скамейкой."
    # DOCX 3.0: абзац 30784
    ns_sixo "Бумага подождёт!"
    # DOCX 3.0: абзац 30785
    "Она обернулась к ребятам с ракетками."
    # DOCX 3.0: абзац 30786
    ns_sixo "А мелки ваши?"
    # DOCX 3.0: абзац 30787
    "Один из пионеров махнул рукой."
    # DOCX 3.0: абзац 30788
    ns_pioneer "Наши."
    # DOCX 3.0: абзац 30788
    ns_pioneer "Берите, мы пока не рисуем!"
    # DOCX 3.0: абзац 30789
    ns_sixo "Спасибо!"
    # DOCX 3.0: абзац 30790
    "Она подхватила коробку и бодро ушла на свободный край площадки — в сторонке от главной тропы и от зоны, где летал воланчик."
    # DOCX 3.0: абзац 30791
    ns_sixo "Давай сделаем здесь полосу препятствий!"
    # DOCX 3.0: абзац 30792
    "Я оглядел идеально ровный серый асфальт."
    # DOCX 3.0: абзац 30793
    ns_semyon "А препятствия где возьмём?"
    # DOCX 3.0: абзац 30794
    "Она победно подняла зелёный мелок."
    # DOCX 3.0: абзац 30795
    ns_sixo "Нарисуем!"
    # DOCX 3.0: абзац 30796
    "Я глянул на ближайшую скамейку: один её край прятался в тени, доски были сухими и чистыми."
    # DOCX 3.0: абзац 30797
    ns_semyon "Только булочки сначала пристрою."
    # DOCX 3.0: абзац 30798
    "Я поставил пакет на край скамейки, подальше от коробки с мелками, и вернулся к 6O."
    # DOCX 3.0: абзац 30798
    "Она уже сидела на корточках и увлечённо выводила на асфальте длинную зелёную фигуру."
    # DOCX 3.0: абзац 30799
    ns_semyon "И кто это у нас будет?"
    # DOCX 3.0: абзац 30800
    ns_sixo "Крокодил!"
    # DOCX 3.0: абзац 30801
    "С одного конца выросла широкая разинутая пасть, с другого потянулся длинный изогнутый хвост."
    # DOCX 3.0: абзац 30801
    "Я с интересом понаблюдал за процессом."
    # DOCX 3.0: абзац 30802
    ns_semyon "Судя по размаху челюстей, к пионерам он явно неравнодушен."
    # DOCX 3.0: абзац 30803
    ns_sixo "Поэтому наступать на него строго запрещено!"
    # DOCX 3.0: абзац 30804
    "Она схватила белый мелок и аккуратно дорисовала крокодилу ряд треугольных зубов."
    # DOCX 3.0: абзац 30805
    ns_sixo "Вот так!"
    # DOCX 3.0: абзац 30806
    "Я пригляделся к получившемуся зверю."
    # DOCX 3.0: абзац 30807
    ns_semyon "Морда у него вышла на редкость добродушная."
    # DOCX 3.0: абзац 30808
    ns_sixo "Это чтобы никто не перепугался!"
    # DOCX 3.0: абзац 30809
    "Она протянула мне голубой мелок."
    # DOCX 3.0: абзац 30810
    ns_sixo "А ты рисуй лужу."
    # DOCX 3.0: абзац 30810
    ns_sixo "Вон там, сразу за крокодилом."
    # DOCX 3.0: абзац 30811
    "Я опустился на корточки и правой рукой вывел широкую неровную лужу, оставив по бокам запас места, чтобы её можно было обежать."
    # DOCX 3.0: абзац 30811
    "Внутри добавил несколько волнистых штрихов."
    # DOCX 3.0: абзац 30812
    ns_semyon "Готово."
    # DOCX 3.0: абзац 30812
    ns_semyon "Даже рябь на воде предусмотрена."
    # DOCX 3.0: абзац 30813
    "6O подошла и придирчиво оценила моё художество."
    # DOCX 3.0: абзац 30814
    ns_sixo "А посередине можно сделать островок!"
    # DOCX 3.0: абзац 30815
    "Она вписала в центр лужи аккуратный жёлтый круг."
    # DOCX 3.0: абзац 30816
    ns_semyon "Тогда добираться туда придётся вплавь."
    # DOCX 3.0: абзац 30817
    ns_sixo "Нет!"
    # DOCX 3.0: абзац 30817
    ns_sixo "Это волшебный островок, до него можно дойти прямо по воде."
    # DOCX 3.0: абзац 30818
    ns_semyon "Удобная конструкция."
    # DOCX 3.0: абзац 30819
    "Она рассмеялась и взялась за белый мелок."
    # DOCX 3.0: абзац 30819
    "Между крокодилом и лужей вытянулась цепочка стрелок, задающая маршрут."
    # DOCX 3.0: абзац 30819
    "Мне выдали красный мелок, и под чутким руководством 6O я нарисовал в конце дистанции небольшой флажок на длинном древке."
    # DOCX 3.0: абзац 30820
    ns_semyon "Финиш сдан."
    # DOCX 3.0: абзац 30821
    "6O отступила на несколько шагов и оглядела площадку целиком."
    # DOCX 3.0: абзац 30822
    ns_sixo "Красота!"
    # DOCX 3.0: абзац 30823
    "Она повернулась к ребятам, которые как раз свернули партию в бадминтон."
    # DOCX 3.0: абзац 30824
    ns_sixo "Эй!"
    # DOCX 3.0: абзац 30824
    ns_sixo "Хотите пройти полосу препятствий?"
    # DOCX 3.0: абзац 30825
    "Пионеры с любопытством потянулись к нам."
    # DOCX 3.0: абзац 30825
    "Один из мальчишек замер над зелёной фигурой."
    # DOCX 3.0: абзац 30826
    ns_pioneer "Это динозавр?"
    # DOCX 3.0: абзац 30827
    ns_sixo "Крокодил!"
    # DOCX 3.0: абзац 30828
    ns_semyon "Не обижайте местную фауну."
    # DOCX 3.0: абзац 30828
    ns_semyon "Мы над ней старались."
    # DOCX 3.0: абзац 30829
    "Ребята расхохотались."
    # DOCX 3.0: абзац 30829
    "6O встала у стартовой линии."
    # DOCX 3.0: абзац 30830
    ns_sixo "Сначала обегаете крокодила, потом обходите лужу по стрелочкам."
    # DOCX 3.0: абзац 30830
    ns_sixo "А в конце надо добежать до флажка!"
    # DOCX 3.0: абзац 30831
    ns_pioneer "А на крокодила наступать нельзя?"
    # DOCX 3.0: абзац 30832
    ns_sixo "Нет!"
    # DOCX 3.0: абзац 30832
    ns_sixo "Он тогда тебя слопает!"
    # DOCX 3.0: абзац 30833
    "Мальчишка уважительно глянул на белые зубы."
    # DOCX 3.0: абзац 30834
    ns_pioneer "Понял."
    # DOCX 3.0: абзац 30835
    ns_sixo "И бежим по одному, чтобы не посшибать друг друга!"
    # DOCX 3.0: абзац 30836
    "Первый участник встал у белой черты."
    # DOCX 3.0: абзац 30836
    "6O подняла руку."
    # DOCX 3.0: абзац 30837
    ns_sixo "На старт, внимание, марш!"
    # DOCX 30838: SFX быстрые шаги по асфальту
    # DOCX 3.0: абзац 30839
    "Мальчишка лихо обогнул крокодила, в последний миг перепрыгнув его хвост, и помчался к голубой луже."
    # DOCX 3.0: абзац 30840
    ns_sixo "Осторожно, хвост!"
    # DOCX 3.0: абзац 30841
    "Он на бегу оглянулся, засмеялся и рванул дальше."
    # DOCX 3.0: абзац 30841
    "Добежав до красного флажка, парень вскинул обе руки."
    # DOCX 3.0: абзац 30842
    ns_pioneer "Есть!"
    # DOCX 3.0: абзац 30843
    "6O радостно захлопала в ладоши."
    # DOCX 3.0: абзац 30844
    ns_sixo "Молодец!"
    # DOCX 3.0: абзац 30844
    ns_sixo "Следующий!"
    # DOCX 3.0: абзац 30845
    "Я отошёл к скамейке, чтобы не стоять на траектории бегунов, и принялся смотреть."
    # DOCX 3.0: абзац 30845
    "Следующая девочка прошла маршрут куда основательнее: возле крокодила даже притормозила и строго погрозила ему пальцем."
    # DOCX 3.0: абзац 30846
    "Пионерка" "Не кусайся!"
    # DOCX 3.0: абзац 30847
    ns_semyon "После такого внушения он точно не посмеет."
    # DOCX 3.0: абзац 30848
    "6O рассмеялась."
    # DOCX 30849: Пауза
    # DOCX 3.0: абзац 30850
    "Спустя несколько минут ребята пошли на второй круг — уже не на скорость, а просто ради удовольствия."
    # DOCX 3.0: абзац 30850
    "Кто-то тут же подрисовал рядом с крокодилом мелких рыбёшек, кто-то накидал облаков над финишным флажком."
    # DOCX 3.0: абзац 30850
    "Серый асфальт быстро покрывался яркими цветными штрихами."
    # DOCX 3.0: абзац 30850
    "6O присела у края голубой лужи и вывела на её берегу маленькую утку."
    # DOCX 3.0: абзац 30851
    ns_semyon "А эта тоже из препятствий?"
    # DOCX 3.0: абзац 30852
    ns_sixo "Нет."
    # DOCX 3.0: абзац 30852
    ns_sixo "Она тут просто живёт."
    # DOCX 3.0: абзац 30853
    ns_semyon "Надеюсь, с крокодилом у неё налажен дипломатический контакт."
    # DOCX 3.0: абзац 30854
    ns_sixo "Конечно!"
    # DOCX 3.0: абзац 30854
    ns_sixo "Они дружат!"
    # DOCX 3.0: абзац 30855
    "Я ещё раз оценил размах крокодильей пасти."
    # DOCX 3.0: абзац 30856
    ns_semyon "Тогда я за неё спокоен."
    # DOCX 30857: Пауза
    # DOCX 3.0: абзац 30858
    "Когда ребята собрались уходить, один из них подхватил ракетки, лежавшие у скамейки."
    # DOCX 3.0: абзац 30859
    ns_pioneer "Спасибо!"
    # DOCX 3.0: абзац 30859
    ns_pioneer "Круто получилось!"
    # DOCX 3.0: абзац 30860
    ns_sixo "Приходите ещё!"
    # DOCX 3.0: абзац 30861
    "Она сложила чужие мелки обратно в коробку и отдала её ребятам, а свои жёлтый и голубой спрятала в нагрудный карман."
    # DOCX 3.0: абзац 30861
    "Пионеры помахали нам на прощание и убежали к спортплощадке."
    # DOCX 30862: SFX удаляющиеся голоса и шаги
    # DOCX 3.0: абзац 30863
    "6O осталась стоять над рисунком."
    # DOCX 3.0: абзац 30863
    "Она перевела взгляд с крокодила на голубую лужу, потом на маленькую утку у берега."
    # DOCX 3.0: абзац 30863
    "Я подошёл и встал рядом."
    # DOCX 3.0: абзац 30864
    ns_semyon "Ну что, отличное вышло развлечение."
    # DOCX 3.0: абзац 30865
    ns_sixo "Угу."
    # DOCX 3.0: абзац 30866
    "Но на этот раз улыбки на её лице не было."
    # DOCX 3.0: абзац 30866
    "Я проследил за её взглядом."
    # DOCX 3.0: абзац 30867
    ns_semyon "Что-то не так?"
    # DOCX 3.0: абзац 30868
    "6O покачала головой."
    # DOCX 3.0: абзац 30869
    ns_sixo "Просто вдруг подумала, что этот рисунок ведь всё равно сотрётся."
    # DOCX 3.0: абзац 30870
    ns_semyon "После первого хорошего ливня, скорее всего."
    # DOCX 3.0: абзац 30871
    "Она присела на корточки и подправила мелом стёртый ботинками край жёлтого островка."
    # DOCX 3.0: абзац 30872
    ns_sixo "Знаешь, я иногда боюсь проснуться."
    # DOCX 3.0: абзац 30873
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 30874
    "6O убрала мелок обратно в карман и поднялась."
    # DOCX 3.0: абзац 30875
    ns_sixo "Вдруг открою глаза — а ничего этого вокруг больше нет?"
    # DOCX 3.0: абзац 30876
    "Она обвела рукой залитую солнцем площадь."
    # DOCX 3.0: абзац 30877
    ns_sixo "Ни ребят, ни этих деревьев, ни нашего крокодила."
    # DOCX 3.0: абзац 30877
    ns_sixo "И придётся снова делать всё то же, что и раньше."
    # DOCX 3.0: абзац 30878
    "Я не нашёлся, что ответить сразу."
    # DOCX 3.0: абзац 30879
    ns_sixo "Наверное, поэтому мне всё время хочется что-то нарисовать."
    # DOCX 3.0: абзац 30879
    ns_sixo "Или успеть куда-нибудь сходить."
    # DOCX 3.0: абзац 30879
    ns_sixo "Пока ещё можно."
    # DOCX 3.0: абзац 30880
    ns_semyon "Я не знаю, куда нас вынесет после смены."
    # DOCX 3.0: абзац 30881
    "Она опустила глаза."
    # DOCX 3.0: абзац 30882
    ns_semyon "Но прямо сейчас мы всё ещё здесь."
    # DOCX 3.0: абзац 30882
    ns_semyon "И, насколько я вижу, в кармане у тебя ещё полно неизрасходованных мелков."
    # DOCX 3.0: абзац 30883
    "6O посмотрела на свой нагрудный карман."
    # DOCX 3.0: абзац 30884
    ns_sixo "Целых два!"
    # DOCX 3.0: абзац 30885
    ns_semyon "Уже серьёзный капитал."
    # DOCX 3.0: абзац 30886
    "Она улыбнулась и снова оглядела площадку."
    # DOCX 3.0: абзац 30887
    ns_sixo "Нет, двумя мелками я точно не отделаюсь."
    # DOCX 3.0: абзац 30888
    ns_semyon "Это почему?"
    # DOCX 3.0: абзац 30889
    ns_sixo "Потому что я хочу нарисовать весь наш сегодняшний день!"
    # DOCX 3.0: абзац 30890
    "Она широко развела руки."
    # DOCX 3.0: абзац 30891
    ns_sixo "На огромном рулоне бумаги!"
    # DOCX 3.0: абзац 30891
    ns_sixo "Чтобы туда влезли и лагерь, и ребята, и вообще всё!"
    # DOCX 3.0: абзац 30892
    ns_semyon "Боюсь, одного листа тебе действительно не хватит."
    # DOCX 3.0: абзац 30893
    ns_sixo "Тогда склею несколько!"
    # DOCX 3.0: абзац 30894
    "Она загорелась и глянула в сторону клубов."
    # DOCX 3.0: абзац 30895
    ns_sixo "Возьму ватман, карандаши, ещё мелков наберу."
    # DOCX 3.0: абзац 30895
    ns_sixo "Может, и краски найдутся!"
    # DOCX 3.0: абзац 30896
    ns_semyon "А моя задача какая?"
    # DOCX 3.0: абзац 30897
    "6O на мгновение задумалась."
    # DOCX 3.0: абзац 30898
    ns_sixo "Встречаемся через час у крыльца столовой."
    # DOCX 3.0: абзац 30898
    ns_sixo "Договорились?"
    # DOCX 3.0: абзац 30899
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 30900
    "Она ещё раз глянула на цветной асфальт."
    # DOCX 3.0: абзац 30901
    ns_sixo "Всё!"
    # DOCX 3.0: абзац 30901
    ns_sixo "Хватит стоять и гадать, что будет потом."
    # DOCX 3.0: абзац 30901
    ns_sixo "Сегодня ещё столько всего можно успеть!"
    # DOCX 3.0: абзац 30902
    "Я улыбнулся."
    # DOCX 3.0: абзац 30903
    ns_semyon "Только не выноси из кружка весь годовой запас бумаги."
    # DOCX 3.0: абзац 30904
    ns_sixo "Постараюсь!"
    # DOCX 3.0: абзац 30905
    "Она уже двинулась к дорожке, но резко затормозила и показала на скамейку."
    # DOCX 3.0: абзац 30906
    ns_sixo "Семён!"
    # DOCX 3.0: абзац 30906
    ns_sixo "Булочки забыл!"
    # DOCX 3.0: абзац 30907
    "Я обернулся: бумажный пакет преспокойно сидел в тени на краю досок."
    # DOCX 3.0: абзац 30908
    ns_semyon "Точно."
    # DOCX 3.0: абзац 30908
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 30909
    "Я подошёл и забрал пакет правой рукой."
    # DOCX 3.0: абзац 30909
    "6O дождалась, пока я его подниму, и махнула мне."
    # DOCX 3.0: абзац 30910
    ns_sixo "Через час!"
    # DOCX 3.0: абзац 30910
    ns_sixo "У столовой!"
    # DOCX 3.0: абзац 30911
    ns_semyon "Буду на месте!"
    # DOCX 3.0: абзац 30912
    "Она вприпрыжку понеслась в сторону клубов."
    # DOCX 30913: HIDE 6O
    hide ns_d1_sixo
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
    # DOCX 3.0: абзац 30914
    "Я проводил её взглядом, а потом снова посмотрел на зелёного крокодила посреди асфальта."
    # DOCX 3.0: абзац 30914
    "Рядом с ним сидела нарисованная утка, а в паре шагов за лужей развевался красный финишный флажок."
    # DOCX 3.0: абзац 30914
    "Я честно обошёл крокодила по чистому краю дорожки."
    # DOCX 3.0: абзац 30914
    "В конце концов, я сам видел, сколько зубов у него нарисовали."
    # DOCX 30915: JUMP V6D5_O6_DATE
    jump ns_lit_d5_o6a
