# -*- coding: utf-8 -*-
label ns_lit_d5_wf1:
    $ save_name = "D5-WF1 · Снятые погоны"
    $ ns_v611_scene = "D5-WF1"
    $ ns_d1_scene_name = "Снятые погоны"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal" and ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 33295: BG крыльцо домика Белой, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_house_of_mt_night', 'ext_house_of_mt_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_house_of_mt_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_house_of_mt_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 33295: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 33295: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 33296
        "После ужина я заскочил к себе, а с наступлением темноты пошёл к домику Белой."
        # DOCX 3.0: абзац 33296
        "В окне горел тёплый свет."
        # DOCX 3.0: абзац 33296
        "Я постучал."
        # DOCX 33297: SFX стук в дверь
        play sound "sound/sfx/knock_door7_polite.ogg" noloop volume 0.65
        # DOCX 3.0: абзац 33298
        ns_white "Входи, Семён."
        # DOCX 33299: BG интерьер домика Белой, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_house_of_mt_night', 'int_house_of_mt_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_house_of_mt_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_house_of_mt_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 33299: AMB ambience_int_cabin_night
        $ ns_play_ambience('ambience_int_cabin_night')
        # DOCX 33299: SHOW Белая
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
        # DOCX 3.0: абзац 33300
        "Белая стояла у небольшого чайного столика, на котором уже лежал переданный Пополой бумажный свёрток с мятой."
        # DOCX 3.0: абзац 33301
        ns_white "Проходи."
        # DOCX 3.0: абзац 33301
        ns_white "Я как раз собралась ставить чайник."
        # DOCX 3.0: абзац 33302
        ns_semyon "Помочь?"
        # DOCX 3.0: абзац 33303
        ns_white "Достань кружки, пожалуйста."
        # DOCX 3.0: абзац 33303
        ns_white "Они в шкафу, на нижней полке."
        # DOCX 3.0: абзац 33304
        "Пока она набирала воду, я поставил две кружки на стол."
        # DOCX 3.0: абзац 33309
        "Белая включила чайник, достала часы и убрала в верхний ящик письменного стола."
        # DOCX 3.0: абзац 33310
        ns_semyon "Продолжаем эксперимент?"
        # DOCX 3.0: абзац 33312
        ns_white "До утра они мне совершенно ни к чему."
        if ns_edition_flags.get('v6_white_seam', '') == "pair_watch":
            # DOCX 3.0: абзац 33314
            ns_semyon "Главное — не забыть завтра про нашу смену."
            # DOCX 3.0: абзац 33317
            ns_white "Не забудем."
            # DOCX 3.0: абзац 33317
            ns_white "График уже висит на доске."
        elif ns_edition_flags.get('v6_white_seam', '') == "archive_team":
            # DOCX 3.0: абзац 33324
            ns_white "Завтра на разбор архива уйдёт порядочно времени."
            # DOCX 3.0: абзац 33325
            ns_semyon "Зато за поворотом присмотрят 2B и A2."
            # DOCX 3.0: абзац 33326
            ns_white "Да."
            # DOCX 3.0: абзац 33326
            ns_white "Обе дали согласие."
            # DOCX 3.0: абзац 33326
            ns_white "Утром останется лишь сверить часы их смены."
            # DOCX 3.0: абзац 33327
            ns_semyon "Тогда сегодня к архиву не возвращаемся."
            # DOCX 3.0: абзац 33329
            ns_white "С большим удовольствием."
        else:
            # DOCX 3.0: абзац 33332
            ns_white "Все три папки готовы."
            # DOCX 3.0: абзац 33332
            ns_white "Завтра после завтрака останется собрать ребят."
            # DOCX 3.0: абзац 33333
            ns_semyon "Волнуешься?"
            # DOCX 3.0: абзац 33334
            ns_white "Есть немного."
            # DOCX 3.0: абзац 33334
            ns_white "Не представляю, какие вопросы посыплются, когда все увидят бумаги."
            # DOCX 3.0: абзац 33335
            ns_semyon "Завтра вместе и ответим."
            # DOCX 3.0: абзац 33335
            ns_semyon "А сегодня за ночь новые ответы в этих папках всё равно не вырастут."
            # DOCX 3.0: абзац 33337
            ns_white "Пожалуй, ты прав."
        # DOCX 33339: SFX шум закипающей воды
        # DOCX 3.0: абзац 33340
        "Белая выключила чайник, положила в заварник несколько веточек мяты и заварку, залила кипятком."
        # DOCX 3.0: абзац 33340
        "По комнате поплыл терпкий мятный запах."
        # DOCX 3.0: абзац 33341
        ns_semyon "Отличный всё-таки подарок сделала Попола."
        # DOCX 3.0: абзац 33342
        ns_white "Завтра обязательно поблагодарю её ещё раз."
        # DOCX 3.0: абзац 33344
        ns_white "Дадим ему пару минут настояться."
        # DOCX 3.0: абзац 33345
        "Пока заваривался чай, Белая взяла со стола карандаш и чистый листок."
        # DOCX 3.0: абзац 33346
        ns_semyon "Неужели мы всё-таки добрались до бумажек?"
        # DOCX 3.0: абзац 33348
        ns_white "Это другое."
        # DOCX 3.0: абзац 33349
        ns_semyon "Расписка для Пополы?"
        # DOCX 3.0: абзац 33350
        ns_white "Нет."
        # DOCX 3.0: абзац 33350
        ns_white "Для тебя."
        # DOCX 3.0: абзац 33351
        "Она вывела одну строчку."
        # DOCX 33352: SFX негромкий шорох карандаша по бумаге
        # DOCX 3.0: абзац 33353
        "Она положила листок передо мной: «Хочу завтра снова провести время с тобой»."
        # DOCX 3.0: абзац 33354
        ns_semyon "И к которому часу положено явиться?"
        # DOCX 3.0: абзац 33355
        "Белая рассмеялась."
        # DOCX 3.0: абзац 33356
        ns_white "Семён, это не приказ."
        # DOCX 3.0: абзац 33357
        ns_semyon "В таком случае принимаю к исполнению с искренним удовольствием."
        # DOCX 3.0: абзац 33358
        "Она вернула карандаш на стол."
        # DOCX 33359: Пауза
        # DOCX 3.0: абзац 33360
        "Чай уже успел настояться."
        # DOCX 3.0: абзац 33360
        "Белая разлила его по кружкам и села напротив."
        # DOCX 33361: SFX звук разливаемого чая
        # DOCX 3.0: абзац 33362
        "Я сделал осторожный глоток."
        # DOCX 3.0: абзац 33363
        ns_semyon "Отлично вышло."
        # DOCX 3.0: абзац 33364
        ns_white "Правда вкусно."
        # DOCX 3.0: абзац 33364
        ns_white "Надо будет самой научиться сушить мяту."
        # DOCX 3.0: абзац 33365
        ns_semyon "Только не составляй график её заготовки."
        # DOCX 3.0: абзац 33367
        ns_white "Постараюсь удержаться."
        # DOCX 3.0: абзац 33369
        ns_semyon "А почему ты решила это написать, а не просто сказать?"
        # DOCX 3.0: абзац 33371
        ns_white "Хотелось оставить у тебя что-нибудь лично от меня."
        # DOCX 3.0: абзац 33371
        ns_white "Не очередную сводку и не список поручений."
        # DOCX 3.0: абзац 33373
        ns_white "Хотя, наверное, одну вещь всё-таки правильнее сказать вслух."
        # DOCX 3.0: абзац 33375
        ns_semyon "Какую?"
        # DOCX 3.0: абзац 33377
        ns_white "Я люблю тебя, Семён."
        # DOCX 3.0: абзац 33379
        ns_white "Вообще-то я собиралась сказать об этом уже после смены."
        # DOCX 3.0: абзац 33379
        ns_white "Но сегодня поняла, что не хочу откладывать."
        # DOCX 3.0: абзац 33380
        "Я взял со стола листок, бережно сложил его пополам и спрятал в нагрудный карман рубашки."
        # DOCX 3.0: абзац 33381
        ns_semyon "Я тоже тебя люблю."
        # DOCX 3.0: абзац 33383
        ns_semyon "И не вижу ни одной причины ждать конца смены."
        # DOCX 3.0: абзац 33385
        ns_white "Как хорошо, что хотя бы в этом вопросе мы можем обойтись без советов и согласований."
        # DOCX 3.0: абзац 33386
        ns_semyon "Двух согласных сторон более чем достаточно."
        # DOCX 3.0: абзац 33387
        "Она обошла стол, я встал навстречу."
        # DOCX 3.0: абзац 33388
        ns_white "Можно тебя поцеловать?"
        # DOCX 3.0: абзац 33389
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 33390
        "Её ладонь легла мне на плечо, я обнял её за талию."
        # DOCX 3.0: абзац 33390
        "Мы поцеловались."
        # DOCX 3.0: абзац 33390
        "Белая поправила воротник моей рубашки."
        # DOCX 33391: SFX скрип ступеньки за дверью
        # DOCX 3.0: абзац 33392
        "Она тут же повернулась к двери."
        # DOCX 3.0: абзац 33392
        "Снаружи послышались быстрые шаги."
        # DOCX 33393: SFX удаляющиеся шаги
        # DOCX 3.0: абзац 33395
        ns_semyon "Похоже, кто-то шёл к начальнице лагеря по срочному вопросу."
        # DOCX 3.0: абзац 33396
        ns_white "И внезапно передумал?"
        # DOCX 3.0: абзац 33397
        ns_semyon "Скорее увидел в окно, что приём по личным делам уже открыт."
        # DOCX 3.0: абзац 33398
        "Она прижала ладонь к губам и рассмеялась."
        # DOCX 3.0: абзац 33399
        ns_white "Только не предлагай повесить на дверь такую табличку."
        # DOCX 3.0: абзац 33400
        ns_semyon "Поздно, я уже почти сформулировал текст."
        # DOCX 3.0: абзац 33401
        ns_white "Даже слышать не желаю!"
        # DOCX 3.0: абзац 33402
        "Шаги стихли в темноте."
        # DOCX 33403: Пауза
        # DOCX 3.0: абзац 33404
        "Мы допили чай."
        # DOCX 3.0: абзац 33404
        "Белая сполоснула кружки, убрала оставшуюся мяту в шкаф и подошла к двери."
        # DOCX 3.0: абзац 33405
        ns_white "Выйдем на пару минут?"
        # DOCX 3.0: абзац 33405
        ns_white "В комнате душновато."
        # DOCX 3.0: абзац 33406
        ns_semyon "Давай."
        # DOCX 33407: BG крыльцо домика Белой, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_house_of_mt_night', 'ext_house_of_mt_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_house_of_mt_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_house_of_mt_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 33407: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 33408
        "Снаружи обдало прохладой."
        # DOCX 3.0: абзац 33408
        "Белая оставила дверь приоткрытой; свет лёг на ступени."
        # DOCX 3.0: абзац 33408
        "В траве стрекотали кузнечики, в соседних домиках гасли окна."
        # DOCX 33409: SFX отдалённый низкий гул
        # DOCX 3.0: абзац 33410
        "Мы прислушались."
        # DOCX 3.0: абзац 33411
        ns_semyon "Стабилизатор?"
        # DOCX 3.0: абзац 33412
        ns_white "Похоже на то."
        # DOCX 3.0: абзац 33413
        "Она вгляделась в тёмную кромку сосен."
        # DOCX 3.0: абзац 33413
        "Кроме ровного гула, ничего необычного отсюда не замечалось."
        # DOCX 3.0: абзац 33414
        ns_white "Если показания дёрнутся, дежурные сразу придут за мной."
        # DOCX 3.0: абзац 33415
        ns_semyon "А пока оставляем всё по расписанию?"
        # DOCX 3.0: абзац 33416
        ns_white "Да."
        # DOCX 3.0: абзац 33417
        "Она осталась на ступеньках и взяла мою руку."
        # DOCX 3.0: абзац 33418
        ns_white "Осталось два дня, Семён."
        # DOCX 3.0: абзац 33419
        ns_semyon "И я хочу провести хотя бы часть этого времени рядом с тобой."
        # DOCX 3.0: абзац 33421
        ns_white "Я тоже."
        # DOCX 3.0: абзац 33422
        "Я легко коснулся нагрудного кармана, где лежала её записка."
        # DOCX 3.0: абзац 33423
        ns_semyon "Завтра обязательно увидимся."
        # DOCX 3.0: абзац 33424
        ns_white "Только теперь уже без приказов."
        # DOCX 3.0: абзац 33425
        ns_semyon "Исключительно по собственному желанию."
        # DOCX 3.0: абзац 33426
        "Она опустила голову мне на плечо."
        # DOCX 3.0: абзац 33426
        "Записка тихо зашуршала в нагрудном кармане."
        # DOCX 33427: SET v6_d5_ending = "white_rom"
        $ ns_edition_flags['v6_d5_ending'] = "white_rom"
        # DOCX 33427: ENDING V6_WHITE_ROMANCE | complete
        # DOCX 33427: JUMP V6D5_TAG
        jump ns_lit_d5_taga
        # D5-WF2. Снятые погоны
    else:
        # DOCX 33429: BG интерьер домика Белой, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_house_of_mt_night', 'int_house_of_mt_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_house_of_mt_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_house_of_mt_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 33429: AMB ambience_int_cabin_night
        $ ns_play_ambience('ambience_int_cabin_night')
        # DOCX 33429: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 33429: SHOW Белая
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
        # DOCX 3.0: абзац 33430
        "После ужина я зашёл к Белой."
        # DOCX 3.0: абзац 33430
        "На столе уже стоял заварник, рядом лежала мята от Пополы."
        # DOCX 3.0: абзац 33431
        ns_white "Надеюсь, ты не передумал насчёт чая?"
        # DOCX 3.0: абзац 33432
        ns_semyon "После того как Попола лично проконтролировала организацию нашего отдыха?"
        # DOCX 3.0: абзац 33432
        ns_semyon "Ни за что."
        # DOCX 3.0: абзац 33433
        "Белая убрала часы в ящик письменного стола."
        # DOCX 3.0: абзац 33433
        "Пока закипала вода, я достал две кружки."
        # DOCX 33440: SFX шум закипающей воды
        # DOCX 3.0: абзац 33441
        "Белая добавила к заварке несколько веточек мяты и залила кипятком."
        # DOCX 3.0: абзац 33441
        "По комнате разошёлся свежий аромат."
        # DOCX 3.0: абзац 33442
        ns_white "Кстати, пока чай настаивается, хочу оформить одну бумагу."
        # DOCX 3.0: абзац 33443
        ns_semyon "А как же строгие рекомендации Пополы?"
        # DOCX 3.0: абзац 33444
        ns_white "Потерпите, товарищ Семён."
        # DOCX 3.0: абзац 33444
        ns_white "Это займёт буквально минуту."
        # DOCX 3.0: абзац 33445
        "Она достала из ящика бланк шестого дня."
        # DOCX 3.0: абзац 33445
        "Я сел напротив."
        # DOCX 3.0: абзац 33446
        ns_semyon "Неужели успело созреть новое распоряжение?"
        # DOCX 3.0: абзац 33447
        ns_white "В некотором смысле."
        # DOCX 3.0: абзац 33448
        "Она заполнила строки."
        # DOCX 33449: SFX шорох ручки по бумаге
        # DOCX 3.0: абзац 33450
        "Белая подписала бланк и развернула ко мне."
        # DOCX 33451: ТЕКСТ ДОКУМЕНТА: «Заместитель начальника лагеря на остаток смены (дни 6–7): Семён Персунов. Полномочия: право голоса на советах, доступ к архиву и право отменять лишние линейки»
        show expression Text("Заместитель начальника лагеря на остаток смены (дни 6–7): Семён Персунов. Полномочия: право голоса на советах, доступ к архиву и право отменять лишние линейки", style="nier_ui_text", color="#eee7d3", size=ns_scale(30), text_align=.5, xmaximum=int(config.screen_width * .70), outlines=[(2, "#25271f", 0, 0)]) as ns_lit_caption at Transform(xalign=.5, yalign=.35) zorder 110
        $ renpy.with_statement(Dissolve(.35), always=True)
        # DOCX 3.0: абзац 33452
        "Я дважды перечитал последний пункт."
        # DOCX 3.0: абзац 33453
        ns_semyon "Право отменять лишние линейки?"
        # DOCX 3.0: абзац 33454
        ns_white "Именно."
        # DOCX 3.0: абзац 33455
        ns_semyon "Вы вообще осознаёте, какое опасное оружие только что вложили мне в руки?"
        # DOCX 3.0: абзац 33457
        ns_white "Рассчитываю на твоё благоразумие."
        # DOCX 3.0: абзац 33458
        ns_semyon "А по каким критериям будем определять, какая линейка лишняя?"
        # DOCX 3.0: абзац 33459
        ns_white "Вот это мы и будем обсуждать."
        # DOCX 3.0: абзац 33460
        ns_semyon "То есть теперь я официально имею право с вами спорить?"
        # DOCX 3.0: абзац 33461
        ns_white "Ты и без всяких бумаг прекрасно с этим справлялся."
        # DOCX 3.0: абзац 33463
        ns_white "А если серьёзно, Семён, мне хочется, чтобы ты участвовал в решениях не только тогда, когда ситуация бьёт напрямую по тебе."
        # DOCX 3.0: абзац 33465
        ns_semyon "А если мы разойдёмся во мнениях?"
        # DOCX 3.0: абзац 33466
        ns_white "Значит, будем искать общий выход."
        # DOCX 3.0: абзац 33467
        ns_semyon "Хорошо."
        # DOCX 3.0: абзац 33467
        ns_semyon "Только предупреждаю на берегу: если Девятка потребует выписать ему второй паяльник, оценивать техническую необходимость я не возьмусь."
        # DOCX 3.0: абзац 33468
        ns_white "Для этого у нас есть сам Девятка."
        # DOCX 3.0: абзац 33469
        ns_semyon "Учитывая его страсть к железкам, экспертиза выйдет слегка предвзятой."
        # DOCX 33471: Пауза
        # DOCX 3.0: абзац 33472
        "Белая перевернула бланк и на чистой стороне сделала несколько коротких пометок."
        if ns_edition_flags.get('v6_white_seam', '') == "pair_watch":
            # DOCX 3.0: абзац 33474
            ns_white "Ночную смену вынесу отдельно, чтобы не забить весь день беготнёй."
            # DOCX 3.0: абзац 33475
            "Она записала на обороте имена из первой пары в завтрашнем графике."
            # DOCX 3.0: абзац 33476
            ns_semyon "А днём разберём остальные вопросы?"
            # DOCX 3.0: абзац 33477
            ns_white "Да."
            # DOCX 3.0: абзац 33477
            ns_white "Главное — к ночи успеть нормально выдохнуть."
            # DOCX 3.0: абзац 33478
            ns_semyon "Под этим пунктом подписываюсь не глядя."
        elif ns_edition_flags.get('v6_white_seam', '') == "archive_team":
            # DOCX 3.0: абзац 33480
            ns_white "Утром уточним время смены 2B и A2."
            # DOCX 3.0: абзац 33481
            "Она пометила внизу, что за нами закреплена работа с архивом."
            # DOCX 3.0: абзац 33482
            ns_semyon "То есть моё первое задание в высокой должности — зарыться в бумажки?"
            # DOCX 3.0: абзац 33483
            ns_white "Похоже на то."
            # DOCX 3.0: абзац 33484
            ns_semyon "Вот уж повезло так повезло."
            # DOCX 3.0: абзац 33486
            ns_white "Зато теперь доступ к ним у тебя совершенно официальный."
        else:
            # DOCX 3.0: абзац 33488
            ns_white "После завтрака — общий сбор."
            # DOCX 3.0: абзац 33489
            "Она внесла на бланк короткую строку об утреннем обсуждении."
            # DOCX 3.0: абзац 33490
            ns_semyon "Тогда заранее распределим, кто какую часть объясняет."
            # DOCX 3.0: абзац 33491
            ns_white "Договорились."
            # DOCX 3.0: абзац 33491
            ns_white "Не хотелось бы запутать ребят ещё больше."
            # DOCX 3.0: абзац 33492
            ns_semyon "А ночные пары?"
            # DOCX 3.0: абзац 33493
            ns_white "Строго по утверждённому графику."
            # DOCX 3.0: абзац 33493
            ns_white "Общий сбор дежурства не отменяет."
        # DOCX 3.0: абзац 33496
        "Внизу листа она дописала: «Повторные заезды — сверить с 9S»."
        # DOCX 3.0: абзац 33497
        ns_white "Остальное разберём утром."
        # DOCX 3.0: абзац 33498
        ns_semyon "Даже не распишете оба оставшихся дня поминутно?"
        # DOCX 3.0: абзац 33500
        ns_white "У моего заместителя уже есть возражения по форме работы?"
        # DOCX 3.0: абзац 33501
        ns_semyon "Напротив."
        # DOCX 3.0: абзац 33501
        ns_semyon "Целиком и полностью одобряю отсутствие расписания."
        # DOCX 3.0: абзац 33502
        "Она убрала бланк в ящик стола."
        # DOCX 33503: Пауза
        # DOCX 3.0: абзац 33504
        "Белая разлила чай."
        # DOCX 33505: SFX звук разливаемого чая
        # DOCX 3.0: абзац 33506
        "Я пододвинул сахарницу."
        # DOCX 3.0: абзац 33506
        "Белая положила в кружку совсем немного сахара."
        # DOCX 3.0: абзац 33507
        ns_semyon "Сегодня без привычных трёх ложек?"
        # DOCX 3.0: абзац 33508
        ns_white "Сегодня хочется почувствовать именно мяту."
        # DOCX 3.0: абзац 33509
        "Она размешала чай и подняла кружку."
        # DOCX 3.0: абзац 33510
        ns_white "Ну что, товарищ заместитель?"
        # DOCX 3.0: абзац 33512
        ns_semyon "За плодотворное сотрудничество?"
        # DOCX 3.0: абзац 33513
        ns_white "За то, чтобы оставшиеся два дня мы прошли вместе и без потерь."
        # DOCX 33514: SFX лёгкий стук кружек
        # DOCX 3.0: абзац 33515
        "Мы сделали по глотку."
        # DOCX 3.0: абзац 33515
        "Чай вышел душистым, с приятным свежим привкусом мяты."
        # DOCX 3.0: абзац 33518
        "Без бумаг на столе разговор как-то сам собой съехал к учреждению должности инспектора по качеству компота."
        # DOCX 33519: Пауза
        # DOCX 33519: SFX отдалённый низкий гул
        # DOCX 3.0: абзац 33520
        "Белая оборвала фразу."
        # DOCX 3.0: абзац 33520
        "Глухой звук напоминал стабилизатор у поворота."
        # DOCX 3.0: абзац 33520
        "Мы подошли к окну: между соснами горели фонари, дорожки пустовали."
        # DOCX 3.0: абзац 33521
        ns_semyon "Снова стабилизатор?"
        # DOCX 3.0: абзац 33522
        ns_white "Возможно."
        # DOCX 3.0: абзац 33522
        ns_white "Отсюда точно не понять."
        # DOCX 3.0: абзац 33524
        ns_semyon "Сходим проверить?"
        # DOCX 3.0: абзац 33526
        ns_white "Там стоит дежурная пара."
        # DOCX 3.0: абзац 33526
        ns_white "Если что-то сдвинется, они сразу сообщат."
        # DOCX 3.0: абзац 33527
        ns_semyon "Значит, до утра ничего не дёргаем?"
        # DOCX 3.0: абзац 33528
        ns_white "Да."
        # DOCX 3.0: абзац 33529
        "Гул стих."
        # DOCX 3.0: абзац 33529
        "Белая вернулась к столу."
        # DOCX 3.0: абзац 33530
        ns_white "Встретимся завтра сразу после завтрака?"
        # DOCX 3.0: абзац 33531
        ns_semyon "Да, сразу после завтрака."
        # DOCX 3.0: абзац 33533
        ns_white "И постарайся выспаться."
        # DOCX 3.0: абзац 33533
        ns_white "Завтра нам обоим понадобится свежая голова."
        # DOCX 3.0: абзац 33534
        ns_semyon "Это приказ начальницы лагеря или дружеский совет?"
        # DOCX 3.0: абзац 33535
        ns_white "Дружеский совет."
        # DOCX 3.0: абзац 33536
        ns_semyon "Тогда обязательно выполню."
        # DOCX 33537: Пауза
        # DOCX 3.0: абзац 33538
        "Мы допили чай, убрали кружки и мяту."
        # DOCX 3.0: абзац 33538
        "Белая проводила меня до двери."
        # DOCX 33539: BG крыльцо домика Белой, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_house_of_mt_night', 'ext_house_of_mt_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_house_of_mt_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_house_of_mt_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 33539: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 33540
        ns_semyon "Спокойной ночи."
        # DOCX 3.0: абзац 33541
        ns_white "Спокойной ночи, Семён."
        # DOCX 3.0: абзац 33541
        ns_white "До завтра."
        # DOCX 3.0: абзац 33542
        "Я спустился со ступенек."
        # DOCX 3.0: абзац 33542
        "Оглянувшись у дорожки, увидел, как Белая коротко помахала мне рукой и прикрыла дверь."
        # DOCX 33543: SFX тихий стук закрывающейся двери
        play sound "sound/sfx/close_door_campus_1.ogg" noloop volume 0.25
        # DOCX 33543: HIDE Белая
        hide ns_d1_white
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
        # DOCX 3.0: абзац 33544
        "Я зашагал к своему домику."
        # DOCX 3.0: абзац 33544
        "Два дня ещё оставалось."
        # DOCX 3.0: абзац 33544
        "Архив, поворот, всё это мы ещё успеем проверить."
        # DOCX 3.0: абзац 33544
        "А вдруг Белая и вправду отменит ещё одну линейку?"
        # DOCX 33545: SET v6_d5_ending = "white_fr"
        $ ns_edition_flags['v6_d5_ending'] = "white_fr"
        # DOCX 33545: ENDING V6_WHITE_FRIENDSHIP | complete
        # DOCX 33545: JUMP V6D5_TAG
        jump ns_lit_d5_taga
    jump ns_lit_d5_deva
