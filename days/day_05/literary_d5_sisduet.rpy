# -*- coding: utf-8 -*-
label ns_lit_d5_sisduet:
    $ save_name = "D5-SISDUET · Два голоса у воды"
    $ ns_v611_scene = "D5-SISDUET"
    $ ns_d1_scene_name = "Два голоса у воды"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 35020: BG дорожка к лодочной станции, закат
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 35020: AMB вечерние звуки лагеря, шелест сосен
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 35020: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # LIT3: physical entrance/return at source paragraph 35021
    if (not renpy.showing('ns_d1_devola') or not renpy.showing('ns_d1_popola')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        if not renpy.showing('ns_d1_devola'):
            show ns_ed_devola pioneer_teasing_sly_smile as ns_d1_devola at ns_middle(.5)
        if not renpy.showing('ns_d1_popola'):
            show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(.5)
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
    # DOCX 3.0: абзац 35021
    "К озеру мы шли втроём."
    # DOCX 3.0: абзац 35021
    "Девола несла гитару в чехле, придерживая ремень на плече."
    # DOCX 3.0: абзац 35021
    "Попола шагала рядом со сложенным клетчатым пледом в руках и парусиновой сумкой на другом плече."
    # DOCX 3.0: абзац 35021
    "Солнце уже опустилось к верхушкам сосен, и длинные тени легли поперёк тропинки."
    # DOCX 3.0: абзац 35022
    ns_devola "Надеюсь, у нас сегодня обойдётся без официальной концертной программы?"
    # DOCX 3.0: абзац 35023
    "Попола покосилась на сестру."
    # DOCX 3.0: абзац 35024
    ns_popola "Ты сама предложила взять гитару."
    # DOCX 3.0: абзац 35025
    ns_devola "Взять гитару и закатить концерт — совершенно разные вещи."
    # DOCX 3.0: абзац 35026
    ns_semyon "И в чём разница?"
    # DOCX 3.0: абзац 35027
    "Девола повернула ко мне голову."
    # DOCX 3.0: абзац 35028
    ns_devola "Например, в наличии зрителей."
    # DOCX 3.0: абзац 35029
    "Я оглянулся на пустую дорожку за спиной."
    # DOCX 3.0: абзац 35030
    ns_semyon "Тогда пока всё идёт по плану."
    # DOCX 3.0: абзац 35030
    ns_semyon "Публика от нас успешно прячется."
    # DOCX 3.0: абзац 35031
    "Попола рассмеялась."
    # DOCX 3.0: абзац 35032
    ns_devola "Вот и славно."
    # DOCX 3.0: абзац 35032
    ns_devola "Пусть так и сидит."
    # DOCX 3.0: абзац 35033
    "Мы прошли последние сосны и вышли к берегу."
    # DOCX 35034: BG лодочная станция, закат
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 35034: AMB тихий плеск воды, вечерний ветер
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 35035
    "На деревянном настиле причала не было ни души."
    # DOCX 3.0: абзац 35035
    "Через всё озеро тянулась длинная оранжевая полоса закатного света."
    # DOCX 3.0: абзац 35035
    "Мелкая рябь то дробила её на десятки отдельных бликов, то снова собирала в ровную дорожку."
    # DOCX 3.0: абзац 35035
    "Девола первой шагнула на доски."
    # DOCX 3.0: абзац 35036
    ns_devola "Ну вот."
    # DOCX 3.0: абзац 35036
    ns_devola "Ни сцены, ни жюри."
    # DOCX 3.0: абзац 35036
    ns_devola "Лучше и не придумаешь."
    # DOCX 3.0: абзац 35037
    "Она прошла вперёд и опустила гитарный чехол на настил."
    # DOCX 3.0: абзац 35037
    "Попола остановилась рядом."
    # DOCX 3.0: абзац 35038
    ns_popola "Здесь постелем?"
    # DOCX 3.0: абзац 35039
    "Девола прикинула расстояние до края причала."
    # DOCX 3.0: абзац 35040
    ns_devola "Здесь в самый раз."
    # DOCX 3.0: абзац 35041
    "Попола развернула клетчатый плед."
    # DOCX 3.0: абзац 35041
    "Я перехватил ближайший угол здоровой правой рукой и помог ей растянуть ткань."
    # DOCX 3.0: абзац 35041
    "Плед ровно лёг на доски."
    # DOCX 3.0: абзац 35041
    "Попола разгладила складку и поставила сумку у дальнего края."
    # DOCX 3.0: абзац 35042
    ns_popola "Вот теперь можно располагаться."
    # DOCX 3.0: абзац 35043
    "Она опустилась на плед и раскрыла сумку."
    # DOCX 3.0: абзац 35043
    "Сначала выложила рядом с собой новый блокнот."
    # DOCX 3.0: абзац 35043
    "Следом достала две спелые груши."
    # DOCX 3.0: абзац 35044
    ns_popola "Я прихватила немного еды."
    # DOCX 3.0: абзац 35044
    ns_popola "Вдруг проголодаемся."
    # DOCX 3.0: абзац 35045
    ns_semyon "Разумно."
    # DOCX 3.0: абзац 35045
    ns_semyon "Музыканты обычно требуют хотя бы ужин за выступление."
    # DOCX 3.0: абзац 35046
    ns_devola "Особенно хорошие музыканты."
    # DOCX 3.0: абзац 35047
    ns_semyon "Тогда вам ещё предстоит доказать, что вы хорошие."
    # DOCX 3.0: абзац 35048
    "Девола прищурилась."
    # DOCX 3.0: абзац 35049
    ns_devola "Ты сейчас ходишь по тонкому льду, Семён."
    # DOCX 3.0: абзац 35050
    "Я устроился на свободном краю пледа."
    # DOCX 3.0: абзац 35051
    ns_semyon "Ничего подобного."
    # DOCX 3.0: абзац 35051
    ns_semyon "Просто заранее уточняю условия контракта."
    # DOCX 3.0: абзац 35052
    "Попола положила груши рядом с блокнотом и прикрыла сумку."
    # DOCX 3.0: абзац 35053
    ns_popola "Ещё у нас есть морс."
    # DOCX 3.0: абзац 35053
    ns_popola "Но его давайте оставим на потом."
    # DOCX 3.0: абзац 35054
    ns_devola "Поддерживаю."
    # DOCX 3.0: абзац 35054
    ns_devola "Сначала музыка, потом всё остальное."
    # DOCX 3.0: абзац 35055
    "Она присела рядом с чехлом и дёрнула бегунок молнии."
    # DOCX 35056: SFX звук расстёгиваемой молнии
    # DOCX 3.0: абзац 35057
    "Девола осторожно откинула верхнюю половинку, взялась за гриф и достала гитару."
    # DOCX 3.0: абзац 35057
    "Чехол остался лежать сбоку от пледа, а сама она села напротив нас."
    # DOCX 3.0: абзац 35057
    "Гитара привычно легла ей на колени."
    # DOCX 3.0: абзац 35057
    "Девола провела пальцами по струнам."
    # DOCX 35058: SFX негромкий перебор гитарных струн
    # DOCX 3.0: абзац 35059
    "Пара нот прозвучала неровно."
    # DOCX 3.0: абзац 35059
    "Девола слегка подкрутила колок, снова тронула струну и прислушалась."
    # DOCX 3.0: абзац 35059
    "Попола смотрела на неё."
    # DOCX 3.0: абзац 35060
    ns_popola "Что будем играть?"
    # DOCX 3.0: абзац 35061
    ns_devola "Я думала начать с чего-нибудь знакомого."
    # DOCX 3.0: абзац 35062
    ns_popola "А я хотела попробовать нашу песню."
    # DOCX 3.0: абзац 35063
    "Девола остановила руку над струнами."
    # DOCX 3.0: абзац 35064
    ns_devola "Ту, которую мы так и не дописали?"
    # DOCX 3.0: абзац 35065
    ns_popola "Да."
    # DOCX 3.0: абзац 35066
    ns_devola "Попола, у неё до сих пор нет нормального финала."
    # DOCX 3.0: абзац 35067
    ns_popola "Зато всё остальное мы помним."
    # DOCX 3.0: абзац 35068
    "Девола покачала головой."
    # DOCX 3.0: абзац 35069
    ns_devola "И всё равно я бы сначала сыграла что-нибудь попроще."
    # DOCX 3.0: абзац 35070
    ns_popola "Мы уже столько раз её откладывали."
    # DOCX 3.0: абзац 35071
    "Я перевёл взгляд с одной на другую."
    # DOCX 3.0: абзац 35071
    "Девола снова коснулась струн, но играть не спешила."
    # DOCX 3.0: абзац 35071
    "Попола спокойно ждала ответа."
    # DOCX 3.0: абзац 35072
    ns_semyon "Так."
    # DOCX 3.0: абзац 35072
    ns_semyon "Предлагаю договориться на берегу."
    # DOCX 3.0: абзац 35073
    "Обе синхронно повернулись ко мне."
    # DOCX 3.0: абзац 35074
    ns_semyon "Если вы сейчас начнёте спорить о программе, я конфискую гитару."
    # DOCX 3.0: абзац 35075
    ns_devola "Что?!"
    # DOCX 3.0: абзац 35076
    ns_semyon "И сам спою песню про лодку."
    # DOCX 3.0: абзац 35077
    "Попола прикрыла рот ладонью."
    # DOCX 3.0: абзац 35078
    ns_devola "Про какую ещё лодку?"
    # DOCX 3.0: абзац 35079
    ns_semyon "Пока не знаю."
    # DOCX 3.0: абзац 35079
    ns_semyon "Буду сочинять по ходу дела."
    # DOCX 3.0: абзац 35080
    "Девола глянула на меня, потом на Пополу."
    # DOCX 3.0: абзац 35081
    ns_devola "Нет."
    # DOCX 3.0: абзац 35081
    ns_devola "Такого допустить нельзя."
    # DOCX 3.0: абзац 35082
    "Попола не выдержала и рассмеялась."
    # DOCX 3.0: абзац 35083
    ns_popola "Значит, сыграем нашу?"
    # DOCX 3.0: абзац 35084
    "Девола вздохнула с показательной обречённостью."
    # DOCX 3.0: абзац 35085
    ns_devola "Ладно."
    # DOCX 3.0: абзац 35085
    ns_devola "Уговорили."
    # DOCX 3.0: абзац 35086
    "Она поудобнее перехватила гитару."
    # DOCX 3.0: абзац 35087
    ns_devola "Только без претензий к концовке."
    # DOCX 3.0: абзац 35088
    ns_semyon "С моей стороны никаких."
    # DOCX 3.0: абзац 35088
    ns_semyon "Я всё равно слов не знаю."
    # DOCX 3.0: абзац 35089
    ns_devola "Вот и отлично."
    # DOCX 3.0: абзац 35089
    ns_devola "Значит, подпевать не будешь."
    # DOCX 3.0: абзац 35090
    "Попола улыбнулась и устроилась на пледе поудобнее."
    # DOCX 3.0: абзац 35090
    "Девола ещё раз проверила строй и глянула на сестру."
    # DOCX 3.0: абзац 35091
    ns_devola "Помнишь, с какого места вступаешь?"
    # DOCX 3.0: абзац 35092
    ns_popola "Конечно."
    # DOCX 3.0: абзац 35093
    ns_devola "Тогда начинаем с самого начала."
    # DOCX 35094: MUSIC живое исполнение сестёр, акустическая гитара и два голоса
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_duet.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    # DOCX 3.0: абзац 35095
    "Первые аккорды прозвучали тихо."
    # DOCX 3.0: абзац 35095
    "Девола несколько раз прогнала короткий перебор, выравнивая ритм."
    # DOCX 3.0: абзац 35095
    "Потом сделала вдох и запела."
    # DOCX 3.0: абзац 35095
    "Голос у неё оказался с лёгкой хрипотцой, особенно на нижних нотах."
    # DOCX 3.0: абзац 35095
    "Она не пыталась перекричать ветер или воду — пела спокойно, местами растягивая концы строк."
    # DOCX 3.0: абзац 35095
    "Я перевёл взгляд на Пополу."
    # DOCX 3.0: абзац 35095
    "Та слушала сестру и беззвучно шевелила губами, ловя момент."
    # DOCX 3.0: абзац 35095
    "В конце первого куплета Девола задержала аккорд и посмотрела на неё."
    # DOCX 3.0: абзац 35095
    "Попола выпрямила спину."
    # DOCX 3.0: абзац 35095
    "Следующую фразу она подхватила точно с новым ударом по струнам."
    # DOCX 3.0: абзац 35095
    "Голос у неё был светлее и мягче."
    # DOCX 3.0: абзац 35095
    "Сначала он шёл отдельно, поверх гитары, а потом Девола снова вступила, и оба голоса легли друг на друга."
    # DOCX 3.0: абзац 35095
    "Я не удержался от улыбки."
    # DOCX 3.0: абзац 35095
    "Они пели совершенно по-разному."
    # DOCX 3.0: абзац 35095
    "Девола порой раньше брала следующую ноту, а Попола подхватывала её и тянула дольше."
    # DOCX 3.0: абзац 35095
    "На нижних переходах вперёд выходил голос Деволы."
    # DOCX 3.0: абзац 35095
    "На верхних чище и отчётливее звучала Попола."
    # DOCX 3.0: абзац 35095
    "Никто не подглядывал в тетрадь и не подсказывал слова."
    # DOCX 3.0: абзац 35095
    "Девола опускала глаза на гриф лишь в нескольких местах, где резко менялись аккорды."
    # DOCX 3.0: абзац 35095
    "Попола почти всё время смотрела на воду."
    # DOCX 3.0: абзац 35095
    "Только один раз она повернула голову к сестре, заметив, что та сбавила темп."
    # DOCX 3.0: абзац 35095
    "Девола поймала её взгляд и коротко кивнула."
    # DOCX 3.0: абзац 35095
    "Попола дождалась следующего аккорда и вступила ровно в долю."
    # DOCX 3.0: абзац 35095
    "Я сидел не шевелясь, чтобы не сбить их даже случайным шорохом."
    # DOCX 3.0: абзац 35095
    "Ветер шевелил край пледа, а под досками ровно плескалась вода."
    # DOCX 3.0: абзац 35095
    "Ближе к середине песни Девола сменила перебор на широкие, открытые аккорды."
    # DOCX 35096: SFX более звучные аккорды акустической гитары
    # DOCX 3.0: абзац 35097
    "Попола повела голос громче."
    # DOCX 3.0: абзац 35097
    "Девола поддержала её вторым голосом, и на несколько мгновений гитара отошла на второй план."
    # DOCX 3.0: абзац 35097
    "Потом обе так же слаженно вернулись к спокойному темпу."
    # DOCX 3.0: абзац 35097
    "Я посмотрел на озеро."
    # DOCX 3.0: абзац 35097
    "Солнце уже почти легло на кромку леса на том берегу."
    # DOCX 3.0: абзац 35097
    "Оранжевые блики лениво качались на волнах."
    # DOCX 3.0: абзац 35097
    "Сёстры допели все готовые куплеты."
    # DOCX 3.0: абзац 35097
    "Когда подошло место, после которого текст обрывался, Попола дотянула последнюю строку и взглянула на Деволу."
    # DOCX 3.0: абзац 35097
    "Та не стала выдумывать слова на ходу."
    # DOCX 3.0: абзац 35097
    "Вместо этого она повторила вступительный мотив, постепенно замедляя перебор."
    # DOCX 3.0: абзац 35097
    "Попола послушала пару тактов и тихо повела знакомую мелодию одним голосом, без слов."
    # DOCX 3.0: абзац 35097
    "Девола взяла последний аккорд."
    # DOCX 35098: SFX последний аккорд гитары, постепенно затихающий
    # DOCX 3.0: абзац 35099
    "Струны ещё долго звенели в вечернем воздухе."
    # DOCX 3.0: абзац 35099
    "Девола держала ладонь над ними, не касаясь, пока звук почти не растаял."
    # DOCX 3.0: абзац 35099
    "Потом мягко приглушила струны."
    # DOCX 35100: MUSIC STOP | fadeout 2
    stop music fadeout 2.0
    # DOCX 35100: AMB плеск воды, вечерний ветер
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 35101
    "Несколько мгновений никто не говорил ни слова."
    # DOCX 3.0: абзац 35101
    "Первой тишину нарушила Девола."
    # DOCX 3.0: абзац 35102
    ns_devola "Ну вот."
    # DOCX 3.0: абзац 35102
    ns_devola "А я боялась, что опять собьёмся."
    # DOCX 3.0: абзац 35103
    "Попола повернулась к ней."
    # DOCX 3.0: абзац 35104
    ns_popola "На втором куплете ты немного притормозила."
    # DOCX 3.0: абзац 35105
    ns_devola "Знаю."
    # DOCX 3.0: абзац 35105
    ns_devola "Я видела, как ты на меня посмотрела."
    # DOCX 3.0: абзац 35106
    ns_popola "Зато дальше вышло очень хорошо."
    # DOCX 3.0: абзац 35107
    "Девола улыбнулась."
    # DOCX 3.0: абзац 35108
    ns_devola "Да."
    # DOCX 3.0: абзац 35108
    ns_devola "Мне тоже понравилось."
    # DOCX 3.0: абзац 35109
    "Я перевёл взгляд с одной сестры на другую."
    # DOCX 3.0: абзац 35110
    ns_semyon "И вот это вы называете незаконченной песней?"
    # DOCX 3.0: абзац 35111
    ns_devola "А что тебя удивляет?"
    # DOCX 3.0: абзац 35112
    ns_semyon "То, что я прослушал её целиком и даже не понял, где там должно быть продолжение."
    # DOCX 3.0: абзац 35113
    "Попола посмотрела на гитару."
    # DOCX 3.0: абзац 35114
    ns_popola "Мы ещё не придумали последние строчки."
    # DOCX 3.0: абзац 35115
    ns_devola "И я не хочу дописывать их через силу только ради того, чтобы поставить точку."
    # DOCX 3.0: абзац 35116
    ns_semyon "Тогда и не надо."
    # DOCX 3.0: абзац 35116
    ns_semyon "По-моему, сегодня всё прозвучало как надо."
    # DOCX 3.0: абзац 35117
    "Девола задержала на мне взгляд."
    # DOCX 3.0: абзац 35118
    ns_devola "Спасибо, Семён."
    # DOCX 3.0: абзац 35119
    "Попола улыбнулась."
    # DOCX 3.0: абзац 35120
    ns_popola "А главное, ты так и не спел про лодку."
    # DOCX 3.0: абзац 35121
    ns_semyon "Не напоминай."
    # DOCX 3.0: абзац 35121
    ns_semyon "У меня уже почти сложился первый куплет."
    # DOCX 3.0: абзац 35122
    "Девола рассмеялась."
    # DOCX 3.0: абзац 35123
    ns_devola "Прибереги для следующего раза."
    # DOCX 3.0: абзац 35124
    "Она уложила гитару на раскрытый чехол и потянулась, разминая пальцы."
    # DOCX 3.0: абзац 35124
    "Попола раскрыла сумку."
    # DOCX 3.0: абзац 35125
    ns_popola "Ну что, теперь морс?"
    # DOCX 3.0: абзац 35126
    ns_semyon "После такого концерта — обязательно."
    # DOCX 3.0: абзац 35127
    "Она достала термос, следом выставила на плед три кружки."
    # DOCX 3.0: абзац 35128
    ns_popola "Держи, Девола."
    # DOCX 3.0: абзац 35129
    "Первую кружку она отдала сестре, вторую протянула мне, третью оставила себе."
    # DOCX 3.0: абзац 35129
    "Потом отвинтила крышку термоса."
    # DOCX 35130: SFX тихий скрип крышки термоса
    # DOCX 3.0: абзац 35131
    "Попола придерживала термос левой рукой, а правой по очереди подставляла кружки."
    # DOCX 3.0: абзац 35131
    "Сначала налила Деволе, потом мне и последней себе."
    # DOCX 3.0: абзац 35131
    "От тёмно-красного морса потянуло свежим ягодным запахом."
    # DOCX 3.0: абзац 35131
    "Попола закрутила термос и поставила его возле сумки."
    # DOCX 3.0: абзац 35131
    "Девола подняла свою кружку."
    # DOCX 3.0: абзац 35132
    ns_devola "Ну, за концерт без зрителей!"
    # DOCX 3.0: абзац 35133
    ns_semyon "А я тогда кто?"
    # DOCX 3.0: абзац 35134
    ns_devola "Ты наш единственный зритель."
    # DOCX 3.0: абзац 35134
    ns_devola "Но мы договорились, что жюри сегодня нет."
    # DOCX 3.0: абзац 35135
    ns_semyon "Ловко устроились."
    # DOCX 3.0: абзац 35136
    "Мы аккуратно чокнулись кружками."
    # DOCX 35137: SFX тихий стук кружек
    # DOCX 3.0: абзац 35138
    "Я сделал глоток."
    # DOCX 3.0: абзац 35138
    "Морс оказался прохладнее, чем я ожидал, с яркой ягодной кислинкой."
    # DOCX 3.0: абзац 35139
    ns_semyon "Вот теперь у вас точно полноценный концерт."
    # DOCX 3.0: абзац 35139
    ns_semyon "Даже буфет работает."
    # DOCX 3.0: абзац 35140
    "Попола взяла с пледа груши."
    # DOCX 3.0: абзац 35140
    "Одну протянула мне, вторую оставила себе."
    # DOCX 3.0: абзац 35141
    ns_popola "Их всего две."
    # DOCX 3.0: абзац 35141
    ns_popola "Девола, поделимся?"
    # DOCX 3.0: абзац 35142
    "Девола глянула на грушу."
    # DOCX 3.0: абзац 35143
    ns_devola "Конечно."
    # DOCX 3.0: абзац 35144
    "Попола откусила кусочек и передала её сестре."
    # DOCX 3.0: абзац 35144
    "Девола попробовала следом."
    # DOCX 3.0: абзац 35145
    ns_devola "Сладкая."
    # DOCX 3.0: абзац 35146
    ns_popola "Я старалась выбрать спелые."
    # DOCX 3.0: абзац 35147
    "Я откусил от своей груши."
    # DOCX 3.0: абзац 35147
    "Мякоть оказалась мягкой, и сок тут же потёк по пальцам."
    # DOCX 3.0: абзац 35148
    ns_semyon "Подтверждаю."
    # DOCX 3.0: абзац 35148
    ns_semyon "Выбор отличный."
    # DOCX 3.0: абзац 35149
    "Девола глянула на мою руку и засмеялась."
    # DOCX 3.0: абзац 35150
    ns_devola "Только не заляпай гитару."
    # DOCX 3.0: абзац 35151
    ns_semyon "Даже близко не подхожу."
    # DOCX 3.0: абзац 35152
    "Я на всякий случай отодвинулся подальше от чехла."
    # DOCX 3.0: абзац 35152
    "Мы доели груши и допили морс, неторопливо разбирая песню."
    # DOCX 3.0: абзац 35152
    "Девола призналась, что на одном переходе всё ещё путается в аккордах."
    # DOCX 3.0: абзац 35152
    "Попола предложила пока оставить его именно таким, каким он вышел сегодня."
    # DOCX 3.0: абзац 35153
    ns_devola "Значит, вообще ничего не править?"
    # DOCX 3.0: абзац 35154
    ns_popola "Не сегодня."
    # DOCX 3.0: абзац 35155
    "Девола посмотрела на сестру."
    # DOCX 3.0: абзац 35156
    ns_devola "Хорошо."
    # DOCX 3.0: абзац 35156
    ns_devola "Сегодня не будем."
    # DOCX 3.0: абзац 35157
    "Я поставил пустую кружку рядом с термосом."
    # DOCX 3.0: абзац 35158
    ns_semyon "Вот видите."
    # DOCX 3.0: абзац 35158
    ns_semyon "Можно же провести вечер и ничего не переделывать."
    # DOCX 3.0: абзац 35159
    ns_devola "Поаккуратнее, Семён."
    # DOCX 3.0: абзац 35159
    ns_devola "Сейчас ещё решишь, что можешь командовать нашим дуэтом."
    # DOCX 3.0: абзац 35160
    ns_semyon "Ни за что."
    # DOCX 3.0: абзац 35160
    ns_semyon "Я уже усвоил, что дисциплина у вас железная."
    # DOCX 3.0: абзац 35161
    "Попола рассмеялась."
    # DOCX 3.0: абзац 35162
    ns_devola "Особенно в вопросах груш."
    # DOCX 3.0: абзац 35163
    "Солнце почти скрылось за лесом."
    # DOCX 3.0: абзац 35163
    "На тёмной воде держались только последние красноватые отблески."
    # DOCX 3.0: абзац 35163
    "Попола подняла голову и взглянула на берег."
    # DOCX 3.0: абзац 35164
    ns_popola "Пожалуй, пора возвращаться."
    # DOCX 3.0: абзац 35165
    "Девола проследила за её взглядом."
    # DOCX 3.0: абзац 35166
    ns_devola "Да."
    # DOCX 3.0: абзац 35166
    ns_devola "Скоро совсем стемнеет."
    # DOCX 3.0: абзац 35167
    "Она подняла гитару с раскрытого чехла и бережно уложила внутрь."
    # DOCX 3.0: абзац 35167
    "Проверила, ровно ли лёг гриф, поправила подкладку и застегнула молнию."
    # DOCX 35168: SFX звук застёгиваемого гитарного чехла
    # DOCX 3.0: абзац 35169
    "Попола собрала пустые кружки."
    # DOCX 3.0: абзац 35169
    "Я протянул ей свою, убедившись, что на дне ничего не осталось."
    # DOCX 3.0: абзац 35169
    "Она убрала кружки в сумку, проверила крышку термоса и поставила его следом."
    # DOCX 3.0: абзац 35169
    "Девола подхватила чехол, закинула ремень на плечо и собрала огрызки груш."
    # DOCX 3.0: абзац 35170
    ns_devola "Выбросим по дороге."
    # DOCX 3.0: абзац 35171
    "Попола кивнула и взяла новый блокнот, всё ещё лежавший у края пледа."
    # DOCX 3.0: абзац 35171
    "Она убрала его в сумку."
    # DOCX 3.0: абзац 35172
    ns_semyon "А ты так ничего в нём и не написала."
    # DOCX 3.0: абзац 35173
    "Попола посмотрела на меня."
    # DOCX 3.0: абзац 35174
    ns_popola "Зато теперь знаю, что могла бы записать."
    # DOCX 3.0: абзац 35175
    ns_semyon "И что же?"
    # DOCX 3.0: абзац 35176
    "Попола улыбнулась."
    # DOCX 3.0: абзац 35177
    ns_popola "Как мы наконец спели нашу песню от начала до конца."
    # DOCX 3.0: абзац 35178
    "Девола обернулась к ней."
    # DOCX 3.0: абзац 35179
    ns_devola "И как Семён грозился спеть нам про лодку."
    # DOCX 3.0: абзац 35180
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 35180
    ns_semyon "Историческое событие."
    # DOCX 3.0: абзац 35181
    "Попола рассмеялась и застегнула сумку."
    # DOCX 3.0: абзац 35181
    "Мы поднялись с пледа."
    # DOCX 3.0: абзац 35181
    "Я взялся правой рукой за ближайший угол, Попола — за противоположный."
    # DOCX 3.0: абзац 35181
    "Вдвоём мы приподняли ткань, стряхнули песок и несколько сухих сосновых иголок и сложили плед пополам."
    # DOCX 3.0: абзац 35181
    "Попола перехватила края, и мы свернули его ещё раз."
    # DOCX 3.0: абзац 35181
    "Она убрала сложенный плед в сумку и поправила ремень на плече."
    # DOCX 3.0: абзац 35181
    "Девола оглядела опустевший настил."
    # DOCX 3.0: абзац 35182
    ns_devola "Кажется, ничего не забыли."
    # DOCX 3.0: абзац 35183
    "Я осмотрел место, где мы сидели."
    # DOCX 3.0: абзац 35184
    ns_semyon "Гитара при нас, груши съедены, морс выпит."
    # DOCX 3.0: абзац 35184
    ns_semyon "Полный порядок."
    # DOCX 3.0: абзац 35185
    ns_popola "Тогда идём?"
    # DOCX 3.0: абзац 35186
    "Девола первой пошла к началу причала."
    # DOCX 3.0: абзац 35186
    "Мы с Пополой двинулись следом."
    # DOCX 35187: BG дорожка от лодочной станции, закат
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 35187: AMB вечерний шелест сосен, затихающий плеск воды
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 35188
    "На берегу уже заметно сгустились сумерки."
    # DOCX 3.0: абзац 35188
    "Сквозь стволы ещё пробивались последние лучи, но сама дорожка уходила в тень."
    # DOCX 3.0: абзац 35188
    "Девола поправила ремень гитарного чехла."
    # DOCX 3.0: абзац 35189
    ns_devola "Знаете, надо будет как-нибудь повторить."
    # DOCX 3.0: абзац 35190
    ns_popola "Обязательно."
    # DOCX 3.0: абзац 35191
    "Я посмотрел на обеих."
    # DOCX 3.0: абзац 35192
    ns_semyon "Только в следующий раз предупреждайте заранее, если собираетесь оценивать мои вокальные данные."
    # DOCX 3.0: абзац 35193
    "Девола рассмеялась."
    # DOCX 3.0: абзац 35194
    ns_devola "А вот теперь мне правда стало любопытно послушать твою песню про лодку."
    # DOCX 3.0: абзац 35195
    ns_semyon "Поздно."
    # DOCX 3.0: абзац 35195
    ns_semyon "На сегодня концерт закрыт."
    # DOCX 3.0: абзац 35196
    "Попола улыбнулась и пошла рядом со мной."
    # DOCX 3.0: абзац 35196
    "Мы направились обратно к лагерю, оставив позади пустой причал и темнеющее озеро."
    # DOCX 35197: HIDE Девола
    hide ns_d1_devola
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
    # DOCX 35197: HIDE Попола
    hide ns_d1_popola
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
    # DOCX 35197: JUMP V6D5_SIS_SEAM
    jump ns_lit_d5_sisseam
