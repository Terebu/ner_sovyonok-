# -*- coding: utf-8 -*-
label ns_lit_d4_b2w:
    $ save_name = "D4-B2W · 2B: ночная вахта у леса"
    $ ns_v611_scene = "D4-B2W"
    $ ns_d1_scene_name = "2B: ночная вахта у леса"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 21109: BG дорожка к северной окраине лагеря, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_sunset', 'ext_path_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21109: AMB стрекот сверчков, шелест сосновых крон
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 21110
    "До отбоя оставался примерно час, когда мы с 2B встретили Белую у дорожки, уходившей к северной кромке лагеря."
    # DOCX 3.0: абзац 21111
    "Она стояла под фонарём и вглядывалась в тропинку, терявшуюся между деревьями."
    # DOCX 21112: SHOW Белая
    show ns_ed_white pioneer_reserved_neutral as ns_d1_white at ns_middle(.5)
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
    # DOCX 3.0: абзац 21113
    ns_white "Хорошо, что вы вдвоём."
    # DOCX 3.0: абзац 21113
    ns_white "Не проверите северную кромку?"
    # DOCX 3.0: абзац 21114
    "2B остановилась."
    # DOCX 3.0: абзац 21115
    ns_twob "До старой сосны?"
    # DOCX 3.0: абзац 21116
    ns_white "Да."
    # DOCX 3.0: абзац 21116
    ns_white "К дальнему повороту не подходите."
    # DOCX 3.0: абзац 21116
    ns_white "И, пожалуйста, не расходитесь."
    # DOCX 3.0: абзац 21116
    ns_white "Подойдёт сменная пара — можете возвращаться."
    # DOCX 3.0: абзац 21117
    ns_semyon "А надолго мы туда?"
    # DOCX 3.0: абзац 21118
    "Белая взглянула на часы."
    # DOCX 3.0: абзац 21119
    ns_white "Не больше часа."
    # DOCX 3.0: абзац 21120
    "Я глянул на ближайший домик, потом на темнеющую тропинку."
    # DOCX 3.0: абзац 21121
    ns_semyon "Тогда предлагаю хотя бы запастись провизией."
    # DOCX 3.0: абзац 21122
    ns_twob "Какой именно?"
    # DOCX 3.0: абзац 21123
    ns_semyon "Чаем."
    # DOCX 3.0: абзац 21123
    ns_semyon "Не торчать же целый час под деревом с пустыми руками."
    # DOCX 3.0: абзац 21124
    "Белая улыбнулась."
    # DOCX 3.0: абзац 21125
    ns_white "Хорошо."
    # DOCX 3.0: абзац 21125
    ns_white "Только не затягивайте."
    # DOCX 21126: Пауза
    # DOCX 21127: BG крыльцо столовой, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 21128
    "На кухне удалось раздобыть небольшой термос с чаем, эмалированную кружку и бумажный пакет с сушками."
    # DOCX 3.0: абзац 21129
    "Я тщательно проверил, плотно ли закручена крышка термоса, продел пальцы правой руки в ручку эмалированной кружки и подхватил термос за тканевый ремешок."
    # DOCX 3.0: абзац 21129
    "Бумажный пакет с сушками удобно поместился в кармане шорт."
    # DOCX 3.0: абзац 21130
    "2B, ждавшая у ступенек, оглядела весь набор."
    # DOCX 3.0: абзац 21131
    ns_twob "Удобно нести?"
    # DOCX 3.0: абзац 21132
    "Я слегка приподнял правую руку."
    # DOCX 3.0: абзац 21133
    ns_semyon "Вполне."
    # DOCX 3.0: абзац 21133
    ns_semyon "Главное — не перепутать термос с кружкой и не пытаться пить прямо на ходу."
    # DOCX 3.0: абзац 21134
    "Она отступила на сухой край крыльца, пропуская меня."
    # DOCX 3.0: абзац 21134
    "От столовой мы свернули к северной окраине."
    # DOCX 21135: Пауза
    # DOCX 21136: BG тропинка у северной кромки лагеря, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21136: AMB шелест хвои, стрекот ночных насекомых
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 21136: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 21137
    "Стоило сойти с освещённой дорожки, как стало ясно, насколько бесшумно ходит 2B."
    # DOCX 3.0: абзац 21138
    "Под её ногами практически ничего не хрустело."
    # DOCX 3.0: абзац 21138
    "Зато каждый мой шаг сопровождался громким треском сухих веточек, шорохом хвои и мерным металлическим постукиванием кружки о корпус термоса."
    # DOCX 3.0: абзац 21139
    ns_semyon "Такое чувство, что рядом с тобой идёт лось с ведром."
    # DOCX 3.0: абзац 21140
    "2B обернулась."
    # DOCX 3.0: абзац 21141
    ns_twob "Старайся ставить ногу мягче."
    # DOCX 3.0: абзац 21141
    ns_twob "И не наступай на ветки."
    # DOCX 3.0: абзац 21142
    "Я глянул под ноги и попробовал повторить."
    # DOCX 3.0: абзац 21143
    "Первые несколько шагов вышли вполне сносно."
    # DOCX 3.0: абзац 21144
    "А потом я попал ботинком на торчащий из земли корень."
    # DOCX 3.0: абзац 21145
    "Подошва резко поехала по влажной коре."
    # DOCX 3.0: абзац 21146
    ns_semyon "Ой!"
    # DOCX 3.0: абзац 21147
    "Меня мотнуло в сторону, но 2B успела перехватить меня за правый локоть."
    # DOCX 3.0: абзац 21148
    "Термос качнулся на ремешке, кружка звонко стукнула о корпус."
    # DOCX 3.0: абзац 21149
    "Я переступил на сухую землю и поймал равновесие."
    # DOCX 3.0: абзац 21150
    ns_twob "Осторожнее."
    # DOCX 3.0: абзац 21151
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 21152
    "Она разжала пальцы, только убедившись, что я стою крепко."
    # DOCX 3.0: абзац 21153
    ns_twob "Запястье не задел?"
    # DOCX 3.0: абзац 21154
    "Я пошевелил пальцами левой руки."
    # DOCX 3.0: абзац 21155
    ns_semyon "Нет."
    # DOCX 3.0: абзац 21155
    ns_semyon "Даже термос не открылся."
    # DOCX 3.0: абзац 21156
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 21157
    ns_semyon "Рад, что безопасность термоса тоже входит в нашу задачу."
    # DOCX 3.0: абзац 21158
    ns_twob "Сейчас меня больше беспокоила твоя безопасность."
    # DOCX 3.0: абзац 21159
    ns_semyon "Термосу будет обидно это слышать."
    # DOCX 3.0: абзац 21160
    "Она тихо рассмеялась и пошла дальше — теперь заметно медленнее."
    # DOCX 21161: Пауза
    # DOCX 21162: BG северная кромка лагеря, старая сосна, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path2_night', 'ext_path2_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path2_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path2_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 21163
    "Мы остановились у старой сосны."
    # DOCX 3.0: абзац 21164
    "Отсюда ещё хорошо проглядывали тёплые фонари между жилыми домиками, но дальше, сразу за стволами старых сосен, начинался почти непроглядный тёмный лес."
    # DOCX 3.0: абзац 21165
    "2B оглядела ближний отрезок тропинки."
    # DOCX 3.0: абзац 21166
    "У самой сосны я нашёл плоский выступ корня и пристроил там термос с кружкой."
    if ns_edition_flags.get('v6_council_vote', '') == "open":
        # DOCX 3.0: абзац 21168
        ns_twob "Семён, насчёт сегодняшнего совета…"
        # DOCX 3.0: абзац 21169
        "Я повернулся к ней."
        # DOCX 3.0: абзац 21170
        ns_twob "Решение рассказать остальным про архив связано с определённым риском."
        # DOCX 3.0: абзац 21170
        ns_twob "Не все одинаково примут такие сведения."
        # DOCX 3.0: абзац 21171
        ns_semyon "Да уж."
        # DOCX 3.0: абзац 21171
        ns_semyon "Особенно запись Соколова."
        # DOCX 3.0: абзац 21172
        ns_twob "И всё-таки люди имеют право знать, с чем могут столкнуться."
        # DOCX 3.0: абзац 21173
        "Я поднял с земли сухую веточку и отбросил её подальше от термоса."
        # DOCX 3.0: абзац 21174
        ns_semyon "По-моему, куда хуже, если до каждого долетит своя версия."
        # DOCX 3.0: абзац 21174
        ns_semyon "Один услышит про старые ленты, другой — про почерк, а третий сложит всё вместе и придумает ещё что-нибудь сверху."
        # DOCX 3.0: абзац 21175
        ns_twob "Согласна."
        # DOCX 3.0: абзац 21175
        ns_twob "Тогда станет труднее отделить реальные факты от слухов."
        # DOCX 3.0: абзац 21176
        ns_semyon "Вот именно."
        # DOCX 3.0: абзац 21176
        ns_semyon "Нам и без чужой фантазии загадок хватает."
        # DOCX 3.0: абзац 21177
        "Она кивнула и снова повернулась к тропинке."
    elif ns_edition_flags.get('v6_council_vote', '') == "strict":
        # DOCX 3.0: абзац 21179
        "2B встала у края освещённой полосы и глянула назад, на дорожку, откуда мы пришли."
        # DOCX 3.0: абзац 21180
        ns_twob "По-моему, сегодня на совете приняли разумное решение."
        # DOCX 3.0: абзац 21181
        ns_semyon "Про организацию наблюдения?"
        # DOCX 3.0: абзац 21182
        ns_twob "Да."
        # DOCX 3.0: абзац 21182
        ns_twob "Если обстановка изменится, мы сможем быстрее перекрыть опасный участок."
        # DOCX 3.0: абзац 21182
        ns_twob "И будем знать, кто находится у границы."
        # DOCX 3.0: абзац 21183
        ns_semyon "Главное, чтобы 21O не ввела обязательное построение перед каждым выходом."
        # DOCX 3.0: абзац 21184
        "2B повернулась ко мне."
        # DOCX 3.0: абзац 21185
        ns_twob "В этом нет необходимости."
        # DOCX 3.0: абзац 21186
        ns_semyon "А строевой смотр?"
        # DOCX 3.0: абзац 21186
        ns_semyon "Равнение направо?"
        # DOCX 3.0: абзац 21186
        ns_semyon "Торжественная передача термоса новой смене?"
        # DOCX 3.0: абзац 21187
        "Она глянула на термос под сосной."
        # DOCX 3.0: абзац 21188
        ns_twob "Последнее можно провести без построения."
        # DOCX 3.0: абзац 21189
        "Я рассмеялся."
        # DOCX 3.0: абзац 21190
        ns_semyon "Приятно знать, что хотя бы здесь обойдёмся без лишней муштры."
    else:
        # DOCX 3.0: абзац 21192
        "2B некоторое время вслушивалась в ночной лес."
        # DOCX 3.0: абзац 21193
        ns_twob "Возможно, действительно лучше не тревожить остальных архивом, пока не закончим дополнительную проверку."
        # DOCX 3.0: абзац 21194
        ns_semyon "Надеюсь, к утру нащупаем хоть что-то дельное."
        # DOCX 3.0: абзац 21195
        "Она повернулась ко мне."
        # DOCX 3.0: абзац 21196
        ns_twob "А тебя самого беспокоит запись Соколова?"
        # DOCX 3.0: абзац 21197
        "Я присел у термоса, оперевшись правой ладонью о колено."
        # DOCX 3.0: абзац 21198
        ns_semyon "Было бы странно, если бы не беспокоила."
        # DOCX 3.0: абзац 21198
        ns_semyon "Особенно после того, как сравнили почерки."
        # DOCX 3.0: абзац 21199
        ns_twob "Ты допускаешь, что между вами есть какая-то связь?"
        # DOCX 3.0: абзац 21200
        ns_semyon "Допускаю."
        # DOCX 3.0: абзац 21200
        ns_semyon "Хотя пока не горю желанием заводить себе воображаемого двойника."
        # DOCX 3.0: абзац 21200
        ns_semyon "Мне и за одного Семёна временами отвечать тяжело."
        # DOCX 3.0: абзац 21201
        "Она слегка улыбнулась."
        # DOCX 3.0: абзац 21202
        ns_twob "Думаю, до новых данных это и не требуется."
        # DOCX 3.0: абзац 21203
        ns_semyon "Вот и договорились."
        # DOCX 3.0: абзац 21203
        ns_semyon "Пока в лагере числится только один официальный бездельник с моей фамилией."
    # DOCX 21205: Общая ветка
    # DOCX 3.0: абзац 21206
    "Я плотно зажал тёплый термос между коленями, осторожно открутил крышку правой рукой и положил её рядом на сухую хвою."
    # DOCX 3.0: абзац 21207
    "Поставил кружку на ровный корень и аккуратно плеснул чаю."
    # DOCX 3.0: абзац 21208
    "Над горячим напитком потянулся пар."
    # DOCX 3.0: абзац 21209
    ns_semyon "Будешь?"
    # DOCX 3.0: абзац 21210
    "2B повернулась ко мне."
    # DOCX 3.0: абзац 21211
    ns_twob "Спасибо."
    # DOCX 3.0: абзац 21212
    "Она забрала кружку, но садиться не стала."
    # DOCX 3.0: абзац 21213
    "Пока она пила, я заметил, как именно она встала возле сосны."
    # DOCX 3.0: абзац 21214
    "Стоило мне сдвинуться за пакетом с сушками, как 2B тут же сделала полшага в сторону."
    # DOCX 3.0: абзац 21215
    "И снова её плечо оказалось ровно между мной и лесом."
    # DOCX 3.0: абзац 21216
    "Я кивнул на свободное место между корнями."
    # DOCX 3.0: абзац 21217
    ns_semyon "Может, присядем?"
    # DOCX 3.0: абзац 21217
    ns_semyon "Не обязательно весь час стоять."
    # DOCX 3.0: абзац 21218
    ns_twob "Я пока постою."
    # DOCX 3.0: абзац 21219
    ns_semyon "Устать боишься?"
    # DOCX 3.0: абзац 21220
    ns_twob "Нет."
    # DOCX 3.0: абзац 21220
    ns_twob "Отсюда лучше видна тропинка."
    # DOCX 3.0: абзац 21221
    "Я огляделся."
    # DOCX 3.0: абзац 21222
    "Оттуда, куда я показывал, тропинка просматривалась ничем не хуже."
    # DOCX 3.0: абзац 21223
    ns_semyon "А если я пересяду вон туда?"
    # DOCX 3.0: абзац 21224
    "2B глянула на соседний корень."
    # DOCX 3.0: абзац 21225
    ns_twob "Лучше останься здесь."
    # DOCX 3.0: абзац 21226
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 21227
    "Ответила она не сразу."
    # DOCX 3.0: абзац 21228
    "Сделав ещё пару глотков, 2B опустила кружку."
    # DOCX 3.0: абзац 21229
    ns_twob "Я привыкла считать расстояние между собой и теми, кто рядом."
    # DOCX 3.0: абзац 21229
    ns_twob "Если появится угроза, от этого зависит, успею ли я вмешаться."
    # DOCX 3.0: абзац 21230
    "Она посмотрела в темноту между деревьями."
    # DOCX 3.0: абзац 21231
    ns_twob "Мне уже приходилось терять тех, кто шёл рядом со мной."
    # DOCX 3.0: абзац 21231
    ns_twob "Иногда хватает нескольких лишних шагов."
    # DOCX 3.0: абзац 21232
    "Я отпустил пакет с сушками."
    # DOCX 3.0: абзац 21233
    "Мне сразу вспомнился сегодняшний тяжёлый бак с киселём на кухне."
    # DOCX 3.0: абзац 21233
    "Тогда 2B забрала его вовсе не потому, что считала меня беспомощным."
    # DOCX 3.0: абзац 21233
    "Она просто прекрасно понимала, чем закончилась бы моя попытка дотащить его самостоятельно."
    # DOCX 3.0: абзац 21234
    "Но сейчас никакого тяжёлого бака между нами не стояло."
    # DOCX 3.0: абзац 21235
    "Я подвинулся, освобождая место возле ствола."
    # DOCX 3.0: абзац 21236
    ns_semyon "Слушай, я ведь не собираюсь лезть в лес или проверять дальний поворот."
    # DOCX 3.0: абзац 21237
    "2B посмотрела на меня."
    # DOCX 3.0: абзац 21238
    ns_semyon "Можем спокойно посидеть тут."
    # DOCX 3.0: абзац 21238
    ns_semyon "Услышим что-то — вместе вернёмся к остальным."
    # DOCX 3.0: абзац 21239
    "Я хлопнул правой ладонью по месту рядом с собой."
    # DOCX 3.0: абзац 21240
    ns_semyon "Рядом, а не за спиной."
    if (('romance' if ns_edition_flags.get('day3_two_b_walk', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 21242
        "2B ещё раз окинула взглядом тропинку, потом подошла и поставила кружку на широкий корень рядом с термосом."
        # DOCX 3.0: абзац 21243
        "Села так близко, что наши плечи почти коснулись."
        # DOCX 3.0: абзац 21244
        "Я положил правую ладонь на колено."
        # DOCX 3.0: абзац 21245
        "2B накрыла её своей."
        # DOCX 3.0: абзац 21246
        ns_twob "Рядом."
        # DOCX 3.0: абзац 21247
        "Я улыбнулся и сжал её пальцы."
        # DOCX 3.0: абзац 21248
        "Некоторое время мы просто слушали лес."
        # DOCX 3.0: абзац 21249
        "Ветер шумел в верхушках сосен, в кустах ровно стрекотали сверчки."
        # DOCX 3.0: абзац 21250
        "Я вспомнил про сушки."
        # DOCX 3.0: абзац 21251
        ns_semyon "Кстати, у нас тут остался внушительный запас продовольствия."
        # DOCX 3.0: абзац 21252
        "Она отпустила мою руку, чтобы я дотянулся до пакета."
        # DOCX 3.0: абзац 21253
        "Я развернул его на коленях и протянул ей сушку."
        # DOCX 3.0: абзац 21254
        "2B взяла её обеими руками и разломила пополам."
        # DOCX 3.0: абзац 21255
        "Одну половину оставила себе, вторую подала мне."
        # DOCX 3.0: абзац 21256
        ns_semyon "Можно было и целую взять."
        # DOCX 3.0: абзац 21257
        ns_twob "Можно."
        # DOCX 3.0: абзац 21258
        ns_semyon "Зачем тогда делить?"
        # DOCX 3.0: абзац 21259
        "Она посмотрела прямо на меня."
        # DOCX 3.0: абзац 21260
        ns_twob "Захотелось."
        # DOCX 3.0: абзац 21261
        "Я забрал половинку."
        # DOCX 3.0: абзац 21262
        ns_semyon "Железный аргумент."
        # DOCX 3.0: абзац 21263
        "Мы неспешно доели разделённую пополам сушку и по очереди допили весь горячий чай из одной эмалированной кружки."
        # DOCX 3.0: абзац 21264
        "Когда она снова поставила кружку у термоса, я протянул правую ладонь."
        # DOCX 3.0: абзац 21265
        "В этот раз 2B без раздумий взяла меня за руку."
    else:
        # DOCX 3.0: абзац 21267
        "2B посмотрела на предложенное место и наконец села рядом."
        # DOCX 3.0: абзац 21268
        ns_twob "Хорошо."
        # DOCX 3.0: абзац 21268
        ns_twob "Но продолжай следить за звуками."
        # DOCX 3.0: абзац 21269
        ns_semyon "Обязательно."
        # DOCX 3.0: абзац 21269
        ns_semyon "Если объявится белка с подозрительными намерениями, сразу доложу."
        # DOCX 3.0: абзац 21270
        ns_twob "Почему именно белка?"
        # DOCX 3.0: абзац 21271
        ns_semyon "Другого противника, с которым я сейчас справлюсь, придумать не вышло."
        # DOCX 3.0: абзац 21272
        "Она глянула на пакет с сушками."
        # DOCX 3.0: абзац 21273
        ns_twob "Оставишь еду открытой — вполне может появиться."
        # DOCX 3.0: абзац 21274
        "Я поскорее завернул край пакета."
        # DOCX 3.0: абзац 21275
        ns_semyon "Тогда нам нужно дополнительное вооружение."
        # DOCX 3.0: абзац 21276
        ns_twob "Какое?"
        # DOCX 3.0: абзац 21277
        ns_semyon "Метла."
        # DOCX 3.0: абзац 21277
        ns_semyon "Желательно с черенком, который 21O ещё не списала."
        # DOCX 3.0: абзац 21278
        "Она рассмеялась."
        # DOCX 3.0: абзац 21279
        ns_twob "Думаю, с белкой управимся и без неё."
        # DOCX 3.0: абзац 21280
        ns_semyon "Ладно."
        # DOCX 3.0: абзац 21280
        ns_semyon "Полагаюсь на твой опыт."
        # DOCX 3.0: абзац 21281
        "Она передала мне кружку."
        # DOCX 3.0: абзац 21282
        "Я сделал пару глотков и предложил ей сушку."
        # DOCX 3.0: абзац 21283
        "2B взяла одну, я вытянул себе другую."
        # DOCX 3.0: абзац 21284
        "Оставшийся чай мы допили по очереди, время от времени поглядывая на тёмную тропинку."
    # DOCX 21286: Общая ветка
    # DOCX 21287: Пауза
    # DOCX 21288: SFX приближающиеся шаги по лесной тропинке
    # DOCX 3.0: абзац 21289
    "Со стороны лагеря донеслись негромкие голоса."
    # DOCX 3.0: абзац 21290
    "Я убрал руку с колена, готовясь встать."
    # DOCX 3.0: абзац 21290
    "2B поднялась первой."
    # DOCX 3.0: абзац 21291
    "Между тёмными стволами сосен показались двое пионеров сменного дежурства — они уверенно направлялись прямо к нашей старой сосне."
    # DOCX 3.0: абзац 21292
    "Один махнул рукой."
    # DOCX 3.0: абзац 21293
    ns_pioneer "Мы на смену."
    # DOCX 3.0: абзац 21293
    ns_pioneer "Белая отправила."
    # DOCX 3.0: абзац 21294
    "2B шагнула навстречу."
    # DOCX 3.0: абзац 21295
    ns_twob "На этом участке ничего странного не было."
    # DOCX 3.0: абзац 21295
    ns_twob "Держитесь вместе и дальше сосны не ходите."
    # DOCX 3.0: абзац 21296
    ns_pioneer "Поняли."
    # DOCX 3.0: абзац 21297
    "Пока они устраивались у тропинки, я сунул остатки сушек обратно в карман."
    # DOCX 3.0: абзац 21298
    "2B подняла термос и придержала его, пока я правой рукой закручивал крышку."
    # DOCX 3.0: абзац 21299
    "Убедившись, что сидит плотно, я подхватил термос за ремешок и забрал кружку."
    # DOCX 3.0: абзац 21300
    ns_semyon "Ну что, теперь домой?"
    # DOCX 3.0: абзац 21301
    ns_twob "Да."
    # DOCX 3.0: абзац 21301
    ns_twob "Скоро отбой."
    # DOCX 3.0: абзац 21302
    "Я кивнул сменщикам, и мы двинулись обратно."
    # DOCX 21303: BG дорожка между жилыми домиками, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_night', 'ext_path_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21303: AMB стрекот сверчков, шелест листвы, отдалённые голоса пионеров
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 21304
    "Когда впереди между деревьями показались первые жёлтые лагерные фонари, я наконец перестал внимательно разглядывать землю перед каждым своим шагом."
    # DOCX 3.0: абзац 21305
    "2B поравнялась со мной."
    # DOCX 3.0: абзац 21306
    ns_semyon "Заметила?"
    # DOCX 3.0: абзац 21306
    ns_semyon "На обратном пути я уже куда меньше похож на лося."
    # DOCX 3.0: абзац 21307
    "2B прислушалась к постукиванию кружки о термос."
    # DOCX 3.0: абзац 21308
    ns_twob "Прогресс есть."
    # DOCX 3.0: абзац 21309
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 21309
    ns_semyon "Приятно заканчивать дежурство с хорошей характеристикой."
    # DOCX 3.0: абзац 21310
    "Она улыбнулась."
    # DOCX 3.0: абзац 21311
    "Весь оставшийся путь до освещённых жилых домиков мы спокойно прошли рядом, не торопясь расходиться до самого отбоя."
    # DOCX 21312: JUMP V6D4_NIGHT
    jump ns_lit_d4_nighta
