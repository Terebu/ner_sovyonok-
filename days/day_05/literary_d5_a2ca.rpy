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
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29981: Новый фон (нет в оригинальном БЛ): солнечный хозяйственный двор пионерлагеря у деревянного склада, навес с поленницей, стопки дощатых ящиков и ведро с ковшиком у стены
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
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
    "На хозяйственном дворе уже вовсю шла возня."
    # DOCX 3.0: абзац 29982
    "У стены склада несколько пионеров растаскивали дощатые ящики, а под навесом кто-то перекладывал дрова."
    # DOCX 3.0: абзац 29982
    "Позвавший нас парень заметил A2 и кивнул на приколотый к столбу листок."
    # DOCX 3.0: абзац 29983
    ns_pioneer "Там список."
    # DOCX 3.0: абзац 29983
    ns_pioneer "Надо подготовить всё к вечернему костру."
    # DOCX 3.0: абзац 29984
    "A2 подошла к навесу и пробежала глазами строчки."
    # DOCX 3.0: абзац 29985
    ns_a2 "Дрова рассортировать, крупные поленья сложить отдельно, проход освободить…"
    # DOCX 3.0: абзац 29986
    "С каждым новым пунктом её голос становился всё суше."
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
    "Она отошла от списка и оценила наваленные под навесом дрова."
    # DOCX 3.0: абзац 29990
    "Пионер показал свободный пятачок у стены склада, куда их нужно было перенести, и снова умчался к остальным."
    # DOCX 3.0: абзац 29991
    "A2 закатала рукава рубашки и взялась за дело."
    # DOCX 3.0: абзац 29991
    "Я стал собирать некрупные поленья, которые спокойно мог носить одной правой рукой."
    # DOCX 29992: SFX стук деревянных поленьев
    # DOCX 3.0: абзац 29993
    "Пока я пристраивал очередную охапку, A2 успела перетаскать несколько тяжёлых чурбаков."
    # DOCX 3.0: абзац 29993
    "Под навесом остался деревянный ящик, доверху набитый мелкими обрезками."
    # DOCX 3.0: абзац 29993
    "Она поставила последнее полено на край штабеля и отошла от площадки — только тогда я подошёл к ней."
    # DOCX 3.0: абзац 29994
    ns_semyon "Слушай, давай хоть ящик перенесём вдвоём."
    # DOCX 3.0: абзац 29995
    "A2 покосилась на него."
    # DOCX 3.0: абзац 29996
    ns_a2 "Думаешь, сама не дотащу?"
    # DOCX 3.0: абзац 29997
    ns_semyon "Думаю, вдвоём проще."
    # DOCX 3.0: абзац 29997
    ns_semyon "Особенно если пропихивать его между этими штабелями."
    # DOCX 3.0: абзац 29998
    "Она проследила за моим взглядом: между сложенными дровами и стеной склада оставался совсем узкий коридор."
    if ns_edition_flags.get('v6_closeness', 0) >= 1:
        # DOCX 3.0: абзац 30000
        ns_a2 "Ладно."
        # DOCX 3.0: абзац 30000
        ns_a2 "Помогай."
        # DOCX 3.0: абзац 30001
        "Она подошла к ящику и кивнула на ближайшую ко мне боковую ручку."
        # DOCX 3.0: абзац 30002
        ns_a2 "Берёшь правой."
        # DOCX 3.0: абзац 30002
        ns_a2 "Основной вес оставь на мне."
        # DOCX 3.0: абзац 30003
        ns_semyon "Вот видишь — даже обязанности распределять умеешь."
        # DOCX 3.0: абзац 30004
        ns_a2 "Только никому не болтай."
        # DOCX 3.0: абзац 30005
        "Я улыбнулся и встал со своей стороны."
    else:
        # DOCX 3.0: абзац 30007
        ns_a2 "Возни больше, чем дела."
        # DOCX 3.0: абзац 30008
        "Она взялась за край ящика, глянула на узкий проход и отпустила ручку."
        # DOCX 3.0: абзац 30009
        ns_a2 "Ладно уж."
        # DOCX 3.0: абзац 30009
        ns_a2 "Берись с той стороны."
        # DOCX 3.0: абзац 30010
        "Я шагнул ближе; она сразу кивнула на моё левое запястье."
        # DOCX 3.0: абзац 30011
        ns_a2 "Только левой ничего не тяни."
        # DOCX 3.0: абзац 30011
        ns_a2 "Мне ещё не хватало тащить тебя обратно в медпункт."
        # DOCX 3.0: абзац 30012
        ns_semyon "Слушаюсь, товарищ начальник хоздвора."
        # DOCX 3.0: абзац 30013
        ns_a2 "Вот без этого."
    # DOCX 3.0: абзац 30015
    "Я ухватился за деревянную ручку правой рукой, а A2 подхватила противоположный край обеими ладонями."
    # DOCX 3.0: абзац 30016
    ns_a2 "Готов?"
    # DOCX 3.0: абзац 30017
    ns_semyon "Ага."
    # DOCX 3.0: абзац 30018
    "Мы приподняли ящик."
    # DOCX 3.0: абзац 30018
    "На вид он казался легче, но A2 действительно вытянула на себе большую часть веса; мне оставалось только направлять свой край, чтобы не зацепить сложенные поленья."
    # DOCX 3.0: абзац 30018
    "У самой стены пришлось разворачиваться боком."
    # DOCX 3.0: абзац 30019
    ns_a2 "Стой."
    # DOCX 3.0: абзац 30019
    ns_a2 "У тебя под ногами доска."
    # DOCX 3.0: абзац 30020
    "Я глянул через плечо и переступил через брошенную на землю рейку."
    # DOCX 3.0: абзац 30021
    ns_semyon "Порядок."
    # DOCX 3.0: абзац 30022
    "Мы донесли ящик до свободного угла и одновременно опустили его на землю."
    # DOCX 30023: SFX глухой стук деревянного ящика о землю
    # DOCX 3.0: абзац 30024
    "Я разжал затёкшие пальцы."
    # DOCX 3.0: абзац 30024
    "A2 скользнула взглядом по моей руке."
    # DOCX 3.0: абзац 30025
    ns_a2 "Не тянет?"
    # DOCX 3.0: абзац 30026
    ns_semyon "Нет, всё в норме."
    # DOCX 3.0: абзац 30027
    "Она коротко кивнула и выпрямилась."
    # DOCX 3.0: абзац 30027
    "Я оглядел готовый штабель."
    # DOCX 3.0: абзац 30028
    ns_semyon "Кажется, остался последний пункт из списка."
    # DOCX 3.0: абзац 30029
    ns_a2 "Какой ещё?"
    # DOCX 3.0: абзац 30030
    ns_semyon "Уложить всё ровными рядами."
    # DOCX 3.0: абзац 30031
    "Она присмотрелась к поленнице."
    # DOCX 3.0: абзац 30031
    "Одно длинное полено заметно выпирало в проход, а несколько коротких чурок упрямо не желали ложиться вровень с остальными."
    # DOCX 3.0: абзац 30031
    "A2 выдернула торчащее полено и закинула его наверх."
    # DOCX 3.0: абзац 30032
    ns_a2 "Вот это убрала, чтобы никто ногу не подвернул."
    # DOCX 3.0: абзац 30032
    ns_a2 "А остальное трогать не стану."
    # DOCX 3.0: абзац 30033
    ns_semyon "Но ряды же кривые."
    # DOCX 3.0: абзац 30034
    ns_a2 "Зато ничего не обвалится и проход чистый."
    # DOCX 3.0: абзац 30034
    ns_a2 "Что важнее?"
    # DOCX 3.0: абзац 30035
    "Я ещё раз оглядел штабель."
    # DOCX 3.0: абзац 30036
    ns_semyon "Пожалуй, чистый проход."
    # DOCX 3.0: абзац 30037
    ns_a2 "Вот и весь разговор."
    # DOCX 3.0: абзац 30038
    "Она отряхнула древесную труху с ладоней и шагнула в тень под навес."
    # DOCX 30039: Пауза
    # DOCX 3.0: абзац 30040
    "У стены стояло ведро с чистой водой, а выше на гвозде висело жёсткое вафельное полотенце."
    # DOCX 3.0: абзац 30040
    "A2 зачерпнула ковшиком воды, ополоснула ладони и передала ковшик мне."
    # DOCX 3.0: абзац 30040
    "Я смыл древесную пыль с правой руки, аккуратно отводя левое запястье, чтобы снова не размочить пластырь."
    # DOCX 3.0: абзац 30040
    "Под навесом держалась приятная прохлада; налетевший ветер шевелил край свёрнутого брезента на оставшихся ящиках."
    # DOCX 30041: SFX шелест брезента на ветру
    if ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 30043
        "A2 вытерла руки и бросила косой взгляд на приколотый к столбу список."
        # DOCX 3.0: абзац 30044
        ns_a2 "Терпеть не могу все эти разнарядки."
        # DOCX 3.0: абзац 30045
        ns_semyon "Даже когда они вполне толковые?"
        # DOCX 3.0: абзац 30046
        ns_a2 "Толковые — ещё полбеды."
        # DOCX 3.0: абзац 30046
        ns_a2 "Но когда тебе расписывают каждый шаг, а потом требуют делать строго по бумажке, даже если на месте виднее, начинает бесить."
        # DOCX 3.0: абзац 30047
        "Она повесила полотенце обратно на гвоздь."
        # DOCX 3.0: абзац 30048
        ns_a2 "Особенно когда никто вообще не спрашивает, согласна ли ты в это лезть."
        # DOCX 3.0: абзац 30049
        "Я посмотрел на сложенные дрова."
        # DOCX 3.0: абзац 30050
        ns_semyon "Но сюда-то ты пришла сама."
        # DOCX 3.0: абзац 30051
        ns_a2 "Вот именно."
        # DOCX 3.0: абзац 30052
        "Она повернулась ко мне."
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
        # DOCX 3.0: абзац 30056
        "Я улыбнулся."
        # DOCX 3.0: абзац 30057
        ns_semyon "Значит, дело вовсе не в работе."
        # DOCX 3.0: абзац 30058
        ns_a2 "Само собой."
        # DOCX 3.0: абзац 30058
        ns_a2 "Просто сыта по горло тем, что за меня вечно решают, что я должна делать и чего должна хотеть."
        # DOCX 3.0: абзац 30059
        "Она перевела взгляд на ящик с обрезками, который мы перенесли вдвоём."
        # DOCX 3.0: абзац 30060
        ns_a2 "Сегодня хотя бы никто не заставлял разгребать всё в одиночку."
        # DOCX 3.0: абзац 30061
        ns_semyon "И не придётся."
        # DOCX 3.0: абзац 30062
        "Она задержала на мне взгляд, и в уголках глаз мелькнула короткая улыбка."
        # DOCX 3.0: абзац 30063
        ns_a2 "Посмотрим ещё, надолго ли хватит твоей хозяйственной удали."
        # DOCX 3.0: абзац 30064
        ns_semyon "Прошу учесть, что половина моей удали осталась лежать под яблоней."
        # DOCX 3.0: абзац 30065
        "A2 рассмеялась."
    else:
        # DOCX 3.0: абзац 30067
        "A2 окинула взглядом расчищенную площадку у стены склада."
        # DOCX 3.0: абзац 30068
        ns_a2 "Неплохо управились."
        # DOCX 3.0: абзац 30069
        ns_semyon "Даже с моим урезанным комплектом рабочих рук?"
        # DOCX 3.0: абзац 30070
        ns_a2 "Ящик вдвоём и правда было удобнее тащить."
        # DOCX 3.0: абзац 30071
        ns_semyon "Занесу в личное дело."
        # DOCX 3.0: абзац 30072
        "Она вернула полотенце на гвоздь."
        # DOCX 3.0: абзац 30073
        ns_a2 "Только не зазнавайся."
        # DOCX 3.0: абзац 30073
        ns_a2 "Дел здесь ещё хватает."
        # DOCX 3.0: абзац 30074
        ns_semyon "А я уже рассчитывал на досрочное освобождение."
        # DOCX 3.0: абзац 30075
        "Она улыбнулась."
    # DOCX 30077: Пауза
    # DOCX 3.0: абзац 30078
    "Я вышел из-под навеса и полной грудью вдохнул воздух."
    # DOCX 3.0: абзац 30078
    "На солнце крепко пахло свежими опилками и прогретой сосновой корой."
    # DOCX 3.0: абзац 30078
    "A2 подошла к столбу и провела пальцем по нижним строчкам списка."
    # DOCX 3.0: абзац 30078
    "У стены склада всё ещё лежал свёрнутый брезент, рядом стояло несколько пустых ящиков, которые надо было убрать, а пять последних чурок так и остались непристроенными у края."
    # DOCX 3.0: абзац 30078
    "Со стороны площади доносились голоса пионеров — часть ребят уже отработала и расходилась."
    # DOCX 3.0: абзац 30079
    "A2 глянула в их сторону, потом снова на листок."
    # DOCX 3.0: абзац 30080
    ns_a2 "Ну что, Семён?"
    # DOCX 3.0: абзац 30080
    ns_a2 "Главное закрыли."
    # DOCX 3.0: абзац 30080
    ns_a2 "Остались мелочи."
    # DOCX 3.0: абзац 30081
    "Она отступила от стены, повернулась ко мне и кивнула на брезент: порыв ветра уже стягивал его край с нижнего ящика."
    jump ns_lit_d5_a2cb
