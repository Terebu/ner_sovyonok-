# -*- coding: utf-8 -*-
label ns_lit_d5_o21f1:
    $ save_name = "D5-O21F1 · Право на собственный вечер"
    $ ns_v611_scene = "D5-O21F1"
    $ ns_d1_scene_name = "Право на собственный вечер"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal" and ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 32398: BG int_library_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_library_sunset', 'int_library_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_library_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_library_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 32398: AMB ambience_library_evening
        $ ns_play_ambience('ambience_library_day')
        # DOCX 32398: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 32398: SHOW 21O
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
        # DOCX 3.0: абзац 32399
        "Пропустив меня внутрь, 21O прикрыла дверь и положила ключ рядом с настольной лампой."
        # DOCX 3.0: абзац 32399
        "В библиотеке уже сгущались сумерки."
        # DOCX 3.0: абзац 32399
        "Она щёлкнула выключателем лампы, а я отнёс термос на небольшой столик возле шкафа."
        # DOCX 3.0: абзац 32399
        "21O выложила из сумки обе кружки и поставила их рядом."
        # DOCX 3.0: абзац 32400
        ns_semyon "Чай больше заваривать не будем?"
        # DOCX 3.0: абзац 32401
        ns_twentyone "На сегодня хватит."
        # DOCX 3.0: абзац 32401
        ns_twentyone "Иначе до утра не уснём."
        # DOCX 3.0: абзац 32402
        ns_semyon "Логично."
        # DOCX 3.0: абзац 32403
        "Я поправил пластырь на левом запястье и подошёл к рабочему столу."
        if ns_edition_flags.get('v6_o21_seam', '') == "report_now":
            # DOCX 3.0: абзац 32405
            "21O бросила короткий взгляд на верхний ящик."
            # DOCX 3.0: абзац 32406
            ns_twentyone "Кстати, Белая, когда принимала выписку из формуляра, не сочла нужным срочно собирать совет."
            # DOCX 3.0: абзац 32407
            ns_semyon "Значит, до завтра можем выдохнуть?"
            # DOCX 3.0: абзац 32408
            ns_twentyone "Да."
            # DOCX 3.0: абзац 32408
            ns_twentyone "Если ей понадобятся уточнения, она сама нас найдёт."
            # DOCX 3.0: абзац 32409
            "Она отодвинула подальше лежавшую на столе красную ручку."
            # DOCX 3.0: абзац 32410
            ns_twentyone "Возвращаться к этой теме сегодня я не собираюсь."
            # DOCX 3.0: абзац 32411
            ns_semyon "Не возражаю."
        else:
            # DOCX 3.0: абзац 32413
            "21O задержала взгляд на запертом верхнем ящике письменного стола."
            # DOCX 3.0: абзац 32414
            ns_semyon "Тянет ещё раз перепроверить формуляр?"
            # DOCX 3.0: абзац 32415
            ns_twentyone "Тянет."
            # DOCX 3.0: абзац 32415
            ns_twentyone "Но решение мы уже приняли."
            if ns_edition_flags.get('v6_o21_seam', '') == "tomorrow":
                # DOCX 3.0: абзац 32417
                ns_twentyone "Завтра утром достанем его и вдвоём отнесём Белой."
                # DOCX 3.0: абзац 32418
                ns_semyon "После завтрака."
                # DOCX 3.0: абзац 32419
                ns_twentyone "Непременно."
            else:
                # DOCX 3.0: абзац 32421
                ns_twentyone "Завтра сопоставим все записи."
                # DOCX 3.0: абзац 32421
                ns_twentyone "Если выйдем на что-то серьёзное, тянуть с передачей Белой не станем."
                # DOCX 3.0: абзац 32422
                ns_semyon "Как и договаривались."
            # DOCX 3.0: абзац 32424
            "Она мельком коснулась кармана, где лежал ключ от ящика."
            # DOCX 3.0: абзац 32425
            ns_twentyone "А сегодня оставим бумаги в покое."
        # DOCX 32427: Пауза
        # DOCX 3.0: абзац 32428
        "21O подошла к полке возле стола выдачи и сняла оттуда мой сборник."
        # DOCX 3.0: абзац 32429
        ns_twentyone "Между прочим, я закончила его подклеивать ещё утром."
        # DOCX 3.0: абзац 32430
        "Она принесла книгу в круг света от лампы и показала корешок."
        # DOCX 3.0: абзац 32430
        "Теперь страницы сидели плотно, а потёртая обложка больше не отслаивалась по углам."
        # DOCX 3.0: абзац 32430
        "Я осторожно принял сборник правой рукой."
        # DOCX 3.0: абзац 32431
        ns_semyon "Ничего себе."
        # DOCX 3.0: абзац 32431
        ns_semyon "Теперь он ещё пару десятилетий переживёт."
        # DOCX 3.0: абзац 32432
        ns_twentyone "При аккуратном обращении — вполне вероятно."
        # DOCX 3.0: абзац 32433
        "Она раскрыла книгу в самом конце."
        # DOCX 3.0: абзац 32433
        "За последней страницей оказался ровно вклеен чистый белый лист."
        # DOCX 3.0: абзац 32434
        ns_semyon "А это ещё зачем?"
        # DOCX 3.0: абзац 32435
        ns_twentyone "Решила, что тебе пригодится."
        # DOCX 3.0: абзац 32435
        ns_twentyone "Читатели иногда хотят оставить собственные пометки на полях или после финала."
        # DOCX 3.0: абзац 32436
        "Я провёл пальцем по гладкому краю бумаги."
        # DOCX 3.0: абзац 32437
        ns_semyon "И мне официально разрешается писать прямо в библиотечной книге?"
        # DOCX 3.0: абзац 32438
        ns_twentyone "На этом листе — разрешается."
        # DOCX 3.0: абзац 32439
        ns_semyon "А рисовать?"
        # DOCX 3.0: абзац 32440
        ns_twentyone "Если вдруг потянет на живопись."
        # DOCX 3.0: абзац 32441
        ns_semyon "А вписать рецепт сегодняшних горячих бутербродов?"
        # DOCX 3.0: абзац 32442
        "Она взглянула на меня, чуть приподняв брови."
        # DOCX 3.0: абзац 32443
        ns_twentyone "Только не вздумай использовать вместо закладки салфетку, которой вытирал пальцы после этих бутербродов."
        # DOCX 3.0: абзац 32444
        "Я рассмеялся."
        # DOCX 3.0: абзац 32445
        ns_semyon "Клянусь обращаться с твоей реставрацией предельно бережно."
        # DOCX 3.0: абзац 32446
        "21O улыбнулась и подвинула ко мне стул."
        # DOCX 3.0: абзац 32446
        "Я устроился возле лампы, положил сборник на стол и ещё раз провёл ладонью по обновлённому переплёту."
        # DOCX 3.0: абзац 32447
        ns_semyon "Спасибо."
        # DOCX 3.0: абзац 32447
        ns_semyon "Правда."
        # DOCX 3.0: абзац 32448
        ns_twentyone "Не за что."
        # DOCX 3.0: абзац 32448
        ns_twentyone "Мне было в удовольствие заниматься этой книгой."
        # DOCX 3.0: абзац 32449
        "Она принесла второй стул и села рядом."
        # DOCX 32450: Пауза
        # DOCX 3.0: абзац 32451
        "Я неспешно перелистнул несколько страниц."
        # DOCX 3.0: абзац 32451
        "21O молча наблюдала за мной, потом по привычке скосила глаза на запястье."
        # DOCX 3.0: абзац 32452
        ns_semyon "Уже пора расходиться?"
        # DOCX 3.0: абзац 32453
        "Она опустила руку."
        # DOCX 3.0: абзац 32454
        ns_twentyone "Нет."
        # DOCX 3.0: абзац 32455
        ns_semyon "Тогда зачем опять смотришь на часы?"
        # DOCX 3.0: абзац 32456
        ns_twentyone "Рефлекс."
        # DOCX 3.0: абзац 32457
        "Она расстегнула ремешок, сняла часы и положила их возле лампы циферблатом вниз."
        # DOCX 3.0: абзац 32457
        "Я улыбнулся."
        # DOCX 3.0: абзац 32458
        ns_semyon "Радикальная мера."
        # DOCX 3.0: абзац 32459
        ns_twentyone "Сегодня я и без того слишком часто пыталась вычислить, сколько минут осталось до следующего пункта."
        # DOCX 3.0: абзац 32460
        "Она перевела взгляд на раскрытую книгу."
        # DOCX 3.0: абзац 32461
        ns_twentyone "А сейчас поймала себя на том, что мне совершенно не хочется никуда уходить."
        # DOCX 3.0: абзац 32462
        ns_semyon "Можем ещё посидеть и почитать."
        # DOCX 3.0: абзац 32463
        ns_twentyone "Дело не в книге."
        # DOCX 3.0: абзац 32464
        "Я повернулся к ней."
        # DOCX 3.0: абзац 32464
        "Она подвинула стул ближе и положила ладонь на край стола."
        # DOCX 3.0: абзац 32465
        ns_twentyone "Я хочу остаться с тобой, Семён."
        # DOCX 3.0: абзац 32466
        "Я мягко захлопнул сборник."
        # DOCX 3.0: абзац 32467
        ns_semyon "Я тоже хочу побыть с тобой."
        # DOCX 3.0: абзац 32468
        "Она внимательно посмотрела мне в глаза."
        # DOCX 3.0: абзац 32469
        ns_twentyone "Даже если мы больше ничем полезным сегодня не займёмся?"
        # DOCX 3.0: абзац 32470
        ns_semyon "Мне вполне хватает того, что ты рядом."
        # DOCX 3.0: абзац 32471
        "Она улыбнулась."
        # DOCX 3.0: абзац 32471
        "Её пальцы медленно скользнули по столу к моей руке."
        # DOCX 3.0: абзац 32471
        "Я развернул правую ладонь, и она переплела свои пальцы с моими."
        # DOCX 3.0: абзац 32472
        ns_twentyone "Знаешь, мне правда очень понравился сегодняшний день."
        # DOCX 3.0: абзац 32473
        ns_semyon "Несмотря на пропущенный обед?"
        # DOCX 3.0: абзац 32474
        ns_twentyone "Вместе с пропущенным обедом."
        # DOCX 3.0: абзац 32475
        "Я рассмеялся."
        # DOCX 3.0: абзац 32475
        "Она негромко усмехнулась в ответ, а потом снова посмотрела на меня — уже совсем серьёзно."
        # DOCX 3.0: абзац 32476
        ns_twentyone "Семён, можно я тебя поцелую?"
        # DOCX 3.0: абзац 32477
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 32478
        "Она подалась вперёд."
        # DOCX 3.0: абзац 32478
        "Я наклонился навстречу, и мы поцеловались."
        # DOCX 3.0: абзац 32478
        "Отстранившись, 21O убрала выбившуюся прядь за ухо и улыбнулась."
        # DOCX 3.0: абзац 32479
        ns_semyon "Надеюсь, это хотя бы не подлежит обязательному учёту?"
        # DOCX 3.0: абзац 32480
        ns_twentyone "Исключительно личное дело."
        # DOCX 3.0: абзац 32481
        "Я рассмеялся."
        # DOCX 3.0: абзац 32481
        "Она опустила голову мне на плечо, и какое-то время мы просто сидели в тишине, никуда не спеша."
        # DOCX 32482: Пауза
        # DOCX 32483: SFX шелест ветвей за окном
        # DOCX 3.0: абзац 32484
        "Я окинул взглядом уходящие в полумрак книжные стеллажи."
        # DOCX 3.0: абзац 32485
        ns_semyon "Может, вытянем с полки ещё что-нибудь почитать?"
        # DOCX 3.0: абзац 32486
        "21O выпрямилась."
        # DOCX 3.0: абзац 32487
        ns_twentyone "Есть пожелания?"
        # DOCX 3.0: абзац 32488
        ns_semyon "Что-нибудь такое, где не нужно сверять архивные выписки."
        # DOCX 3.0: абзац 32489
        ns_twentyone "Посмотрим."
        # DOCX 3.0: абзац 32490
        "Она встала и подошла к ближайшему шкафу."
        # DOCX 3.0: абзац 32490
        "Я остался за столом, разглядывая чистый лист в конце своего сборника."
        # DOCX 3.0: абзац 32490
        "21O вела пальцем по корешкам, но вдруг замерла."
        # DOCX 3.0: абзац 32491
        ns_twentyone "Странно."
        # DOCX 3.0: абзац 32492
        "Я поднял голову."
        # DOCX 3.0: абзац 32493
        ns_semyon "Что случилось?"
        # DOCX 3.0: абзац 32494
        "Она указала на верхнюю полку."
        # DOCX 3.0: абзац 32494
        "Между двумя массивными томами пристроилась небольшая книга в потёртой тёмной обложке."
        # DOCX 3.0: абзац 32495
        ns_twentyone "Этой книги здесь не было."
        # DOCX 3.0: абзац 32496
        "Я поднялся и подошёл к шкафу."
        # DOCX 3.0: абзац 32497
        ns_semyon "Точно уверена?"
        # DOCX 3.0: абзац 32498
        ns_twentyone "Сегодня утром я проверяла именно эту полку."
        # DOCX 3.0: абзац 32498
        ns_twentyone "Между этими двумя томами оставался пустой просвет."
        # DOCX 3.0: абзац 32499
        "Она осторожно вытащила книгу и поднесла к настольной лампе."
        # DOCX 3.0: абзац 32499
        "На потёртом корешке не читалось ни одной буквы."
        # DOCX 3.0: абзац 32499
        "Я перевёл взгляд на свой сборник, оставшийся на столе."
        # DOCX 3.0: абзац 32500
        ns_semyon "Ещё одна книга без учётного номера?"
        # DOCX 3.0: абзац 32501
        "21O осмотрела обложку со всех сторон."
        # DOCX 3.0: абзац 32502
        ns_twentyone "Пока рано говорить."
        # DOCX 3.0: абзац 32502
        ns_twentyone "Сначала надо понять, как она вообще сюда попала."
        # DOCX 3.0: абзац 32503
        "Она положила находку на свободный край стола, отдельно от моего сборника."
        # DOCX 3.0: абзац 32504
        ns_semyon "Думаешь, это как-то связано с формуляром или голосом у поворота?"
        # DOCX 3.0: абзац 32505
        ns_twentyone "Не исключено."
        # DOCX 3.0: абзац 32505
        ns_twentyone "Но сейчас мы знаем ровно один факт: утром на этой полке её не было."
        # DOCX 3.0: абзац 32506
        ns_semyon "Может, кто-то из пионеров просто переставил?"
        # DOCX 3.0: абзац 32507
        ns_twentyone "Мог."
        # DOCX 3.0: абзац 32507
        ns_twentyone "Самое простое объяснение всегда проверяется первым."
        # DOCX 3.0: абзац 32508
        "Она ещё раз посмотрела на тёмный переплёт."
        # DOCX 3.0: абзац 32509
        ns_twentyone "Завтра сверю её по каталогу."
        # DOCX 3.0: абзац 32510
        ns_semyon "Помогу."
        # DOCX 3.0: абзац 32511
        "Она повернулась ко мне."
        # DOCX 3.0: абзац 32512
        ns_twentyone "Хорошо."
        # DOCX 3.0: абзац 32513
        "Я кивнул на наручные часы, лежавшие возле лампы."
        # DOCX 3.0: абзац 32514
        ns_semyon "Только завтра."
        # DOCX 3.0: абзац 32515
        "21O проследила за моим взглядом и улыбнулась."
        # DOCX 3.0: абзац 32516
        ns_twentyone "Договорились."
        # DOCX 3.0: абзац 32517
        "Она вернула незнакомую книгу обратно на полку, точно запомнив её место между двумя томами, и подошла ко мне."
        # DOCX 3.0: абзац 32517
        "Я придвинул её стул обратно к своему."
        # DOCX 3.0: абзац 32517
        "21O села рядом."
        # DOCX 3.0: абзац 32518
        ns_semyon "Впереди ещё два дня смены."
        # DOCX 3.0: абзац 32518
        ns_semyon "Успеем во всём разобраться."
        # DOCX 3.0: абзац 32519
        ns_twentyone "Надеюсь."
        # DOCX 3.0: абзац 32520
        "Она раскрыла мой сборник на странице, где мы остановились раньше."
        # DOCX 3.0: абзац 32521
        ns_twentyone "Продолжим?"
        # DOCX 3.0: абзац 32522
        ns_semyon "Давай."
        # DOCX 3.0: абзац 32523
        "Я устроился поудобнее, и она негромко начала читать вслух."
        # DOCX 3.0: абзац 32523
        "На столе рядом с нами лежали перевёрнутые циферблатом вниз часы."
        # DOCX 3.0: абзац 32523
        "Я осторожно подвинул их ближе к тёплому кругу лампы, так и не переворачивая."
        # DOCX 32524: SET v6_d5_ending = "o21_rom"
        $ ns_edition_flags['v6_d5_ending'] = "o21_rom"
        # DOCX 32524: ENDING V6_O21_ROMANCE | complete
        # DOCX 32524: JUMP V6D5_TAG
        jump ns_lit_d5_taga
        # D5-O21F2. Право на собственный вечер
    else:
        # DOCX 32526: BG int_library_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_library_sunset', 'int_library_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_library_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_library_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 32526: AMB ambience_library_evening
        $ ns_play_ambience('ambience_library_day')
        # DOCX 32526: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 32526: SHOW 21O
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
        # DOCX 3.0: абзац 32527
        "21O придержала дверь, пока я заносил внутрь термос."
        # DOCX 3.0: абзац 32527
        "В читальном зале уже сгущались сумерки, поэтому первым делом она щёлкнула выключателем настольной лампы."
        # DOCX 3.0: абзац 32527
        "Я поставил термос на столик у шкафа, а 21O достала из сумки обе кружки и выставила рядом."
        # DOCX 3.0: абзац 32528
        ns_semyon "Забавно выходит."
        # DOCX 3.0: абзац 32528
        ns_semyon "Целый день честно отдыхали, а под вечер всё равно вернулись на твоё рабочее место."
        # DOCX 3.0: абзац 32529
        "Она обвела взглядом тихий зал."
        # DOCX 3.0: абзац 32530
        ns_twentyone "Рабочим оно становится только тогда, когда я выполняю обязанности."
        # DOCX 3.0: абзац 32531
        ns_semyon "А сейчас?"
        # DOCX 3.0: абзац 32532
        ns_twentyone "Сейчас мы здесь просто читатели."
        # DOCX 3.0: абзац 32533
        "Я усмехнулся и придвинул стул к столу, стараясь не задеть спинку левым запястьем."
        if ns_edition_flags.get('v6_o21_seam', '') == "report_now":
            # DOCX 3.0: абзац 32535
            "21O скосила взгляд на верхний ящик письменного стола."
            # DOCX 3.0: абзац 32536
            ns_twentyone "Белая подтвердила, что изучит нашу выписку."
            # DOCX 3.0: абзац 32536
            ns_twentyone "Срочного сбора пока не требуется."
            # DOCX 3.0: абзац 32537
            ns_semyon "То есть на сегодня с бумагами покончено?"
            # DOCX 3.0: абзац 32538
            ns_twentyone "Если не всплывёт ничего экстренного."
            # DOCX 3.0: абзац 32539
            "Она взяла лежавшую у лампы красную ручку и убрала её в стаканчик к остальным письменным принадлежностям."
            # DOCX 3.0: абзац 32540
            ns_twentyone "Думаю, свою часть задачи мы выполнили."
            # DOCX 3.0: абзац 32541
            ns_semyon "Тогда предлагаю распорядиться остатком вечера по своему усмотрению."
            # DOCX 3.0: абзац 32542
            "Она улыбнулась."
            # DOCX 3.0: абзац 32543
            ns_twentyone "Согласна."
        else:
            # DOCX 3.0: абзац 32545
            "21O остановилась у стола и посмотрела на стопку листов с архивными выписками."
            # DOCX 3.0: абзац 32546
            ns_twentyone "Кстати, раз уж мы здесь, хочу привести одну вещь в порядок."
            # DOCX 3.0: абзац 32547
            ns_semyon "Опять работа?"
            # DOCX 3.0: абзац 32548
            ns_twentyone "Буквально пять минут."
            # DOCX 3.0: абзац 32548
            ns_twentyone "Чтобы завтра не перерывать всю папку в поисках нужной строки."
            # DOCX 3.0: абзац 32549
            "Она взяла чистый лист и аккуратно расчертила его на три столбца."
            # DOCX 3.0: абзац 32549
            "В первом встал год, во втором — суть архивной записи, в третьем осталось пустое поле для вопросов."
            # DOCX 3.0: абзац 32549
            "Первой легла строка про тысяча девятьсот восемьдесят первый год."
            # DOCX 3.0: абзац 32549
            "Она перенесла дату ровно так, как та значилась в документе, не додумывая ничего лишнего."
            # DOCX 3.0: абзац 32549
            "Следом вписала данные за тысяча девятьсот восемьдесят третий год и отметку о повторном пребывании в лагере."
            # DOCX 3.0: абзац 32549
            "Последняя строка относилась к тысяча девятьсот восемьдесят пятому году."
            # DOCX 3.0: абзац 32549
            "Напротив фамилии Соколов она аккуратно вывела небольшой вопросительный знак."
            # DOCX 3.0: абзац 32550
            ns_semyon "Почему именно здесь вопрос?"
            # DOCX 3.0: абзац 32551
            ns_twentyone "Пока не доказано, как эта запись стыкуется с остальными."
            # DOCX 3.0: абзац 32551
            ns_twentyone "Нельзя склеивать разные эпизоды в одну историю только ради красивого совпадения."
            # DOCX 3.0: абзац 32552
            "Я пробежал глазами таблицу."
            # DOCX 3.0: абзац 32553
            ns_semyon "Так и правда куда нагляднее."
            # DOCX 3.0: абзац 32554
            "Она ещё раз проверила написанное."
            if ns_edition_flags.get('v6_o21_seam', '') == "tomorrow":
                # DOCX 3.0: абзац 32556
                ns_twentyone "Завтра возьмём эту сводку вместе с формуляром."
                # DOCX 3.0: абзац 32556
                ns_twentyone "Белой будет проще понять, почему мы вообще за него зацепились."
                # DOCX 3.0: абзац 32557
                ns_semyon "Хорошо."
            else:
                # DOCX 3.0: абзац 32559
                ns_twentyone "Завтра продолжим сверку."
                # DOCX 3.0: абзац 32559
                ns_twentyone "Пока оставим таблицу в нашем общем деле."
                # DOCX 3.0: абзац 32560
                ns_semyon "А если выйдем на что-то по-настоящему опасное?"
                # DOCX 3.0: абзац 32561
                ns_twentyone "Сразу идём к Белой."
                # DOCX 3.0: абзац 32561
                ns_twentyone "Мы договаривались проверять документы, а не скрывать угрозу."
                # DOCX 3.0: абзац 32562
                ns_semyon "Полностью согласен."
            # DOCX 3.0: абзац 32564
            "Она вложила таблицу в папку, убрала её в верхний ящик и провернула ключ."
            # DOCX 32565: SFX щелчок замка
            # DOCX 3.0: абзац 32566
            ns_twentyone "Вот теперь точно закончила."
        # DOCX 32568: Пауза
        # DOCX 3.0: абзац 32569
        "Я встал и подошёл к полке у стола выдачи, где лежал мой сборник."
        # DOCX 3.0: абзац 32569
        "21O проследила за мной взглядом."
        # DOCX 3.0: абзац 32570
        ns_twentyone "Хочешь ещё почитать?"
        # DOCX 3.0: абзац 32571
        ns_semyon "Пожалуй, да."
        # DOCX 3.0: абзац 32571
        ns_semyon "Хотя мог бы заодно помочь тебе с книгами."
        # DOCX 3.0: абзац 32572
        "Она перевела взгляд на стеллажи."
        # DOCX 3.0: абзац 32573
        ns_twentyone "С какими именно?"
        # DOCX 3.0: абзац 32574
        ns_semyon "Ну, завтра тебе наверняка снова придётся разгребать бумаги, книги и прочие прелести библиотечной службы."
        # DOCX 3.0: абзац 32575
        ns_twentyone "Вполне вероятно."
        # DOCX 3.0: абзац 32576
        ns_semyon "Могу подключиться."
        # DOCX 3.0: абзац 32576
        ns_semyon "Только хотелось бы делать что-то осмысленнее, чем таскать стопки с полки на полку."
        # DOCX 3.0: абзац 32577
        "Она на пару мгновений задумалась."
        # DOCX 3.0: абзац 32578
        ns_twentyone "Тогда предлагаю вместе сверять записи."
        # DOCX 3.0: абзац 32578
        ns_twentyone "У тебя свежий взгляд — ты можешь заметить то, что я пропущу по привычке."
        # DOCX 3.0: абзац 32579
        ns_semyon "Даже если мои выводы не совпадут с твоими?"
        # DOCX 3.0: абзац 32580
        ns_twentyone "В таком случае разберём расхождения по пунктам."
        # DOCX 3.0: абзац 32581
        "Она подошла к столу и освободила место напротив своего стула."
        # DOCX 3.0: абзац 32582
        ns_twentyone "Мне правда нужен собеседник, который смотрит на факты под другим углом."
        # DOCX 3.0: абзац 32583
        ns_semyon "А я уж готовился, что мне выделят отдельную полку и присвоят инвентарный номер."
        # DOCX 3.0: абзац 32584
        "Она улыбнулась."
        # DOCX 3.0: абзац 32585
        ns_twentyone "Полку выделить могу."
        # DOCX 3.0: абзац 32585
        ns_twentyone "От номера пока воздержусь."
        # DOCX 3.0: абзац 32586
        ns_semyon "Блестяще."
        # DOCX 3.0: абзац 32586
        ns_semyon "А чёрный чай с двумя кусками сахара входит в условия контракта?"
        # DOCX 3.0: абзац 32587
        ns_twentyone "При наличии сахара на кухне."
        # DOCX 3.0: абзац 32588
        ns_semyon "Тогда сделка состоялась."
        # DOCX 3.0: абзац 32589
        "Она тихо рассмеялась."
        # DOCX 3.0: абзац 32590
        ns_twentyone "Договорились, Семён."
        # DOCX 3.0: абзац 32591
        "Я забрал сборник с полки и вернулся к столу."
        # DOCX 3.0: абзац 32591
        "21O достала свою книгу из шкафа и устроилась напротив."
        # DOCX 3.0: абзац 32591
        "Какое-то время мы читали каждый своё, изредка поднимая глаза, чтобы зачитать вслух удачную строчку."
        # DOCX 32592: Пауза
        # DOCX 32593: SFX негромкое тиканье настенных часов
        # DOCX 3.0: абзац 32594
        "Я перелистнул очередную страницу."
        # DOCX 3.0: абзац 32594
        "21O дочитала главу, вложила закладку и аккуратно закрыла книгу."
        # DOCX 3.0: абзац 32595
        ns_twentyone "Пожалуй, на сегодня хватит."
        # DOCX 3.0: абзац 32596
        ns_semyon "Уже?"
        # DOCX 3.0: абзац 32597
        "Она внимательно посмотрела на меня."
        # DOCX 3.0: абзац 32598
        ns_twentyone "Если продолжу, не успокоюсь, пока не доберусь до последней страницы."
        # DOCX 3.0: абзац 32599
        ns_semyon "Знакомая болезнь."
        # DOCX 3.0: абзац 32600
        "Она поднялась и пошла к шкафу, чтобы вернуть том на место."
        # DOCX 3.0: абзац 32600
        "Но, поставив книгу, вдруг задержалась у соседнего ряда."
        # DOCX 3.0: абзац 32601
        ns_twentyone "Подожди."
        # DOCX 3.0: абзац 32602
        "Я поднял голову от сборника."
        # DOCX 3.0: абзац 32603
        ns_semyon "Что там?"
        # DOCX 3.0: абзац 32604
        "Она склонилась ближе к полке."
        # DOCX 3.0: абзац 32605
        ns_twentyone "Странно."
        # DOCX 3.0: абзац 32605
        ns_twentyone "Утром этой книги здесь не было."
        # DOCX 3.0: абзац 32606
        "Я оставил сборник на столе и подошёл к ней."
        # DOCX 3.0: абзац 32606
        "Между двумя толстыми томами стояла небольшая книга в потёртой тёмной обложке."
        # DOCX 3.0: абзац 32607
        ns_semyon "Может, кто-то из пионеров вернул, пока мы ходили на причал?"
        # DOCX 3.0: абзац 32608
        ns_twentyone "Теоретически мог."
        # DOCX 3.0: абзац 32608
        ns_twentyone "Но утром я лично проверяла этот ряд — между этими двумя томами оставался пустой просвет."
        # DOCX 3.0: абзац 32609
        "Она осторожно вытянула книгу и поднесла к настольной лампе."
        # DOCX 3.0: абзац 32609
        "Я наклонился ближе."
        # DOCX 3.0: абзац 32609
        "По обрезу нескольких страниц тянулась неровная серая полоска."
        # DOCX 3.0: абзац 32609
        "21O развернула страницы шире."
        # DOCX 3.0: абзац 32610
        ns_semyon "Похоже на ту серую кромку возле лесного поворота."
        # DOCX 3.0: абзац 32611
        "Она придирчиво изучила бумагу."
        # DOCX 3.0: абзац 32612
        ns_twentyone "Внешнее сходство есть."
        # DOCX 3.0: абзац 32613
        ns_semyon "Думаешь, след шва?"
        # DOCX 3.0: абзац 32614
        ns_twentyone "Пока оснований для такого вывода недостаточно."
        # DOCX 3.0: абзац 32614
        ns_twentyone "Бумага могла отсыреть или испачкаться задолго до того, как мы вообще оказались в этом лагере."
        # DOCX 3.0: абзац 32615
        "Она положила незнакомую книгу на стол — строго отдельно от моего сборника."
        # DOCX 3.0: абзац 32616
        ns_twentyone "Достоверно мы знаем одно: утром её на этой полке не было."
        # DOCX 3.0: абзац 32616
        ns_twentyone "Остальное подлежит проверке."
        # DOCX 3.0: абзац 32617
        "Я покосился на серую полосу."
        # DOCX 3.0: абзац 32618
        ns_semyon "И снова работа на завтра."
        # DOCX 3.0: абзац 32619
        ns_twentyone "Похоже на то."
        # DOCX 3.0: абзац 32620
        "Она взяла чистый листок и коротко зафиксировала номер полки, время обнаружения и состояние страниц."
        if ns_edition_flags.get('v6_o21_seam', '') == "report_now":
            # DOCX 3.0: абзац 32622
            ns_twentyone "Завтра сообщим Белой и об этой книге."
            # DOCX 3.0: абзац 32622
            ns_twentyone "Возможно, она свяжет её с уже переданной выпиской."
            # DOCX 3.0: абзац 32623
            ns_semyon "Хорошо."
            # DOCX 3.0: абзац 32623
            ns_semyon "Пойду вместе с тобой."
        elif ns_edition_flags.get('v6_o21_seam', '') == "tomorrow":
            # DOCX 3.0: абзац 32625
            ns_twentyone "Завтра, когда понесём Белой формуляр, расскажем и о находке."
            # DOCX 3.0: абзац 32625
            ns_twentyone "Только заранее не станем утверждать, что они связаны."
            # DOCX 3.0: абзац 32626
            ns_semyon "Сначала факты, потом версии."
            # DOCX 3.0: абзац 32627
            "Она одобрительно кивнула."
        else:
            # DOCX 3.0: абзац 32629
            ns_twentyone "Эту запись пока держим отдельно."
            # DOCX 3.0: абзац 32629
            ns_twentyone "Завтра пробьём книгу по каталогу."
            # DOCX 3.0: абзац 32630
            ns_semyon "А с формуляром как?"
            # DOCX 3.0: абзац 32631
            ns_twentyone "Строго по нашему договору."
            # DOCX 3.0: абзац 32631
            ns_twentyone "Появятся признаки прямой угрозы — идём к Белой немедленно, не дожидаясь конца сверки."
            # DOCX 3.0: абзац 32632
            ns_semyon "Разумно."
        # DOCX 3.0: абзац 32634
        "Она оставила записку возле лампы и вернула незнакомую книгу обратно между двумя томами."
        # DOCX 3.0: абзац 32634
        "Я ещё раз глянул на полку."
        # DOCX 3.0: абзац 32635
        ns_semyon "Надеюсь, к утру там не вырастет полное собрание сочинений."
        # DOCX 3.0: абзац 32636
        ns_twentyone "В таком случае придётся мобилизовать тебя на внеплановую ревизию фонда."
        # DOCX 3.0: абзац 32637
        ns_semyon "Я вообще-то пошутил."
        # DOCX 3.0: абзац 32638
        ns_twentyone "А я нет."
        # DOCX 3.0: абзац 32639
        "Она улыбнулась."
        # DOCX 3.0: абзац 32639
        "Я рассмеялся."
        # DOCX 32640: Пауза
        # DOCX 3.0: абзац 32641
        "За окном уже зажёгся ближайший лагерный фонарь."
        # DOCX 3.0: абзац 32641
        "Я вернулся к столу, вложил закладку в свой сборник и захлопнул его."
        # DOCX 3.0: абзац 32642
        ns_semyon "Два дня осталось."
        # DOCX 3.0: абзац 32643
        ns_twentyone "Да."
        # DOCX 3.0: абзац 32643
        ns_twentyone "Шестой и седьмой."
        # DOCX 3.0: абзац 32644
        ns_semyon "Судя по сегодняшним находкам, скучать нам точно не грозит."
        # DOCX 3.0: абзац 32645
        "Она посмотрела на записку возле лампы."
        # DOCX 3.0: абзац 32646
        ns_twentyone "Тем более разумно сегодня нормально выспаться."
        # DOCX 3.0: абзац 32647
        "Я отнёс сборник на полку возле стола выдачи."
        # DOCX 3.0: абзац 32647
        "21O убрала обе кружки обратно в сумку к пакету с печеньем, а я взял термос правой рукой."
        # DOCX 3.0: абзац 32647
        "Она проверила оконные шпингалеты, забрала ключ и погасила настольную лампу."
        # DOCX 32648: SFX щелчок выключателя
        # DOCX 32648: BG ext_library_night
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_night', 'ext_library_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_library_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_library_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 32648: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 32649
        "Мы вышли на прохладное крыльцо."
        # DOCX 3.0: абзац 32649
        "21O заперла дверь и опустила ключ в карман."
        # DOCX 32650: SFX поворот ключа в замке
        # DOCX 3.0: абзац 32651
        "Я посмотрел на табличку «Учёт завершён»."
        # DOCX 3.0: абзац 32651
        "Один её уголок успел слегка загнуться."
        # DOCX 3.0: абзац 32651
        "21O заметила это и аккуратно прижала бумагу обратно."
        # DOCX 3.0: абзац 32652
        ns_semyon "До завтра?"
        # DOCX 3.0: абзац 32653
        "Она спустилась со ступенек и обернулась ко мне."
        # DOCX 3.0: абзац 32654
        ns_twentyone "До завтра, Семён."
        # DOCX 3.0: абзац 32654
        ns_twentyone "И спасибо за компанию."
        # DOCX 3.0: абзац 32655
        ns_semyon "Тебе спасибо."
        # DOCX 3.0: абзац 32655
        ns_semyon "Особенно за настоящий чай."
        # DOCX 3.0: абзац 32656
        "Она улыбнулась."
        # DOCX 3.0: абзац 32656
        "Мы дошли до развилки, где расходились дорожки к нашим домикам."
        # DOCX 3.0: абзац 32656
        "21O свернула к себе, а я перехватил ручку термоса удобнее в правой ладони и пошёл домой."
        # DOCX 32657: HIDE 21O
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
        # DOCX 32657: SET v6_d5_ending = "o21_fr"
        $ ns_edition_flags['v6_d5_ending'] = "o21_fr"
        # DOCX 32657: ENDING V6_O21_FRIENDSHIP | complete
        # DOCX 32657: JUMP V6D5_TAG
        jump ns_lit_d5_taga
    jump ns_lit_d5_wa
