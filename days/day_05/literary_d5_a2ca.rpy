# -*- coding: utf-8 -*-
label ns_lit_d5_a2ca:
    $ save_name = "D5-A2CA · Дрова, костёр и чужие правила"
    $ ns_v611_scene = "D5-A2CA"
    $ ns_d1_scene_name = "Дрова, костёр и чужие правила"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 29981: BG хозяйственный двор лагеря, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_utility_yard_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_utility_yard_day')
    show ns_d1_bg v611_ext_ns_utility_yard_day zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29981: Новый фон (нет в оригинальном БЛ): солнечный хозяйственный двор пионерлагеря у деревянного склада, навес с поленницей, стопки дощатых ящиков и ведро с ковшиком у стены







    # DOCX 29981: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 29981: MUSIC my_daily_life
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 29981: SHOW A2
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
    # DOCX 3.0: абзац 29982
    "У склада пионеры таскали ящики, под навесом перекладывали дрова."
    # DOCX 3.0: абзац 29982
    "Позвавший нас парень указал на список у столба."
    # DOCX 3.0: абзац 29983
    ns_pioneer "Там список."
    # DOCX 3.0: абзац 29983
    ns_pioneer "Надо подготовить всё к вечернему костру."
    # DOCX 3.0: абзац 29985
    ns_a2 "Дрова рассортировать, крупные поленья сложить отдельно, проход освободить…"
    # DOCX 3.0: абзац 29987
    ns_a2 "И обязательно уложить всё ровными рядами."
    # DOCX 3.0: абзац 29987
    ns_a2 "Будто дровам есть разница, под каким углом гореть."
    # DOCX 3.0: абзац 29988
    ns_semyon "Зато костёр будет строго по лагерному уставу."
    # DOCX 3.0: абзац 29989
    ns_a2 "Ага."
    # DOCX 3.0: абзац 29989
    ns_a2 "Ещё бы каждое полено пронумеровали и в журнал занесли."
    # DOCX 3.0: абзац 29990
    "Пионер показал свободный угол у стены и умчался."
    # DOCX 3.0: абзац 29991
    "A2 взялась за тяжёлые чурбаки."
    # DOCX 3.0: абзац 29991
    "Я собирал небольшие поленья, которые мог перенести правой рукой."
    # DOCX 29992: SFX стук деревянных поленьев
    # DOCX 3.0: абзац 29993
    "Под навесом остался ящик, доверху набитый древесными обрезками."
    # DOCX 3.0: абзац 29994
    ns_semyon "Слушай, давай хоть ящик перенесём вдвоём."
    # DOCX 3.0: абзац 29996
    ns_a2 "Думаешь, сама не дотащу?"
    # DOCX 3.0: абзац 29997
    ns_semyon "Думаю, вдвоём проще."
    # DOCX 3.0: абзац 29997
    ns_semyon "Особенно если пропихивать его между этими штабелями."
    # DOCX 3.0: абзац 29998
    "Между штабелями и стеной оставался узкий коридор."
    if ns_edition_flags.get('v6_closeness', 0) >= 1:
        # DOCX 3.0: абзац 30000
        ns_a2 "Ладно."
        # DOCX 3.0: абзац 30000
        ns_a2 "Помогай."
        # DOCX 3.0: абзац 30002
        ns_a2 "Берёшь правой."
        # DOCX 3.0: абзац 30002
        ns_a2 "Основной вес оставь на мне."
        # DOCX 3.0: абзац 30003
        ns_semyon "Вот видишь — даже обязанности распределять умеешь."
        # DOCX 3.0: абзац 30004
        ns_a2 "Только никому не болтай."
    else:
        # DOCX 3.0: абзац 30007
        ns_a2 "Возни больше, чем дела."
        # DOCX 3.0: абзац 30009
        ns_a2 "Ладно уж."
        # DOCX 3.0: абзац 30009
        ns_a2 "Берись с той стороны."
        # DOCX 3.0: абзац 30011
        ns_a2 "Только левой ничего не тяни."
        # DOCX 3.0: абзац 30011
        ns_a2 "Мне ещё не хватало тащить тебя обратно в медпункт."
        # DOCX 3.0: абзац 30012
        ns_semyon "Хорошо, мам."
        # DOCX 3.0: абзац 30012
        ns_semyon "Правой, так правой."
        # DOCX 3.0: абзац 30013
        ns_a2 "Вот без этого."
        # DOCX 3.0: абзац 30013
        ns_a2 "Руку береги."
    # DOCX 3.0: абзац 30015
    "Я ухватился за деревянную ручку правой рукой, а A2 подхватила противоположный край обеими ладонями."
    # DOCX 3.0: абзац 30016
    ns_a2 "Готов?"
    # DOCX 3.0: абзац 30017
    ns_semyon "Ага."
    # DOCX 3.0: абзац 30018
    "Мы приподняли ящик."
    # DOCX 3.0: абзац 30018
    "A2 взяла большую часть веса, я направлял свой край."
    # DOCX 3.0: абзац 30018
    "У стены пришлось развернуться боком."
    # DOCX 3.0: абзац 30019
    ns_a2 "Стой."
    # DOCX 3.0: абзац 30019
    ns_a2 "У тебя под ногами доска."
    # DOCX 3.0: абзац 30020
    "Я переступил через рейку."
    # DOCX 3.0: абзац 30021
    ns_semyon "Порядок."
    # DOCX 3.0: абзац 30022
    "Мы донесли ящик до свободного угла и одновременно опустили его на землю."
    # DOCX 30023: SFX глухой стук деревянного ящика о землю
    # DOCX 3.0: абзац 30024
    "Я разжал затёкшие пальцы."
    # DOCX 3.0: абзац 30025
    ns_a2 "Не тянет?"
    # DOCX 3.0: абзац 30026
    ns_semyon "Нет, всё в норме."
    # DOCX 3.0: абзац 30028
    ns_semyon "Кажется, остался последний пункт из списка."
    # DOCX 3.0: абзац 30029
    ns_a2 "Какой ещё?"
    # DOCX 3.0: абзац 30030
    ns_semyon "Уложить всё ровными рядами."
    # DOCX 3.0: абзац 30031
    "Одно длинное полено выпирало в проход; короткие чурки не ложились вровень."
    # DOCX 3.0: абзац 30031
    "A2 убрала торчащее полено наверх."
    # DOCX 3.0: абзац 30032
    ns_a2 "Вот это убрала, чтобы никто ногу не подвернул."
    # DOCX 3.0: абзац 30032
    ns_a2 "А остальное трогать не стану."
    # DOCX 3.0: абзац 30033
    ns_semyon "Но ряды кривые."
    # DOCX 3.0: абзац 30033
    ns_semyon "Что, так сложно подровнять?"
    # DOCX 3.0: абзац 30034
    ns_a2 "Ничего не обвалится, пройти можно."
    # DOCX 3.0: абзац 30034
    ns_a2 "Хочешь по ниточке — сам раскладывай."
    # DOCX 3.0: абзац 30036
    ns_semyon "...Ладно."
    # DOCX 3.0: абзац 30036
    ns_semyon "Проход важнее."
    # DOCX 3.0: абзац 30037
    ns_a2 "Вот и весь разговор."
    # DOCX 3.0: абзац 30038
    "Она отряхнула ладони и шагнула под навес."
    # DOCX 30039: Пауза
    # DOCX 3.0: абзац 30040
    "У стены стояло ведро с водой, на гвозде — вафельное полотенце."
    # DOCX 3.0: абзац 30040
    "A2 ополоснула руки из ковшика и передала мне."
    # DOCX 3.0: абзац 30040
    "Я смыл пыль, не намочив пластырь."
    # DOCX 3.0: абзац 30040
    "Под навесом было прохладно; ветер шевелил свёрнутый брезент."
    # DOCX 30041: SFX шелест брезента на ветру
    if ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 30043
        "A2 вытерла руки."
        # DOCX 3.0: абзац 30044
        ns_a2 "Терпеть не могу все эти разнарядки."
        # DOCX 3.0: абзац 30045
        ns_semyon "Даже когда они вполне толковые?"
        # DOCX 3.0: абзац 30046
        ns_a2 "Толковые ещё ладно."
        # DOCX 3.0: абзац 30046
        ns_a2 "А когда расписывают каждый шаг и заставляют делать по бумажке..."
        # DOCX 3.0: абзац 30046
        ns_a2 "даже если ты видишь, что на месте надо иначе."
        # DOCX 3.0: абзац 30046
        ns_a2 "Бесит."
        # DOCX 3.0: абзац 30047
        "Она повесила полотенце обратно на гвоздь."
        # DOCX 3.0: абзац 30048
        ns_a2 "И никто не спрашивает, хочу ли я вообще в это лезть."
        # DOCX 3.0: абзац 30050
        ns_semyon "Но сюда-то ты пришла сама."
        # DOCX 3.0: абзац 30053
        ns_a2 "Парень попросил помочь."
        # DOCX 3.0: абзац 30053
        ns_a2 "Я могла спокойно послать его дальше, но не захотела."
        # DOCX 3.0: абзац 30053
        ns_a2 "И дрова таскать мне, если честно, совсем не в тягость."
        # DOCX 3.0: абзац 30054
        ns_semyon "А вот читать инструкцию…"
        # DOCX 3.0: абзац 30055
        ns_a2 "Уже сильно хуже."
        # DOCX 3.0: абзац 30057
        ns_semyon "Значит, дело вовсе не в работе."
        # DOCX 3.0: абзац 30058
        ns_a2 "Само собой."
        # DOCX 3.0: абзац 30058
        ns_a2 "Просто сыта по горло тем, что за меня вечно решают, что я должна делать и чего должна хотеть."
        # DOCX 3.0: абзац 30060
        ns_a2 "Сегодня хотя бы никто не заставлял разгребать всё в одиночку."
        # DOCX 3.0: абзац 30061
        ns_semyon "И не придётся."
        # DOCX 3.0: абзац 30063
        ns_a2 "Посмотрим ещё, надолго ли хватит твоей хозяйственной удали."
        # DOCX 3.0: абзац 30064
        ns_semyon "Прошу учесть, что половина моей удали осталась лежать под яблоней."
        # DOCX 3.0: абзац 30065
        "A2 рассмеялась."
    else:
        # DOCX 3.0: абзац 30068
        ns_a2 "Неплохо управились."
        # DOCX 3.0: абзац 30069
        ns_semyon "Даже с моим урезанным комплектом рабочих рук?"
        # DOCX 3.0: абзац 30070
        ns_a2 "Ящик вдвоём и правда было удобнее тащить."
        # DOCX 3.0: абзац 30071
        ns_semyon "Занесу в личное дело."
        # DOCX 3.0: абзац 30073
        ns_a2 "Только не зазнавайся."
        # DOCX 3.0: абзац 30073
        ns_a2 "Дел здесь ещё хватает."
        # DOCX 3.0: абзац 30074
        ns_semyon "А я уже рассчитывал на досрочное освобождение."
    # DOCX 30077: Пауза
    # DOCX 3.0: абзац 30078
    "На солнце пахло свежими опилками."
    # DOCX 3.0: абзац 30078
    "A2 сверилась со списком: у стены ещё лежали свёрнутый брезент, пустые ящики и пять последних чурок."
    # DOCX 3.0: абзац 30080
    ns_a2 "Ну что, Семён?"
    # DOCX 3.0: абзац 30080
    ns_a2 "Главное закрыли."
    # DOCX 3.0: абзац 30080
    ns_a2 "Остались мелочи."
    # DOCX 3.0: абзац 30081
    "Порыв ветра стягивал край брезента с ящика."
    jump ns_lit_d5_a2cb
