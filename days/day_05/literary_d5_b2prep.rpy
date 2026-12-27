# -*- coding: utf-8 -*-
label ns_lit_d5_b2prep:
    $ save_name = "D5-B2PREP · Дежурство без формы"
    $ ns_v611_scene = "D5-B2PREP"
    $ ns_d1_scene_name = "Дежурство без формы"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 27983: BG служебный вход в столовую, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_dining_service_entrance_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_dining_service_entrance_day')
    show ns_d1_bg v611_ext_ns_dining_service_entrance_day zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 27983: AMB голоса со стороны кухни, звон посуды
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 27983: MUSIC my_daily_life
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 27984
    "У служебного входа в столовую нас встретила знакомая повариха — она как раз выносила пустой деревянный ящик из-под овощей."
    # DOCX 27985: SHOW 2B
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
    # DOCX 3.0: абзац 27986
    "Повариха" "О, помощники!"
    # DOCX 3.0: абзац 27986
    "Повариха" "Снова пожаловали?"
    # DOCX 3.0: абзац 27987
    "2B придержала дверь, давая ей спокойно пройти."
    # DOCX 3.0: абзац 27988
    ns_twob "Если нужны рабочие руки."
    # DOCX 3.0: абзац 27989
    "Повариха опустила ящик у стены и оглядела нас."
    # DOCX 3.0: абзац 27990
    "Повариха" "Груши порезать да плюшки сахарной пудрой присыпать."
    # DOCX 3.0: абзац 27990
    "Повариха" "Осилите?"
    # DOCX 3.0: абзац 27991
    "2B вопросительно повернулась ко мне."
    # DOCX 3.0: абзац 27992
    ns_semyon "Почему бы и нет?"
    # DOCX 3.0: абзац 27992
    ns_semyon "Груши всё-таки куда приятнее чистить, чем картошку."
    # DOCX 3.0: абзац 27993
    "Повариха" "Чистить их не надо, только порезать."
    # DOCX 3.0: абзац 27994
    ns_semyon "Тем более."
    # DOCX 3.0: абзац 27995
    "Она махнула рукой, пропуская нас внутрь."
    # DOCX 27996: BG кухня столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_day', 'ext_dining_hall_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 27996: AMB шум воды, звон кухонной посуды
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 27997
    "2B повесила холщовую сумку на свободный крючок возле двери."
    # DOCX 3.0: абзац 27997
    "Повариха вытащила из шкафа два свежих фартука и раздала нам."
    # DOCX 3.0: абзац 27997
    "Я накинул лямку через голову и попробовал завязать тесёмки за спиной."
    # DOCX 3.0: абзац 27997
    "Выходило откровенно коряво."
    # DOCX 3.0: абзац 27997
    "2B заметила, как я безуспешно пытаюсь подцепить короткий кончик пальцами левой руки."
    # DOCX 3.0: абзац 27998
    ns_twob "Помочь?"
    # DOCX 3.0: абзац 27999
    ns_semyon "Был бы очень признателен."
    # DOCX 3.0: абзац 28000
    "Я выпустил тесёмки и развернулся к ней спиной."
    # DOCX 3.0: абзац 28000
    "Она быстро и ловко завязала их аккуратным узлом."
    # DOCX 3.0: абзац 28001
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 28002
    ns_twob "Не за что."
    # DOCX 3.0: абзац 28003
    "Повариха кивнула в сторону раковины."
    # DOCX 3.0: абзац 28004
    "Повариха" "Сперва руки вымойте."
    # DOCX 3.0: абзац 28005
    "Я закатал рукава, вымыл ладони, стараясь не залить водой пластырь, и вытер их чистым полотенцем."
    # DOCX 3.0: абзац 28005
    "2B подошла к раковине следом за мной."
    # DOCX 3.0: абзац 28005
    "На разделочном столе уже стояли доска, нож, глубокая эмалированная миска и тарелка с вымытыми грушами."
    # DOCX 3.0: абзац 28005
    "На соседнем столе остывал противень со свежими плюшками."
    # DOCX 3.0: абзац 28006
    "Повариха" "Груши режьте дольками."
    # DOCX 3.0: абзац 28006
    "Повариха" "Сердцевины скидывайте отдельно, вот в эту плошку."
    # DOCX 3.0: абзац 28007
    "Она поставила рядом с доской небольшую пустую миску."
    # DOCX 3.0: абзац 28007
    "2B посмотрела на мои руки."
    # DOCX 3.0: абзац 28008
    ns_twob "Давай я буду резать груши пополам и вынимать сердцевины."
    # DOCX 3.0: абзац 28008
    ns_twob "А ты нарежешь уже ровные половинки."
    # DOCX 3.0: абзац 28009
    ns_semyon "Конвейерное разделение труда?"
    # DOCX 3.0: абзац 28010
    ns_twob "Так тебе не придётся придерживать скользкие круглые плоды левой рукой."
    # DOCX 3.0: абзац 28011
    ns_semyon "Логично."
    # DOCX 3.0: абзац 28012
    "Она взяла второй нож и придвинула свободную доску."
    # DOCX 3.0: абзац 28012
    "Я дождался первой подготовленной половинки и положил её срезом вниз."
    # DOCX 3.0: абзац 28012
    "Работая ножом правой рукой, я ровно нарезал грушу аккуратными продольными дольками."
    # DOCX 28013: SFX негромкий стук ножа о разделочную доску
    # DOCX 3.0: абзац 28014
    "2B оценила результат."
    # DOCX 3.0: абзац 28015
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 28016
    ns_semyon "Не слишком тонко вышло?"
    # DOCX 3.0: абзац 28017
    ns_twob "В самый раз."
    # DOCX 3.0: абзац 28018
    "Я сгрузил дольки в эмалированную миску, а на край моей доски уже легла следующая половинка."
    # DOCX 28019: Пауза
    # DOCX 3.0: абзац 28020
    "Довольно скоро тарелка с грушами опустела."
    # DOCX 3.0: абзац 28020
    "Я отложил нож и посмотрел на полную миску."
    # DOCX 3.0: абзац 28021
    ns_semyon "Вот бы и мешки с картошкой так же быстро заканчивались."
    # DOCX 3.0: абзац 28022
    ns_twob "Груши проще в обработке."
    # DOCX 3.0: абзац 28023
    ns_semyon "Да и личное отношение к ним у меня совсем другое."
    # DOCX 3.0: абзац 28024
    "Она глянула на последнюю маленькую дольку, забытую на краю доски."
    # DOCX 3.0: абзац 28025
    ns_twob "Я уже заметила."
    # DOCX 3.0: абзац 28026
    "Я переложил дольку в миску."
    # DOCX 3.0: абзац 28027
    ns_semyon "Всё до кусочка на месте."
    # DOCX 3.0: абзац 28027
    ns_semyon "Можешь пересчитать."
    # DOCX 3.0: абзац 28028
    "2B улыбнулась."
    # DOCX 3.0: абзац 28028
    "Повариха подошла к столу, одобрительно кивнула на нарезанные груши и забрала миску."
    # DOCX 3.0: абзац 28029
    "Повариха" "Молодцы, ровно вышло."
    # DOCX 3.0: абзац 28029
    "Повариха" "Теперь беритесь за плюшки."
    # DOCX 3.0: абзац 28029
    "Повариха" "Пудра в банке возле подноса, ситечко там же."
    # DOCX 3.0: абзац 28030
    "2B оставила нож на доске и перешла к соседнему столу."
    # DOCX 3.0: абзац 28030
    "Я собрал обрезки груш, выбросил их и отнёс пустую миску к мойке."
    if (('romance' if ns_edition_flags.get('day3_two_b_walk', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 28032
        "2B открыла банку с сахарной пудрой и зачерпнула немного в маленькое ситечко."
        # DOCX 3.0: абзац 28032
        "Она осторожно тряхнула им над противнем."
        # DOCX 3.0: абзац 28032
        "На первой плюшке тут же вырос внушительный белый сугроб."
        # DOCX 3.0: абзац 28033
        ns_semyon "По-моему, эта конкретная плюшка уже надёжно замаскирована."
        # DOCX 3.0: абзац 28034
        "2B критически посмотрела на горку."
        # DOCX 3.0: абзац 28035
        ns_twob "Переборщила?"
        # DOCX 3.0: абзац 28036
        ns_semyon "Немного."
        # DOCX 3.0: абзац 28036
        ns_semyon "Попробуй просто постукивать пальцем по ободку ситечка."
        # DOCX 3.0: абзац 28037
        "Она повторила движение."
        # DOCX 3.0: абзац 28037
        "Пудра посыпалась тонким, ровным слоем."
        # DOCX 3.0: абзац 28038
        ns_twob "Вот так?"
        # DOCX 3.0: абзац 28039
        ns_semyon "Идеально."
        # DOCX 3.0: абзац 28040
        "На следующем движении крошечное облачко пудры осело прямо у неё на щеке."
        # DOCX 3.0: абзац 28040
        "Я не удержался от улыбки."
        # DOCX 3.0: абзац 28041
        ns_twob "Что случилось?"
        # DOCX 3.0: абзац 28042
        "Я ткнул пальцем в собственную щёку."
        # DOCX 3.0: абзац 28043
        ns_semyon "У тебя тут производственная травма от обучения."
        # DOCX 3.0: абзац 28044
        "Она попробовала смахнуть пудру тыльной стороной ладони, но промахнулась мимо пятна."
        # DOCX 3.0: абзац 28045
        ns_semyon "Стой спокойно."
        # DOCX 3.0: абзац 28046
        "Я на миг метнулся к раковине, быстро сполоснул руки от грушевого сока, вытер их полотенцем и подошёл к 2B."
        # DOCX 3.0: абзац 28047
        ns_semyon "Можно?"
        # DOCX 3.0: абзац 28048
        "Она кивнула и слегка повернула лицо ко мне."
        # DOCX 3.0: абзац 28048
        "Я бережно стёр сахарную пудру с её щеки большим пальцем правой руки."
        # DOCX 3.0: абзац 28049
        ns_semyon "Готово."
        # DOCX 3.0: абзац 28050
        "2B посмотрела на меня, потом перевела взгляд на стопку чистых салфеток у подноса."
        # DOCX 3.0: абзац 28050
        "Она опустила ситечко на блюдце и взяла салфетку."
        # DOCX 3.0: абзац 28051
        ns_twob "Теперь твоя очередь."
        # DOCX 3.0: абзац 28052
        ns_semyon "А у меня что?"
        # DOCX 3.0: абзац 28053
        ns_twob "На подбородке осталась капля грушевого сока."
        # DOCX 3.0: абзац 28054
        "Я усмехнулся и не стал уворачиваться, пока она аккуратно вытирала след."
        # DOCX 3.0: абзац 28055
        ns_semyon "Выходит, взаимное обслуживание?"
        # DOCX 3.0: абзац 28056
        ns_twob "Скорее взаимное обучение."
        # DOCX 3.0: абзац 28057
        "Она убрала салфетку и улыбнулась."
        # DOCX 3.0: абзац 28058
        ns_twob "Зато с сахарной пудрой я теперь точно справлюсь сама."
        # DOCX 3.0: абзац 28059
        ns_semyon "Даже не сомневаюсь."
        # DOCX 3.0: абзац 28060
        "Она снова взялась за ситечко, а я занялся уборкой рабочего стола."
    else:
        # DOCX 3.0: абзац 28062
        "Пока 2B аккуратно присыпала плюшки сахарной пудрой, я протёр рабочий стол."
        # DOCX 3.0: абзац 28062
        "Когда всё было готово, повариха вернулась за подносом."
        # DOCX 3.0: абзац 28063
        "Повариха" "Хорошо потрудились."
        # DOCX 3.0: абзац 28063
        "Повариха" "Берите по штучке, пока тёплые."
        # DOCX 3.0: абзац 28064
        "2B положила ситечко на блюдце и посмотрела на меня."
        # DOCX 3.0: абзац 28065
        ns_twob "Проведём дегустацию?"
        # DOCX 3.0: абзац 28066
        ns_semyon "Раз начальство разрешило — грех отказываться."
        # DOCX 3.0: абзац 28067
        "Мы сполоснули руки и взяли по плюшке."
        # DOCX 3.0: абзац 28067
        "Я откусил край: тесто было мягким, с тонкой сладкой прослойкой внутри."
        # DOCX 3.0: абзац 28068
        ns_semyon "Отлично вышло."
        # DOCX 3.0: абзац 28069
        "2B попробовала свою."
        # DOCX 3.0: абзац 28070
        ns_twob "Согласна."
        # DOCX 3.0: абзац 28071
        "Она посмотрела на меня и показала пальцем на собственный нос."
        # DOCX 3.0: абзац 28072
        ns_twob "У тебя пудра."
        # DOCX 3.0: абзац 28073
        "Я мазнул по носу пальцем."
        # DOCX 3.0: абзац 28074
        ns_semyon "Стерлось?"
        # DOCX 3.0: абзац 28075
        ns_twob "Не до конца."
        # DOCX 3.0: абзац 28075
        ns_twob "Улики на месте."
        # DOCX 3.0: абзац 28076
        "Она протянула мне чистую бумажную салфетку."
        # DOCX 3.0: абзац 28076
        "Я вытер нос и полюбовался белым следом на бумаге."
        # DOCX 3.0: абзац 28077
        ns_semyon "С такими уликами отпираться от дегустации бессмысленно."
        # DOCX 3.0: абзац 28078
        ns_twob "Особенно с учётом пропавшей половины плюшки."
        # DOCX 3.0: абзац 28079
        "Я глянул на оставшийся кусочек в руке."
        # DOCX 3.0: абзац 28080
        ns_semyon "Значит, придётся немедленно уничтожить вещественное доказательство."
        # DOCX 3.0: абзац 28081
        "Она рассмеялась и вернулась к своей плюшке."
    # DOCX 28082: Пауза
    # DOCX 3.0: абзац 28083
    "Я отнёс доски и ножи к мойке."
    # DOCX 3.0: абзац 28083
    "Пока повариха колдовала у плиты над ужином, мы с 2B перемыли весь инвентарь и разложили его по местам."
    if ns_edition_flags.get('v6_closeness', 0) >= 1:
        # DOCX 3.0: абзац 28085
        "2B глянула на оставшиеся на подносе плюшки."
        # DOCX 3.0: абзац 28086
        ns_twob "Извините, а можно взять пару штук на вечернее дежурство?"
        # DOCX 3.0: абзац 28087
        "Повариха" "Конечно, берите."
        # DOCX 3.0: абзац 28087
        "Повариха" "Только в бумагу заверните, чтобы не зачерствели."
        # DOCX 3.0: абзац 28088
        ns_twob "Спасибо."
        # DOCX 3.0: абзац 28089
        ns_semyon "Уже составляешь рацион для ночной вахты?"
        # DOCX 3.0: абзац 28090
        ns_twob "Думаю, небольшое угощение там точно не помешает."
        # DOCX 3.0: абзац 28091
        ns_semyon "Особенно после нашей прогулки на вышку."
        # DOCX 3.0: абзац 28092
        "Она улыбнулась."
    # DOCX 3.0: абзац 28094
    "Когда стол был вытерт насухо, повариха оторвала лист чистой обёрточной бумаги и завернула несколько плюшек."
    # DOCX 3.0: абзац 28095
    "Повариха" "Держите на вечер, всё равно с запасом напекли."
    # DOCX 3.0: абзац 28096
    "2B приняла тёплый свёрток и положила его на полку рядом со своей сумкой."
    # DOCX 3.0: абзац 28096
    "Повариха обернулась к большому чайнику на плите."
    # DOCX 3.0: абзац 28097
    "Повариха" "Чаю вам залить?"
    # DOCX 3.0: абзац 28097
    "Повариха" "Сегодня со смородиновым листом."
    # DOCX 3.0: абзац 28098
    ns_semyon "Как считаешь, пойдёт для дежурства?"
    # DOCX 3.0: абзац 28099
    ns_twob "Вполне."
    # DOCX 3.0: абзац 28100
    "Повариха достала чистый термос, налила горячий чай и туго закрутила крышку."
    # DOCX 28101: SFX негромкий стук термоса о стол
    # DOCX 3.0: абзац 28102
    "Повариха" "Про кружки не забудьте."
    # DOCX 3.0: абзац 28103
    "2B кивнула на холщовую сумку у двери."
    # DOCX 3.0: абзац 28104
    ns_twob "Кружки у нас с собой."
    # DOCX 3.0: абзац 28105
    "Я развязал тесёмки фартука и снял его через голову; 2B сделала то же самое."
    # DOCX 3.0: абзац 28105
    "Мы повесили фартуки на крючки, после чего она сняла сумку и расстегнула клапан."
    # DOCX 3.0: абзац 28105
    "Прежде чем положить внутрь плюшки, она бережно сдвинула колоду карт и остальные вещи к стенке, чтобы не помять свёрток."
    # DOCX 3.0: абзац 28105
    "Потом застегнула сумку и перекинула ремень через плечо."
    # DOCX 3.0: абзац 28105
    "Я подхватил термос за ручку правой рукой."
    # DOCX 3.0: абзац 28106
    ns_twob "Не тяжело?"
    # DOCX 3.0: абзац 28107
    "Я качнул его в руке."
    # DOCX 3.0: абзац 28108
    ns_semyon "Ерунда."
    # DOCX 3.0: абзац 28108
    ns_semyon "Это же не бак с киселём."
    # DOCX 3.0: абзац 28109
    "Она улыбнулась."
    # DOCX 3.0: абзац 28110
    "Повариха" "Спасибо вам за помощь, ребята."
    # DOCX 3.0: абзац 28110
    "Повариха" "Идите в зал, сейчас ужин начнём раздавать."
    # DOCX 3.0: абзац 28111
    ns_semyon "И вам спасибо за чай."
    # DOCX 3.0: абзац 28112
    ns_twob "До свидания."
    # DOCX 3.0: абзац 28113
    "Повариха" "Хорошего вечера!"
    # DOCX 3.0: абзац 28114
    "Мы вышли через служебную дверь на свежий воздух."
    # DOCX 28115: BG ext_dining_hall_near_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_near_day', 'ext_dining_hall_near_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_near_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_near_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 28115: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 28116
    "У парадного входа в столовую уже выстраивалась очередь."
    # DOCX 3.0: абзац 28116
    "Мы обогнули корпус и встали в хвост; термос я держал вплотную к ноге за ручку, чтобы никого не задеть."
    # DOCX 3.0: абзац 28116
    "2B посмотрела на ребят впереди."
    # DOCX 3.0: абзац 28117
    ns_twob "Успели ровно к раздаче."
    # DOCX 3.0: абзац 28118
    ns_semyon "Надеюсь, нам достанутся наши плюшки."
    # DOCX 3.0: абзац 28119
    ns_twob "Даже если разберут — у нас есть стратегический запас."
    # DOCX 3.0: абзац 28120
    "Я покосился на её холщовую сумку."
    # DOCX 3.0: абзац 28121
    ns_semyon "Предусмотрительно."
    # DOCX 28122: Пауза
    # DOCX 3.0: абзац 28123
    "После ужина я вытащил термос из-под скамьи, и мы снова вышли на крыльцо."
    # DOCX 28124: BG лагерная дорожка возле столовой, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_path_near_dining_evening'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_path_near_dining_evening')
    show ns_d1_bg v611_ext_ns_path_near_dining_evening zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 28124: AMB вечерние голоса пионеров, шелест листвы
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 28125
    "2B поправила ремень сумки на плече."
    # DOCX 3.0: абзац 28125
    "Солнце уже клонилось к верхушкам сосен, окрашивая дорожку в мягкий вечерний свет."
    # DOCX 3.0: абзац 28126
    ns_semyon "Ну что, выдвигаемся на пост?"
    # DOCX 3.0: абзац 28127
    "2B посмотрела вдоль дорожки."
    # DOCX 3.0: абзац 28128
    ns_twob "Да."
    # DOCX 3.0: абзац 28128
    ns_twob "Лучше подойти заранее."
    # DOCX 3.0: абзац 28129
    ns_semyon "Только давай не выпьем весь чай до начала смены?"
    # DOCX 3.0: абзац 28130
    ns_twob "Постараемся удержаться."
    # DOCX 3.0: абзац 28131
    "Я перехватил ручку термоса поудобнее."
    # DOCX 3.0: абзац 28131
    "Мы спустились с крыльца и направились к развилке лагерных дорожек."
    # DOCX 28132: HIDE 2B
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
    # DOCX 28132: JUMP V6D5_B2_SEAM
    jump ns_lit_d5_b2seam
