# -*- coding: utf-8 -*-
label ns_lit_d5_o6f1:
    $ save_name = "D5-O6F1 · Настоящее лето"
    $ ns_v611_scene = "D5-O6F1"
    $ ns_d1_scene_name = "Настоящее лето"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal" and ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 31481: BG интерьер домика 6O, вечер
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_ns_d3_bg05_cabin_day', 'int_ns_d3_bg05_cabin_day')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_ns_d3_bg05_cabin_day'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_ns_d3_bg05_cabin_day')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 31481: AMB ambience_int_cabin_night
        $ ns_play_ambience('ambience_int_cabin_night')
        # DOCX 31481: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 31481: SHOW 6O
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
        # DOCX 3.0: абзац 31482
        "К вечеру мы всё-таки победили геометрию домика и организовали достаточно длинную поверхность для панорамы."
        # DOCX 3.0: абзац 31482
        "Для этого пришлось придвинуть небольшой стол вплотную к кровати 6O, чтобы ватман лёг без заломов."
        # DOCX 3.0: абзац 31482
        "На столе уже горела тёплая настольная лампа."
        # DOCX 3.0: абзац 31482
        "6O переставила наши кружки с чаем на тумбочку, а я сдвинул коробку карандашей на самый край столешницы."
        # DOCX 3.0: абзац 31483
        ns_semyon "Вот теперь должно поместиться."
        # DOCX 3.0: абзац 31484
        "Она развязала ленточку и принялась осторожно раскатывать рулон."
        # DOCX 3.0: абзац 31484
        "Я придерживал правой ладонью ближний край бумаги, пока она расправляла дальний."
        # DOCX 31485: SFX шелест ватмана
        # DOCX 3.0: абзац 31486
        ns_sixo "Получилось!"
        # DOCX 3.0: абзац 31487
        "Она отступила на пару шагов, чтобы окинуть всю длину целиком."
        # DOCX 3.0: абзац 31487
        "В жёлтом свете настольной лампы карандашные штрихи заиграли по-другому — особенно живо смотрелись солнечные дорожки и яркая голубая полоса воды возле лодочной."
        # DOCX 3.0: абзац 31488
        ns_sixo "Семён, иди сюда!"
        # DOCX 3.0: абзац 31488
        ns_sixo "Отсюда гораздо лучше видно!"
        # DOCX 3.0: абзац 31489
        "Я придавил край листа коробкой карандашей и встал рядом с ней."
        # DOCX 3.0: абзац 31490
        ns_semyon "И правда."
        # DOCX 3.0: абзац 31490
        ns_semyon "При таком свете даже наши архитектурные вольности почти не бросаются в глаза."
        # DOCX 3.0: абзац 31491
        ns_sixo "Это не вольности!"
        # DOCX 3.0: абзац 31491
        ns_sixo "Это авторский стиль!"
        # DOCX 3.0: абзац 31492
        ns_semyon "Приношу официальные извинения."
        # DOCX 3.0: абзац 31493
        "Она рассмеялась."
        if ns_edition_flags.get('v6_o6_seam', '') == "give_map":
            # DOCX 3.0: абзац 31495
            "6O покосилась на свою сумку, прислонённую к ножке кровати."
            # DOCX 3.0: абзац 31496
            ns_sixo "Даже непривычно, что альбома внутри нет."
            # DOCX 3.0: абзац 31497
            ns_semyon "Завтра Девятка вернёт в целости."
            # DOCX 3.0: абзац 31498
            ns_sixo "Угу!"
            # DOCX 3.0: абзац 31498
            ns_sixo "Только сначала сверим мою карту с его записями."
            # DOCX 3.0: абзац 31499
            "Она подошла к столу и вытащила чистый листок."
            # DOCX 3.0: абзац 31500
            ns_sixo "Надо сразу записать, с какой точки я смотрела на сосны."
            # DOCX 3.0: абзац 31500
            ns_sixo "А то к утру ещё вылетит из головы что-нибудь важное."
            # DOCX 3.0: абзац 31501
            "Она набросала пару коротких пометок и положила листок рядом с сумкой."
            # DOCX 3.0: абзац 31502
            ns_semyon "Ну что, теперь со спокойной совестью можно выдохнуть?"
            # DOCX 3.0: абзац 31503
            ns_sixo "Да!"
            # DOCX 3.0: абзац 31504
            "Она снова повернулась к расстеленной панораме."
            # DOCX 3.0: абзац 31505
            ns_sixo "Как же здорово, что этот рисунок мы ему не отдали!"
            # DOCX 3.0: абзац 31506
            ns_semyon "Боюсь, наш масштаб окончательно сломал бы ему все графики."
            # DOCX 3.0: абзац 31507
            "Она рассмеялась."
        elif ns_edition_flags.get('v6_o6_seam', '') == "chalk_line":
            # DOCX 3.0: абзац 31509
            "6O склонилась над нарисованной лесной тропинкой."
            # DOCX 3.0: абзац 31510
            ns_sixo "А завтра сходим проверим нашу голубую полосочку!"
            # DOCX 3.0: абзац 31511
            ns_semyon "Только сначала согласуем время с Белой."
            # DOCX 3.0: абзац 31512
            ns_sixo "Помню!"
            # DOCX 3.0: абзац 31512
            ns_sixo "Придём вдвоём и будем смотреть строго с разрешённой стороны."
            # DOCX 3.0: абзац 31513
            ns_semyon "Именно."
            # DOCX 3.0: абзац 31514
            "Она на миг задумалась."
            # DOCX 3.0: абзац 31515
            ns_sixo "Надеюсь, её никто случайно не сотрёт до утра."
            # DOCX 3.0: абзац 31516
            ns_semyon "Если сотрёт, восстановим точно по твоей карте."
            # DOCX 3.0: абзац 31517
            ns_sixo "Точно!"
            # DOCX 3.0: абзац 31517
            ns_sixo "Как хорошо, что мы там ещё и камушек пририсовали!"
            # DOCX 3.0: абзац 31518
            "Она улыбнулась и вернулась к разглядыванию панорамы."
        else:
            # DOCX 3.0: абзац 31520
            "6O глянула в окно, за которым уже густели сумерки."
            # DOCX 3.0: абзац 31521
            ns_sixo "Интересно, как там дежурные возле поворота?"
            # DOCX 3.0: абзац 31522
            ns_semyon "Скоро их сменит следующая пара."
            # DOCX 3.0: абзац 31522
            ns_semyon "Если что-то пойдёт не так, они сразу доложат Белой."
            # DOCX 3.0: абзац 31523
            "Она кивнула."
            # DOCX 3.0: абзац 31524
            ns_sixo "Значит, сегодня мы уже точно никуда не побежим?"
            # DOCX 3.0: абзац 31525
            ns_semyon "Если только не случится срочный аврал."
            # DOCX 3.0: абзац 31526
            "Она перевела взгляд обратно на длинный ватман."
            # DOCX 3.0: абзац 31527
            ns_sixo "И хорошо."
            # DOCX 3.0: абзац 31527
            ns_sixo "Я его ещё толком даже рассмотреть не успела!"
        # DOCX 31529: Пауза
        # DOCX 3.0: абзац 31530
        "Я выудил из кармана шорт полосатый камушек и аккуратно положил его на свободный угол ватмана вместо пресс-папье."
        # DOCX 3.0: абзац 31530
        "6O сразу его приметила."
        # DOCX 3.0: абзац 31531
        ns_sixo "Наш талисман!"
        # DOCX 3.0: абзац 31532
        ns_semyon "Приступил к исполнению прямых должностных обязанностей."
        # DOCX 3.0: абзац 31533
        "Она наклонилась над камнем и провела пальцем по ровной белой полоске."
        # DOCX 3.0: абзац 31534
        ns_sixo "Надо было его тоже нарисовать!"
        # DOCX 3.0: абзац 31535
        ns_semyon "Место на бумаге ещё найдётся."
        # DOCX 3.0: абзац 31536
        "Она пробежалась глазами по свободным углам и остановилась на нашей лесной полянке."
        # DOCX 3.0: абзац 31537
        ns_sixo "Вот прямо здесь!"
        # DOCX 3.0: абзац 31538
        "Схватив серый карандаш, она старательно вывела рядом с нарисованным пледом маленький камушек с белой полосой."
        # DOCX 3.0: абзац 31538
        "Вышел он, правда, размером примерно с половину пледа."
        # DOCX 3.0: абзац 31538
        "Я ткнул пальцем в свежее пополнение."
        # DOCX 3.0: абзац 31539
        ns_semyon "Снова авторский масштаб?"
        # DOCX 3.0: абзац 31540
        ns_sixo "Зато сразу видно, что это наш камушек!"
        # DOCX 3.0: абзац 31541
        "Я рассмеялся."
        # DOCX 3.0: абзац 31541
        "Она отложила карандаш и затихла, разглядывая нарисованную полянку."
        # DOCX 3.0: абзац 31542
        ns_sixo "Семён, а ведь ещё сегодня утром тут вообще ничего не было."
        # DOCX 3.0: абзац 31543
        ns_semyon "На ватмане?"
        # DOCX 3.0: абзац 31544
        ns_sixo "Угу."
        # DOCX 3.0: абзац 31545
        "Она провела кончиками пальцев вдоль края бумаги — от самых ворот до лодочной."
        # DOCX 3.0: абзац 31546
        ns_sixo "А теперь я смотрю на любой уголок и сразу вспоминаю, что мы там делали."
        # DOCX 3.0: абзац 31547
        "Её палец остановился на центральной площади."
        # DOCX 3.0: абзац 31548
        ns_sixo "Вот тут рисовали крокодила."
        # DOCX 3.0: абзац 31548
        ns_sixo "А здесь ты едва не устроил озеро из компота."
        # DOCX 3.0: абзац 31549
        ns_semyon "Попрошу занести в протокол: компот едва не пролила ты."
        # DOCX 3.0: абзац 31550
        ns_sixo "Ой!"
        # DOCX 3.0: абзац 31550
        ns_sixo "И правда!"
        # DOCX 3.0: абзац 31551
        "Она рассмеялась."
        # DOCX 3.0: абзац 31551
        "Потом её взгляд снова опустился на полосатый камень на углу листа."
        # DOCX 3.0: абзац 31552
        ns_sixo "И даже такая крошечная вещь теперь напоминает мне о тебе."
        # DOCX 3.0: абзац 31553
        "Я посмотрел на неё."
        # DOCX 3.0: абзац 31553
        "Она поправила одну из косичек и обернулась ко мне полностью."
        # DOCX 3.0: абзац 31554
        ns_sixo "Знаешь, мне сегодня уже несколько раз хотелось тебе кое-что сказать."
        # DOCX 3.0: абзац 31555
        ns_semyon "И что же?"
        # DOCX 3.0: абзац 31556
        "Она заметно смутилась, но глаза не отвела."
        # DOCX 3.0: абзац 31557
        ns_sixo "Я тебя люблю, Семён."
        # DOCX 3.0: абзац 31558
        "Я улыбнулся."
        # DOCX 3.0: абзац 31559
        ns_semyon "А я тебя люблю."
        # DOCX 3.0: абзац 31560
        ns_sixo "Правда?"
        # DOCX 3.0: абзац 31561
        ns_semyon "Правда."
        # DOCX 3.0: абзац 31562
        "Она расцвела такой улыбкой, что лампа на столе показалась лишней."
        # DOCX 3.0: абзац 31563
        ns_sixo "Как же хорошо, что я всё-таки решилась сказать вслух!"
        # DOCX 3.0: абзац 31564
        ns_semyon "А я уже готовился выискивать признание где-нибудь в кустах на твоей панораме."
        # DOCX 3.0: абзац 31565
        ns_sixo "Можно было бы и нарисовать!"
        # DOCX 3.0: абзац 31566
        ns_semyon "Только мне пришлось бы потом расшифровывать твои условные обозначения."
        # DOCX 3.0: абзац 31567
        "Она решительно замотала головой."
        # DOCX 3.0: абзац 31568
        ns_sixo "Нет!"
        # DOCX 3.0: абзац 31568
        ns_sixo "Вот так намного лучше!"
        # DOCX 3.0: абзац 31569
        "Она шагнула ближе и подняла на меня глаза."
        # DOCX 3.0: абзац 31570
        ns_sixo "Семён, можно тебя поцеловать?"
        # DOCX 3.0: абзац 31571
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 31572
        "Она приподнялась на носки, а я наклонился ей навстречу."
        # DOCX 3.0: абзац 31572
        "Мы поцеловались — просто, тепло и без всякой суеты."
        # DOCX 3.0: абзац 31572
        "Отстранившись, она улыбнулась и взяла меня за правую руку."
        # DOCX 3.0: абзац 31573
        ns_sixo "Вот теперь этот день официально замечательный!"
        # DOCX 31574: Пауза
        # DOCX 3.0: абзац 31575
        "Через минуту она снова потянулась к разложенным на столе принадлежностям."
        # DOCX 3.0: абзац 31576
        ns_sixo "Подожди!"
        # DOCX 3.0: абзац 31576
        ns_sixo "Мне ещё одну деталь хочется добавить!"
        # DOCX 3.0: абзац 31577
        "Она достала из нагрудного кармана голубой мелок и подошла к ватману."
        # DOCX 3.0: абзац 31577
        "На чистом кусочке бумаги возле лесного поворота появилась аккуратная голубая звёздочка."
        # DOCX 3.0: абзац 31578
        ns_semyon "И что она означает?"
        # DOCX 3.0: абзац 31579
        ns_sixo "Вечер!"
        # DOCX 3.0: абзац 31580
        "Она положила мелок рядом с карандашами и повернулась ко мне."
        # DOCX 3.0: абзац 31581
        ns_sixo "Ой!"
        # DOCX 3.0: абзац 31581
        ns_sixo "У тебя волосы совсем растрепались."
        # DOCX 3.0: абзац 31582
        "Подойдя ближе, она поправила непослушную прядь у моего виска, попутно задев пальцами щёку."
        # DOCX 3.0: абзац 31582
        "В следующее мгновение её глаза округлились."
        # DOCX 3.0: абзац 31583
        ns_sixo "Ой!"
        # DOCX 3.0: абзац 31584
        ns_semyon "Что на этот раз?"
        # DOCX 3.0: абзац 31585
        "Она прижала ладонь ко рту, с трудом удерживаясь от смеха."
        # DOCX 3.0: абзац 31586
        ns_sixo "У тебя теперь щека голубая!"
        # DOCX 3.0: абзац 31587
        "Я шагнул к небольшому зеркалу у кровати."
        # DOCX 3.0: абзац 31587
        "На щеке и правда красовался отчётливый голубой мазок мела."
        # DOCX 3.0: абзац 31588
        ns_semyon "Замечательно."
        # DOCX 3.0: абзац 31588
        ns_semyon "Теперь у меня есть боевой художественный камуфляж."
        # DOCX 3.0: абзац 31589
        "6O рассмеялась."
        # DOCX 3.0: абзац 31590
        ns_sixo "Прямо под цвет озера!"
        # DOCX 3.0: абзац 31591
        ns_semyon "Очень практично."
        # DOCX 3.0: абзац 31591
        ns_semyon "Особенно если придётся прятаться внутри твоих рисунков."
        # DOCX 3.0: абзац 31592
        "Она вытащила чистый носовой платок и протянула мне."
        # DOCX 3.0: абзац 31592
        "Я стёр мел со щеки правой рукой и вернул ей платок."
        # DOCX 3.0: абзац 31593
        ns_sixo "Всё!"
        # DOCX 3.0: абзац 31593
        ns_sixo "Снова чистенький!"
        # DOCX 3.0: абзац 31594
        ns_semyon "Вопрос — надолго ли?"
        # DOCX 3.0: абзац 31595
        "Она глянула на собственные испачканные мелом пальцы и снова рассмеялась."
        # DOCX 31596: Пауза
        # DOCX 3.0: абзац 31597
        "Сполоснув руки, 6O вернулась к столу и взяла простой карандаш."
        # DOCX 3.0: абзац 31597
        "Рядом с голубой звёздочкой вырос контур фонаря, а прямо под ним — две крошечные человеческие фигурки."
        # DOCX 3.0: абзац 31597
        "У одной болтались две длинные косички, у другой торчали короткие волосы."
        # DOCX 3.0: абзац 31598
        ns_semyon "Это мы?"
        # DOCX 3.0: абзац 31599
        ns_sixo "Ага!"
        # DOCX 3.0: абзац 31600
        "Она быстро накидала вокруг фигурок несколько сосен."
        # DOCX 3.0: абзац 31601
        ns_sixo "Это мы вечером возвращаемся домой."
        # DOCX 3.0: абзац 31602
        "Я присмотрелся к маленьким силуэтам."
        # DOCX 3.0: абзац 31602
        "Лиц там, понятное дело, разобрать было невозможно."
        # DOCX 3.0: абзац 31603
        ns_semyon "Даже если тот голос каким-то чудом увидит наш ватман, вряд ли поймёт, кто здесь нарисован."
        # DOCX 3.0: абзац 31604
        "6O посмотрела на фигурки."
        # DOCX 3.0: абзац 31605
        ns_sixo "А нам ведь и так всё понятно."
        # DOCX 3.0: абзац 31606
        ns_semyon "Не поспоришь."
        # DOCX 3.0: абзац 31607
        "Она отложила карандаш."
        # DOCX 3.0: абзац 31608
        ns_sixo "И завтра можно будет ещё что-нибудь дорисовать!"
        # DOCX 3.0: абзац 31609
        ns_semyon "И послезавтра."
        # DOCX 3.0: абзац 31610
        "Она улыбнулась."
        # DOCX 3.0: абзац 31611
        ns_sixo "Тогда оставим немного чистого места!"
        # DOCX 3.0: абзац 31612
        "У самого края ватмана действительно белел нетронутый кусочек."
        # DOCX 3.0: абзац 31612
        "Я было хотел предложить забить его лесом, но вовремя передумал."
        # DOCX 3.0: абзац 31612
        "Пусть пока остаётся пустым."
        # DOCX 3.0: абзац 31612
        "Впереди у нас были ещё шестой и седьмой дни смены — успеет заполниться сам."
        # DOCX 3.0: абзац 31612
        "6O принесла с тумбочки кружки."
        # DOCX 3.0: абзац 31612
        "Свою я принял правой рукой, а она устроилась рядом со мной на краю кровати."
        # DOCX 3.0: абзац 31612
        "Мы не спеша пили чай и разглядывали нашу длинную панораму в тёплом свете лампы."
        # DOCX 3.0: абзац 31613
        ns_sixo "Семён?"
        # DOCX 3.0: абзац 31614
        ns_semyon "М-м?"
        # DOCX 3.0: абзац 31615
        ns_sixo "Мне кажется, вот это и есть самое настоящее лето."
        # DOCX 3.0: абзац 31616
        "Я посмотрел на развёрнутый рисунок, полосатый камушек на углу и забытый среди карандашей голубой мелок."
        # DOCX 3.0: абзац 31617
        ns_semyon "Знаешь, мне тоже."
        # DOCX 3.0: абзац 31618
        "Она прислонилась плечом к моему плечу."
        # DOCX 3.0: абзац 31618
        "За окном постепенно стихали вечерние голоса пионеров."
        # DOCX 31619: SET v6_d5_ending = "o6_rom"
        $ ns_edition_flags['v6_d5_ending'] = "o6_rom"
        # DOCX 31619: ENDING V6_O6_ROMANCE | complete
        # DOCX 31619: JUMP V6D5_TAG
        jump ns_lit_d5_taga
        # D5-O6F2. Настоящее лето
    else:
        # DOCX 31621: BG интерьер домика 6O, вечер
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_ns_d3_bg05_cabin_day', 'int_ns_d3_bg05_cabin_day')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_ns_d3_bg05_cabin_day'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_ns_d3_bg05_cabin_day')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 31621: AMB ambience_int_cabin_night
        $ ns_play_ambience('ambience_int_cabin_night')
        # DOCX 31621: MUSIC get_to_know_me_better
        $ ns_play_music('get_to_know_me_better', loop=True, restart=False, fadein=2.0)
        # DOCX 31621: SHOW 6O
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
        # DOCX 3.0: абзац 31622
        "Зайдя в домик, я бросил свёрнутый плед на край кровати, а пакет с оставшимися булочками пристроил на тумбочке рядом с двумя кружками остывающего чая."
        # DOCX 3.0: абзац 31622
        "6O быстро расчистила стол, сдвинула настольную лампу ближе к стене и уложила перед собой рулон."
        # DOCX 3.0: абзац 31623
        ns_sixo "Давай ещё раз посмотрим!"
        # DOCX 3.0: абзац 31624
        "Я помог развязать ленточку и придержал правой рукой ближний край бумаги."
        # DOCX 31625: SFX шелест ватмана
        # DOCX 3.0: абзац 31626
        "Целиком ватман на столе не умещался, так что пришлось прокручивать его по частям, как древний свиток."
        # DOCX 3.0: абзац 31626
        "6O с явным удовольствием разглядывала знакомые постройки."
        # DOCX 3.0: абзац 31627
        ns_sixo "Знаешь, я хочу завтра отнести его в художественный кружок."
        # DOCX 3.0: абзац 31627
        ns_sixo "Покажем всем ребятам!"
        # DOCX 3.0: абзац 31628
        ns_semyon "А если они выяснят, что от столовой до лодочной по нашей схеме физически не дойти?"
        # DOCX 3.0: абзац 31629
        ns_sixo "Тогда объясним, что это вовсе не карта!"
        # DOCX 3.0: абзац 31630
        ns_semyon "Договорились."
        # DOCX 3.0: абзац 31630
        ns_semyon "Так и запишем: художественное полотно, не предназначенное для навигации."
        # DOCX 3.0: абзац 31631
        "Она рассмеялась."
        # DOCX 3.0: абзац 31632
        ns_sixo "А ещё мне хочется нарисовать настоящую историю!"
        # DOCX 3.0: абзац 31633
        ns_semyon "С картинками и диалогами?"
        # DOCX 3.0: абзац 31634
        ns_sixo "Да!"
        # DOCX 3.0: абзац 31634
        ns_sixo "Только реплики для персонажей придумывать будешь ты."
        # DOCX 3.0: абзац 31634
        ns_sixo "У тебя смешнее выходит!"
        # DOCX 3.0: абзац 31635
        ns_semyon "Тогда предлагаю стартовать с чего-нибудь попроще."
        if ns_edition_flags.get('v6_o6_seam', '') == "give_map":
            # DOCX 3.0: абзац 31637
            "6O расстегнула сумку, но тут же спохватилась, что её альбом остался у Девятки."
            # DOCX 3.0: абзац 31638
            ns_sixo "Ой!"
            # DOCX 3.0: абзац 31638
            ns_sixo "Альбом-то я только завтра заберу."
            # DOCX 3.0: абзац 31639
            "Она шагнула к шкафу и вытащила оттуда тонкую чистую тетрадь."
            # DOCX 3.0: абзац 31640
            ns_sixo "Вот!"
            # DOCX 3.0: абзац 31640
            ns_sixo "В этой будем рисовать истории, а в альбоме пусть живут наблюдения."
        else:
            # DOCX 3.0: абзац 31642
            "6O достала из сумки альбом, покрутила его в руках и убрала обратно."
            # DOCX 3.0: абзац 31643
            ns_sixo "Нет, здесь у меня карта и все наблюдения."
            # DOCX 3.0: абзац 31643
            ns_sixo "Под историю лучше завести отдельную тетрадь!"
            # DOCX 3.0: абзац 31644
            "Она подошла к шкафу и достала чистую тонкую тетрадь."
        # DOCX 3.0: абзац 31646
        "6O положила тетрадь рядом с панорамой."
        # DOCX 3.0: абзац 31646
        "Я помог подкрутить лишний хвост ватмана, чтобы освободить место для рисования."
        # DOCX 31647: Пауза
        # DOCX 3.0: абзац 31648
        "Она раскрыла тетрадь и аккуратно разлиновала первую страницу на несколько прямоугольных кадров."
        # DOCX 3.0: абзац 31649
        ns_sixo "Так!"
        # DOCX 3.0: абзац 31649
        ns_sixo "Кто у нас будет главным героем?"
        # DOCX 3.0: абзац 31650
        "Я покосился на нарисованную на ватмане полянку."
        # DOCX 3.0: абзац 31651
        ns_semyon "Помнишь муравья, который сегодня деловито переползал через наш плед?"
        # DOCX 3.0: абзац 31652
        ns_sixo "Конечно!"
        # DOCX 3.0: абзац 31653
        ns_semyon "Предлагаю начать с него."
        # DOCX 3.0: абзац 31654
        "Она взяла простой карандаш и быстро набросала маленького муравья с огромными выразительными глазами."
        # DOCX 3.0: абзац 31655
        ns_sixo "А куда он шёл?"
        # DOCX 3.0: абзац 31656
        ns_semyon "На секретное совещание."
        # DOCX 3.0: абзац 31657
        "Она оторвалась от листа и подняла на меня взгляд."
        # DOCX 3.0: абзац 31658
        ns_sixo "Какое ещё совещание?"
        # DOCX 3.0: абзац 31659
        ns_semyon "Разведка доложила, что в секторе высадились два человека с булочками."
        # DOCX 3.0: абзац 31659
        ns_semyon "Надо срочно утвердить план по захвату продовольствия."
        # DOCX 3.0: абзац 31660
        "6O рассмеялась."
        # DOCX 3.0: абзац 31661
        ns_sixo "Нет!"
        # DOCX 3.0: абзац 31661
        ns_sixo "Он просто шёл домой!"
        # DOCX 3.0: абзац 31662
        ns_semyon "Ага, так он тебе всю правду и выложил."
        # DOCX 3.0: абзац 31663
        ns_sixo "Семён!"
        # DOCX 3.0: абзац 31663
        ns_sixo "Хватит сочинять заговор муравьёв!"
        # DOCX 3.0: абзац 31664
        ns_semyon "Ладно, сдаюсь."
        # DOCX 3.0: абзац 31664
        ns_semyon "Пусть будет мирная экспедиция за булочками."
        # DOCX 3.0: абзац 31665
        "Она прикинула вариант."
        # DOCX 3.0: абзац 31666
        ns_sixo "Вот так уже лучше!"
        # DOCX 3.0: абзац 31667
        "В соседнем кадре выстроилась целая делегация муравьёв вокруг внушительной хлебной крошки."
        # DOCX 3.0: абзац 31667
        "6O протянула мне карандаш."
        # DOCX 3.0: абзац 31668
        ns_sixo "Теперь твой ход!"
        # DOCX 3.0: абзац 31669
        "Я придвинул тетрадь и правой рукой аккуратно вывел над главным героем: «Товарищи! Обнаружен стратегический запас продовольствия!» 6O прочитала подпись и расхохоталась."
        # DOCX 3.0: абзац 31670
        ns_sixo "Они же муравьи, а не штабные офицеры!"
        # DOCX 3.0: абзац 31671
        ns_semyon "Хорошо, хорошо, исправляюсь."
        # DOCX 3.0: абзац 31672
        "Я стёр надпись ластиком и вписал новую реплику: «Ребята, я нашёл булочку! Зовите остальных!» Она заглянула в тетрадь."
        # DOCX 3.0: абзац 31673
        ns_sixo "Вот!"
        # DOCX 3.0: абзац 31673
        ns_sixo "Сразу видно, что он хочет поделиться!"
        # DOCX 3.0: абзац 31674
        ns_semyon "А я-то грешным делом думал, он всё в одиночку утащит."
        # DOCX 3.0: абзац 31675
        "Она перехватила карандаш и дорисовала рядом ещё одну небольшую крошку."
        # DOCX 3.0: абзац 31676
        ns_sixo "Нет!"
        # DOCX 3.0: абзац 31676
        ns_sixo "Пусть точно всем хватит!"
        # DOCX 31677: Пауза
        # DOCX 31678: SFX негромкие аккорды гитары за окном
        # DOCX 3.0: абзац 31679
        "Я поднял голову."
        # DOCX 3.0: абзац 31679
        "Знакомый перебор доносился с дорожки."
        # DOCX 3.0: абзац 31679
        "6O тоже прислушалась и подошла к распахнутому окну."
        # DOCX 3.0: абзац 31680
        ns_sixo "Девола!"
        # DOCX 3.0: абзац 31680
        ns_sixo "Это ты?"
        # DOCX 3.0: абзац 31681
        ns_devola "А кто же ещё?"
        # DOCX 3.0: абзац 31682
        ns_sixo "Мы сегодня огромный рисунок нарисовали!"
        # DOCX 3.0: абзац 31683
        ns_devola "Уже слышала."
        # DOCX 3.0: абзац 31683
        ns_devola "Говорят, его даже 21O одобрила."
        # DOCX 3.0: абзац 31684
        ns_sixo "Ага!"
        # DOCX 3.0: абзац 31684
        ns_sixo "Завтра в кружок понесём!"
        # DOCX 3.0: абзац 31685
        ns_devola "Тогда обязательно покажите."
        # DOCX 3.0: абзац 31685
        ns_devola "Хочу проверить, какой я у вас вышла."
        # DOCX 3.0: абзац 31686
        "6O растерянно обернулась ко мне."
        # DOCX 3.0: абзац 31687
        ns_sixo "Ой!"
        # DOCX 3.0: абзац 31687
        ns_sixo "А мы Деволу вообще нарисовали?"
        # DOCX 3.0: абзац 31688
        "Я покосился на прикрученную панораму."
        # DOCX 3.0: абзац 31689
        ns_semyon "Похоже, пока нет."
        # DOCX 3.0: абзац 31690
        ns_sixo "Завтра обязательно добавим!"
        # DOCX 3.0: абзац 31691
        ns_devola "И про гитару не забудьте!"
        # DOCX 3.0: абзац 31692
        ns_sixo "Хорошо!"
        # DOCX 31693: SFX гитарные аккорды постепенно удаляются
        # DOCX 3.0: абзац 31694
        "Она вернулась к столу и схватила коричневый карандаш."
        # DOCX 3.0: абзац 31695
        ns_sixo "Надо записать, иначе к утру вылетит из головы."
        # DOCX 3.0: абзац 31696
        "На внутренней стороне обложки появилась аккуратная пометка: «Девола с гитарой»."
        # DOCX 3.0: абзац 31697
        ns_semyon "С учётом населения лагеря нам скоро придётся склеивать ещё четыре листа ватмана."
        # DOCX 3.0: абзац 31698
        ns_sixo "А что?"
        # DOCX 3.0: абзац 31698
        ns_sixo "Сделаем вторую серию!"
        # DOCX 3.0: абзац 31699
        "Я рассмеялся."
        # DOCX 31700: Пауза
        # DOCX 3.0: абзац 31701
        "Мы вернулись к муравьиному комиксу."
        # DOCX 3.0: абзац 31701
        "6O набросала ещё пару кадров, где маленькая бригада дружно тащила хлебную крошку в сторону дома."
        # DOCX 3.0: абзац 31701
        "В последнем кадре один муравей остался стоять возле пустого места, где раньше лежала добыча."
        # DOCX 3.0: абзац 31702
        ns_sixo "А этот почему остался?"
        # DOCX 3.0: абзац 31703
        ns_semyon "Наверное, решил, что остальные про него забыли."
        # DOCX 3.0: абзац 31704
        "Она присмотрелась к рисунку."
        # DOCX 3.0: абзац 31705
        ns_sixo "Нет!"
        # DOCX 3.0: абзац 31705
        ns_sixo "Так не годится, они не должны его бросать!"
        # DOCX 3.0: абзац 31706
        "Я взял карандаш и пририсовал у края кадра маленькое облачко с репликой: «Ты чего отстал? Пошли с нами!» 6O прочитала надпись."
        # DOCX 3.0: абзац 31707
        ns_sixo "Вот так совсем другое дело."
        # DOCX 3.0: абзац 31708
        "Она тут же дорисовала второго муравья, вернувшегося за отставшим."
        # DOCX 3.0: абзац 31708
        "Потом отложила карандаш и посмотрела на меня."
        # DOCX 3.0: абзац 31709
        ns_sixo "Спасибо, Семён."
        # DOCX 3.0: абзац 31710
        ns_semyon "За правку сценария?"
        # DOCX 3.0: абзац 31711
        ns_sixo "Не только."
        # DOCX 3.0: абзац 31712
        "Она придвинула тетрадь ближе."
        # DOCX 3.0: абзац 31713
        ns_sixo "Мне нравится, что с тобой можно спокойно придумывать всякие глупости."
        # DOCX 3.0: абзац 31713
        ns_sixo "И ты не начинаешь объяснять, что это пустая трата времени или что пора заняться чем-нибудь серьёзным."
        # DOCX 3.0: абзац 31714
        ns_semyon "Ну, расследование муравьиного заговора я бы назвал делом государственной важности."
        # DOCX 3.0: абзац 31715
        "Она рассмеялась."
        # DOCX 3.0: абзац 31716
        ns_sixo "Спасибо, что ты мой друг!"
        # DOCX 3.0: абзац 31717
        ns_semyon "И тебе спасибо."
        # DOCX 3.0: абзац 31718
        "Она перевела взгляд на оставшуюся свободную полоску внизу листа."
        # DOCX 3.0: абзац 31719
        ns_sixo "Давай ещё один кадр добьём."
        # DOCX 3.0: абзац 31719
        ns_sixo "Последний на сегодня!"
        # DOCX 3.0: абзац 31720
        ns_semyon "И что там будет?"
        # DOCX 3.0: абзац 31721
        "Она снова взяла карандаш."
        # DOCX 3.0: абзац 31722
        ns_sixo "Сейчас увидишь!"
        # DOCX 3.0: абзац 31723
        "Под её рукой быстро проступили две фигурки за столом под светом настольной лампы."
        # DOCX 3.0: абзац 31723
        "Перед ними лежали раскрытая тетрадь и длинный свёрнутый рулон."
        # DOCX 3.0: абзац 31723
        "Одному персонажу достались две косички, а другому — аккуратный узкий пластырь на левом запястье."
        # DOCX 3.0: абзац 31724
        ns_semyon "Даже мою боевую травму учла."
        # DOCX 3.0: абзац 31725
        ns_sixo "Конечно!"
        # DOCX 3.0: абзац 31726
        "Она протянула мне карандаш."
        # DOCX 3.0: абзац 31727
        ns_sixo "Придумай финальную реплику!"
        # DOCX 3.0: абзац 31728
        "Я прикинул и написал под кадром: «Продолжим завтра?» 6O забрала карандаш и приписала рядом ответ: «Обязательно!» Она довольно улыбнулась."
        # DOCX 3.0: абзац 31729
        ns_sixo "Вот теперь точно закончено!"
        # DOCX 31730: Пауза
        # DOCX 31731: SFX отдалённый низкий гул
        # DOCX 3.0: абзац 31732
        "Я сразу обернулся к окну."
        # DOCX 3.0: абзац 31732
        "6O отложила тетрадь и тоже замерла, прислушиваясь."
        # DOCX 3.0: абзац 31732
        "Низкий ровный звук напоминал гул стабилизатора возле лесного поворота."
        # DOCX 3.0: абзац 31732
        "Впрочем, с такого расстояния было совершенно невозможно понять, штатная ли это работа или там снова что-то поехало."
        if ns_edition_flags.get('v6_o6_seam', '') == "chalk_line":
            # DOCX 3.0: абзац 31734
            ns_sixo "Семён, а если наша голубая полосочка завтра окажется в другом месте?"
            # DOCX 3.0: абзац 31735
            ns_semyon "Сначала убедимся, на месте ли сам камень."
            # DOCX 3.0: абзац 31735
            ns_semyon "Потом сверим всё с твоим рисунком."
            # DOCX 3.0: абзац 31736
            "Она нахмурилась, обдумывая."
            # DOCX 3.0: абзац 31737
            ns_sixo "А если камень останется на месте, но граница проступит дальше от него?"
            # DOCX 3.0: абзац 31738
            ns_semyon "Зафиксируем, с какой стороны её увидели, где стояли и в какое время."
            # DOCX 3.0: абзац 31739
            ns_sixo "И сосны рядом зарисуем, чтобы не сбиться?"
            # DOCX 3.0: абзац 31740
            ns_semyon "Да."
            # DOCX 3.0: абзац 31740
            ns_semyon "Только к самой границе ради рисунка лезть не станем."
            # DOCX 3.0: абзац 31741
            "6O кивнула."
            # DOCX 3.0: абзац 31741
            "Она достала из сумки альбом с наблюдениями и на свободном уголке страницы сделала пару коротких пометок."
            # DOCX 3.0: абзац 31742
            ns_sixo "Камень, полосочка, деревья, время…"
            # DOCX 3.0: абзац 31743
            "Она перечитала строчку."
            # DOCX 3.0: абзац 31744
            ns_sixo "Всё!"
            # DOCX 3.0: абзац 31744
            ns_sixo "Завтра ничего не упустим!"
            # DOCX 3.0: абзац 31745
            ns_semyon "Утром согласуем выход с Белой, а потом сходим вдвоём."
            # DOCX 3.0: абзац 31746
            ns_sixo "Угу!"
            # DOCX 3.0: абзац 31747
            "Она закрыла альбом и убрала его обратно в сумку."
        elif ns_edition_flags.get('v6_o6_seam', '') == "give_map":
            # DOCX 3.0: абзац 31749
            "6O покосилась на свою сумку."
            # DOCX 3.0: абзац 31750
            ns_sixo "Интересно, Девятка уже успел глянуть мою карту?"
            # DOCX 3.0: абзац 31751
            ns_semyon "Вполне возможно."
            # DOCX 3.0: абзац 31751
            ns_semyon "Утром спросим."
            # DOCX 3.0: абзац 31752
            ns_sixo "Значит, сначала поможем ему сверить записи, как обещали."
            # DOCX 3.0: абзац 31753
            ns_semyon "А потом вернёмся к рисункам."
            # DOCX 3.0: абзац 31754
            "Она улыбнулась."
            # DOCX 3.0: абзац 31755
            ns_sixo "Договорились!"
        else:
            # DOCX 3.0: абзац 31757
            "6O ещё несколько мгновений прислушивалась к ночи."
            # DOCX 3.0: абзац 31758
            ns_sixo "Там ведь сейчас стоят дежурные?"
            # DOCX 3.0: абзац 31759
            ns_semyon "Да."
            # DOCX 3.0: абзац 31759
            ns_semyon "И следующая смена выйдет строго по графику."
            # DOCX 3.0: абзац 31760
            ns_sixo "Тогда нам сегодня проверять ничего не нужно?"
            # DOCX 3.0: абзац 31761
            ns_semyon "Если понадобимся, Белая сама нас найдёт."
            # DOCX 3.0: абзац 31762
            "Она кивнула и вернулась к столу."
        # DOCX 3.0: абзац 31764
        "Далёкий гул постепенно растворился в обычном вечернем шуме лагеря."
        # DOCX 3.0: абзац 31764
        "За окном ровно горели фонари, по дорожке неспешно расходились по домикам пионеры."
        # DOCX 3.0: абзац 31764
        "Никаких признаков нового прохода видно не было."
        # DOCX 31765: Пауза
        # DOCX 3.0: абзац 31766
        "6O захлопнула тетрадь с нашей историей и положила её поверх коробки карандашей."
        # DOCX 3.0: абзац 31767
        ns_sixo "Завтра возьмём с собой!"
        # DOCX 3.0: абзац 31768
        ns_semyon "Главное — не перепутай её с исследовательскими материалами."
        # DOCX 3.0: абзац 31768
        ns_semyon "А то Девятка ещё начнёт всерьёз разбирать причины муравьиного заговора."
        # DOCX 3.0: абзац 31769
        "Она рассмеялась."
        # DOCX 3.0: абзац 31770
        ns_sixo "Семён!"
        # DOCX 3.0: абзац 31771
        "Я помог ей окончательно свернуть панораму, придерживая плотный ватман правой ладонью."
        # DOCX 3.0: абзац 31771
        "Она перевязала рулон ленточкой и уложила его на свободную полку."
        # DOCX 3.0: абзац 31771
        "После этого мы допили остывший чай."
        # DOCX 3.0: абзац 31771
        "6O собрала кружки, а я аккуратно свернул край пакета с булочками и оставил его на тумбочке."
        # DOCX 3.0: абзац 31772
        ns_semyon "Вот теперь наш художественный кружок официально закрывается до утра."
        # DOCX 3.0: абзац 31773
        "6O глянула на тетрадь."
        # DOCX 3.0: абзац 31774
        ns_sixo "До завтра!"
        # DOCX 3.0: абзац 31775
        "Я поднялся со стула и машинально проверил пластырь на левом запястье."
        # DOCX 3.0: абзац 31776
        ns_semyon "Ладно, пойду к себе."
        # DOCX 3.0: абзац 31776
        ns_semyon "Иначе завтра оба клюнем носом посреди всех наших планов."
        # DOCX 3.0: абзац 31777
        "Она проводила меня до порога."
        # DOCX 3.0: абзац 31778
        ns_sixo "Спокойной ночи, Семён!"
        # DOCX 3.0: абзац 31779
        ns_semyon "Спокойной ночи."
        # DOCX 3.0: абзац 31780
        "Я шагнул на крыльцо."
        # DOCX 31781: BG дорожка между жилыми домиками, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_night', 'ext_path_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_path_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_path_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 31781: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 31782
        "6O помахала мне из освещённого проёма."
        # DOCX 3.0: абзац 31782
        "Я махнул в ответ и пошёл к своему домику."
        # DOCX 31783: HIDE 6O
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
        # DOCX 3.0: абзац 31784
        "В кармане шорт лежал знакомый полосатый камушек."
        # DOCX 3.0: абзац 31784
        "Я достал его правой рукой и покрутил под ближайшим фонарём."
        # DOCX 3.0: абзац 31784
        "Обычный речной голыш, каких на берегу озера валяются сотни."
        # DOCX 3.0: абзац 31784
        "Но теперь, стоило на него взглянуть, перед глазами сразу всплывали длинная панорама, едва не пролитый компот и муравей, которому мы сочинили целую историю."
        # DOCX 3.0: абзац 31784
        "Я убрал камушек обратно в карман."
        # DOCX 3.0: абзац 31784
        "Впереди оставались ещё два дня смены."
        # DOCX 3.0: абзац 31784
        "Уже у самой двери своего домика я на всякий случай ещё раз проверил, на месте ли камушек."
        # DOCX 31785: SET v6_d5_ending = "o6_fr"
        $ ns_edition_flags['v6_d5_ending'] = "o6_fr"
        # DOCX 31785: ENDING V6_O6_FRIENDSHIP | complete
        # DOCX 31785: JUMP V6D5_TAG
        jump ns_lit_d5_taga
    jump ns_lit_d5_o21a
