# -*- coding: utf-8 -*-
label ns_lit_d5_devf1:
    $ save_name = "D5-DEVF1 · Пока звучит гитара"
    $ ns_v611_scene = "D5-DEVF1"
    $ ns_d1_scene_name = "Пока звучит гитара"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 34093: BG ext_boathouse_sunset | fade
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 34093: AMB ambience_lake_shore_evening
    $ ns_play_ambience('ambience_lake_shore_evening')
    if (('romance' if ns_edition_flags.get('day3_devola_listen', -1) == 0 else 'friendship')) == "romance" and ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 34093: MUSIC reflection_on_water
        $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
        # DOCX 34093: SHOW Девола
        show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(.5)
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
        # DOCX 3.0: абзац 34094
        "В дальнем конце причала действительно не было ни души."
        # DOCX 3.0: абзац 34094
        "Девола остановилась у широкого деревянного настила и окинула взглядом спокойное озеро."
        # DOCX 3.0: абзац 34095
        ns_devola "Устроимся здесь."
        # DOCX 3.0: абзац 34095
        ns_devola "До ужина ещё полно времени."
        # DOCX 3.0: абзац 34096
        "Я опустил гитарный чехол на сухие доски."
        # DOCX 3.0: абзац 34096
        "Девола достала из наружного кармана чехла тонкий сложенный плед и расстелила его на настиле, отступив от самой кромки воды."
        # DOCX 3.0: абзац 34096
        "Рядом легла тетрадь, и молния чехла мягко разошлась."
        # DOCX 3.0: абзац 34096
        "Я осторожно сел, опираясь правой ладонью на доски, и положил левую руку на колено."
        # DOCX 3.0: абзац 34096
        "Девола вытащила гитару и опустилась рядом."
        if ns_edition_flags.get('v6_dev_seam', '') == "chord_test":
            # DOCX 3.0: абзац 34098
            "Она пробежала пальцами по струнам, но, прежде чем заиграть, оглянулась на тёмную стену леса."
            # DOCX 3.0: абзац 34099
            ns_devola "Всё-таки странно вышло с тем аккордом."
            # DOCX 3.0: абзац 34100
            ns_semyon "Когда гул на пару секунд оборвался?"
            # DOCX 3.0: абзац 34101
            ns_devola "Угу."
            # DOCX 3.0: абзац 34101
            ns_devola "Даже потянуло дёрнуть ещё раз — просто убедиться, что у меня не галлюцинации."
            # DOCX 3.0: абзац 34102
            ns_semyon "И очень правильно, что не стали."
            # DOCX 3.0: абзац 34103
            "Она кивнула."
            # DOCX 3.0: абзац 34104
            ns_devola "Пусть Девятка сначала разберёт свои графики."
            # DOCX 3.0: абзац 34104
            ns_devola "Не хочу снова превращать гитару в измерительный прибор."
            # DOCX 3.0: абзац 34105
            ns_semyon "Тем более что сюда мы пришли точно не за замерами."
            # DOCX 3.0: абзац 34106
            "Девола улыбнулась и повернулась к воде."
        else:
            # DOCX 3.0: абзац 34108
            "Девола уложила гитару на колени и глубоко вдохнула свежий озёрный воздух."
            # DOCX 3.0: абзац 34109
            ns_devola "Вот здесь дышится совсем иначе."
            # DOCX 3.0: абзац 34110
            ns_semyon "Даже стабилизатора не слышно."
            # DOCX 3.0: абзац 34111
            ns_devola "Слава богу."
            # DOCX 3.0: абзац 34111
            ns_devola "А то я уже начинаю вздрагивать от каждого шороха."
            # DOCX 3.0: абзац 34112
            "Она посмотрела на пустую лодку, лениво покачивавшуюся у ближних свай."
            # DOCX 3.0: абзац 34113
            ns_devola "Сегодня хочется слушать что-нибудь нормальное."
            # DOCX 3.0: абзац 34114
            ns_semyon "Например, собственную песню?"
            # DOCX 3.0: абзац 34115
            ns_devola "В самую точку."
        # DOCX 3.0: абзац 34117
        "Порыв ветра с озера шустро перелистнул пару страниц раскрытой тетради."
        # DOCX 3.0: абзац 34117
        "Девола поспешно прижала ладонью нужный разворот."
        # DOCX 3.0: абзац 34118
        ns_devola "Вот вредина."
        # DOCX 3.0: абзац 34118
        ns_devola "Только нашла нужную строчку."
        # DOCX 3.0: абзац 34119
        "У края пледа лежал гладкий камешек."
        # DOCX 3.0: абзац 34119
        "Я подобрал его правой рукой и протянул ей."
        # DOCX 3.0: абзац 34119
        "Она положила его на уголок листа."
        # DOCX 3.0: абзац 34120
        ns_devola "Спасибо."
        # DOCX 3.0: абзац 34120
        ns_devola "Теперь ноты хотя бы не улетят в озеро."
        # DOCX 3.0: абзац 34121
        ns_semyon "Было бы обидно утопить песню ещё до премьеры."
        # DOCX 3.0: абзац 34122
        "Она улыбнулась и поудобнее перехватила гриф."
        # DOCX 34123: MUSIC STOP
        stop music fadeout 2.0
        # DOCX 34123: SFX исполнение новой гитарной мелодии
        # DOCX 3.0: абзац 34124
        "На этот раз Девола не стала возвращаться к привычной «У реки»."
        # DOCX 3.0: абзац 34124
        "Над водой поплыла та новая мелодия, которую мы сегодня собирали по кусочкам в яблоневом саду и за кулисами эстрады."
        # DOCX 3.0: абзац 34124
        "Она запела негромко, изредка бросая взгляд в тетрадь."
        # DOCX 3.0: абзац 34124
        "Там, где слов ещё не хватало, она просто вела мотив голосом."
        # DOCX 3.0: абзац 34124
        "Я сразу узнал переход, над которым мы бились за сценой — теперь ничего не царапало слух, и хотелось просто сидеть и слушать."
        # DOCX 3.0: абзац 34124
        "Когда отзвучал последний аккорд, Девола не сразу отпустила струны."
        # DOCX 3.0: абзац 34125
        ns_devola "Ну как?"
        # DOCX 3.0: абзац 34126
        ns_semyon "Мне очень нравится."
        # DOCX 3.0: абзац 34127
        ns_devola "И ни одного замечания?"
        # DOCX 3.0: абзац 34128
        ns_semyon "Представь себе."
        # DOCX 3.0: абзац 34128
        ns_semyon "Музыкальный редактор полностью удовлетворён."
        # DOCX 3.0: абзац 34129
        "Она рассмеялась и бережно уложила гитару в раскрытый чехол."
        # DOCX 3.0: абзац 34130
        ns_devola "Тогда пока так и оставлю."
        # DOCX 3.0: абзац 34130
        ns_devola "Остальное допишется само, когда придёт настроение."
        # DOCX 3.0: абзац 34131
        ns_semyon "Никуда она от тебя не убежит."
        # DOCX 3.0: абзац 34132
        "Девола опустила взгляд на тетрадь."
        # DOCX 3.0: абзац 34133
        ns_devola "Знаешь, мне сегодня уже несколько раз хотелось просто отложить гитару и поговорить с тобой."
        # DOCX 3.0: абзац 34134
        ns_semyon "Так откладывай."
        # DOCX 3.0: абзац 34134
        ns_semyon "Я никуда не бегу."
        # DOCX 3.0: абзац 34135
        "Она сняла камешек с листа, закрыла тетрадь и положила её рядом с чехлом."
        # DOCX 3.0: абзац 34135
        "Потом полностью развернулась ко мне."
        # DOCX 3.0: абзац 34136
        ns_devola "Семён, можно тебя об одном попросить?"
        # DOCX 3.0: абзац 34137
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 34138
        ns_devola "Останься со мной до конца смены."
        # DOCX 3.0: абзац 34139
        "Я посмотрел ей в глаза."
        # DOCX 3.0: абзац 34140
        ns_devola "Не пойми превратно."
        # DOCX 3.0: абзац 34140
        ns_devola "Я не требую, чтобы ты ходил за мной хвостом каждую минуту."
        # DOCX 3.0: абзац 34141
        "Она на мгновение замолчала, собираясь с мыслями."
        # DOCX 3.0: абзац 34142
        ns_devola "И клясться, что после лагеря мы обязательно останемся вместе, тоже не прошу."
        # DOCX 3.0: абзац 34142
        ns_devola "Ни ты, ни я понятия не имеем, что будет за воротами."
        # DOCX 3.0: абзац 34143
        "Я молча кивнул."
        # DOCX 3.0: абзац 34144
        ns_devola "Просто я хочу провести эти оставшиеся дни рядом с человеком, которого люблю."
        # DOCX 3.0: абзац 34145
        "Она не отвела взгляда."
        # DOCX 3.0: абзац 34146
        ns_devola "А люблю я тебя, Семён."
        # DOCX 34147: MUSIC a_promise_from_distant_days
        $ ns_play_music('a_promise_from_distant_days', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 34148
        "Я улыбнулся."
        # DOCX 3.0: абзац 34149
        ns_semyon "Похоже, нам обоим хочется одного и того же."
        # DOCX 3.0: абзац 34150
        ns_devola "Правда?"
        # DOCX 3.0: абзац 34151
        ns_semyon "Я тоже тебя люблю."
        # DOCX 3.0: абзац 34151
        ns_semyon "И до конца смены точно никуда от тебя не денусь."
        # DOCX 3.0: абзац 34152
        ns_devola "Даже со всеми моими недописанными песнями?"
        # DOCX 3.0: абзац 34153
        ns_semyon "Особенно с ними."
        # DOCX 3.0: абзац 34153
        ns_semyon "Мне же надо дослушать, чем они закончатся."
        # DOCX 3.0: абзац 34154
        "Девола подалась ближе."
        # DOCX 3.0: абзац 34155
        ns_devola "Тогда можно тебя поцеловать?"
        # DOCX 3.0: абзац 34156
        ns_semyon "Можно."
        # DOCX 3.0: абзац 34157
        "Я повернулся к ней, и её ладонь легла мне на плечо."
        # DOCX 3.0: абзац 34157
        "Мы наклонились навстречу и коротко, тепло поцеловались."
        # DOCX 3.0: абзац 34157
        "Когда Девола отстранилась, в глазах у неё стояла мягкая улыбка."
        # DOCX 34158: SFX громкий всплеск воды возле причала
        # DOCX 3.0: абзац 34159
        "Мы синхронно дёрнули головами в сторону озера."
        # DOCX 3.0: абзац 34159
        "По тёмной глади расходились широкие круги — прямо у настила выпрыгнула крупная рыба."
        # DOCX 3.0: абзац 34159
        "Девола посмотрела на воду и расхохоталась."
        # DOCX 3.0: абзац 34160
        ns_devola "Критиков на причал не приглашали!"
        # DOCX 3.0: абзац 34161
        ns_semyon "А вдруг ей просто понравилось выступление?"
        # DOCX 3.0: абзац 34162
        ns_devola "Тогда могла бы хотя бы дождаться финала."
        # DOCX 3.0: абзац 34163
        "Я рассмеялся."
        # DOCX 3.0: абзац 34163
        "Она придвинулась вплотную и опустила голову мне на плечо."
        # DOCX 3.0: абзац 34163
        "Так мы и сидели на пледе, глядя, как закат медленно гаснет на воде."
        # DOCX 34164: Пауза
        # DOCX 34164: SFX отдалённый сигнал к ужину
        # DOCX 3.0: абзац 34165
        "Девола выпрямилась и покосилась в сторону лагеря."
        # DOCX 3.0: абзац 34166
        ns_devola "Пожалуй, пора сворачиваться."
        # DOCX 3.0: абзац 34167
        "Она спрятала тетрадь с карандашом в боковой карман чехла и застегнула молнию."
        # DOCX 3.0: абзац 34167
        "Я поднялся, опираясь правой ладонью на доски, и помог ей свернуть плед."
        # DOCX 3.0: абзац 34167
        "Девола убрала его обратно в наружное отделение."
        # DOCX 3.0: абзац 34167
        "Гладкий камешек так и остался лежать на краю причала."
        # DOCX 3.0: абзац 34168
        ns_semyon "Ничего не забыли?"
        # DOCX 3.0: абзац 34169
        "Она бегло оглядела настил."
        # DOCX 3.0: абзац 34170
        ns_devola "Нет, всё при нас."
        # DOCX 3.0: абзац 34171
        "Я подхватил застёгнутый чехол правой рукой."
        # DOCX 3.0: абзац 34171
        "Девола встала и пошла рядом."
        # DOCX 34172: BG ext_path_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_sunset', 'ext_path_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_path_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_path_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34172: AMB ambience_forest_evening
        $ ns_play_ambience('ambience_forest_evening')
        # DOCX 3.0: абзац 34173
        "Мы покинули лодочную станцию и направились к столовой."
        # DOCX 34174: Пауза
        # DOCX 34175: BG int_dining_hall_people_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_people_sunset', 'int_dining_hall_people_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_dining_hall_people_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_dining_hall_people_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34175: AMB ambience_dining_hall_full
        $ ns_play_ambience('ambience_dining_hall_full')
        # DOCX 3.0: абзац 34176
        "На ужине мы заняли свободный столик у окна."
        # DOCX 3.0: абзац 34176
        "Чехол с гитарой Девола аккуратно пристроила возле своего стула, чтобы никто в проходе его не задел."
        # DOCX 3.0: абзац 34176
        "За едой она пару раз вполголоса возвращалась к нашему новому мотиву, но тетрадь доставать не стала."
        # DOCX 3.0: абзац 34176
        "Поужинав, мы отнесли подносы, забрали гитару и вышли на улицу."
        # DOCX 34177: Пауза
        # DOCX 34178: BG крыльцо медпункта, ночь
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_night', 'ext_aidpost_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_aidpost_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_aidpost_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34178: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 34179
        "На столике под навесом действительно стояли две чистые тарелки."
        # DOCX 3.0: абзац 34179
        "Девола прислонила гитарный чехол к стене и заглянула в приоткрытую дверь медпункта."
        # DOCX 3.0: абзац 34180
        ns_popola "Чайник ещё горячий!"
        # DOCX 3.0: абзац 34180
        ns_popola "Кружки рядом!"
        # DOCX 3.0: абзац 34181
        ns_devola "Спасибо!"
        # DOCX 3.0: абзац 34182
        "Через минуту она вышла с чайником и двумя кружками."
        # DOCX 3.0: абзац 34182
        "Я вытащил из кармана шорт свёрток с антоновкой и развернул платок."
        # DOCX 3.0: абзац 34182
        "Заметив яблоко, Девола рассмеялась."
        # DOCX 3.0: абзац 34183
        ns_devola "Ты его реально донёс до вечера!"
        # DOCX 3.0: абзац 34184
        ns_semyon "После такого знакомства выбросить его было бы просто некультурно."
        # DOCX 3.0: абзац 34185
        "Она сбегала в медпункт за небольшим ножом, срезала оставшуюся мякоть и разложила дольки по тарелкам."
        # DOCX 3.0: абзац 34186
        ns_devola "Только чаю себе послаще намешай."
        # DOCX 3.0: абзац 34187
        ns_semyon "Помню."
        # DOCX 3.0: абзац 34187
        ns_semyon "Уже усвоено опытным путём."
        # DOCX 3.0: абзац 34188
        "Мы расселись за столиком и принялись за вечерний чай."
        # DOCX 34189: Пауза
        # DOCX 3.0: абзац 34190
        "К моменту, когда кружки опустели, в жилых домиках начали одно за другим гаснуть окна."
        # DOCX 3.0: абзац 34190
        "Девола отнесла посуду внутрь медпункта и вернулась на крыльцо."
        # DOCX 3.0: абзац 34190
        "До отбоя оставалось всего ничего."
        # DOCX 3.0: абзац 34190
        "Она расстегнула чехол, вытащила гитару и устроилась на верхней ступеньке."
        # DOCX 3.0: абзац 34191
        ns_devola "Сыграю ещё пару минут, и разойдёмся спать."
        # DOCX 3.0: абзац 34192
        "Я сел рядом."
        # DOCX 34193: SFX одиночный звук открытой гитарной струны
        # DOCX 3.0: абзац 34194
        "Девола тихо запела знакомый мотив из «У реки»."
        # DOCX 3.0: абзац 34194
        "Я уже собирался негромко подхватить, когда со стороны тёмного леса донёсся слабый, едва уловимый звук."
        # DOCX 34195: SFX слабый отдалённый импульс, напоминающий человеческий голос
        # DOCX 3.0: абзац 34196
        "На мгновение мне почудилось, что там снова позвали меня по имени."
        # DOCX 3.0: абзац 34196
        "Девола оборвала песню и ладонью заглушила струны."
        # DOCX 3.0: абзац 34197
        ns_devola "Ты тоже слышал?"
        # DOCX 3.0: абзац 34198
        ns_semyon "Да."
        # DOCX 3.0: абзац 34198
        ns_semyon "Как будто кто-то позвал меня."
        # DOCX 3.0: абзац 34199
        "Она всмотрелась в темноту между стволами."
        # DOCX 3.0: абзац 34199
        "В свете лагерных фонарей виднелись только пустые отрезки дорожки — никто оттуда не выходил."
        # DOCX 3.0: абзац 34199
        "Девола опустила глаза на гриф и мягко взяла новый аккорд из нашей сегодняшней мелодии."
        # DOCX 34200: SFX мягкий гитарный аккорд
        # DOCX 3.0: абзац 34201
        "Мы замерли, прислушиваясь."
        # DOCX 3.0: абзац 34201
        "На этот раз лес ответил полной тишиной."
        # DOCX 3.0: абзац 34202
        ns_devola "Вот так-то, жестянка."
        # DOCX 3.0: абзац 34202
        ns_devola "Эту песню ты ещё не выучила."
        # DOCX 3.0: абзац 34203
        ns_semyon "А может, просто совпало?"
        # DOCX 3.0: абзац 34204
        ns_devola "Может быть."
        # DOCX 3.0: абзац 34204
        ns_devola "Отсюда даже толком не разобрать, откуда прилетело."
        # DOCX 3.0: абзац 34205
        "Больше играть она не стала."
        # DOCX 3.0: абзац 34205
        "Убрав гитару в чехол, Девола застегнула молнию и поставила её рядом с собой."
        # DOCX 3.0: абзац 34206
        ns_devola "Утром расскажем Девятке."
        # DOCX 3.0: абзац 34206
        ns_devola "Пусть держит в уме."
        # DOCX 3.0: абзац 34207
        ns_semyon "А на ночь оставим всё дежурным."
        # DOCX 3.0: абзац 34208
        "Она кивнула."
        # DOCX 3.0: абзац 34208
        "Несколько минут мы просто сидели на ступеньках, слушая тихий ночной лагерь."
        # DOCX 3.0: абзац 34209
        ns_devola "Ещё два дня."
        # DOCX 3.0: абзац 34210
        ns_semyon "Угу."
        # DOCX 3.0: абзац 34211
        "Девола перевела взгляд на гитарный чехол."
        # DOCX 3.0: абзац 34212
        ns_devola "Как думаешь, успеем дописать песню?"
        # DOCX 3.0: абзац 34213
        ns_semyon "А если не успеем?"
        # DOCX 3.0: абзац 34214
        "Она на мгновение задумалась и улыбнулась."
        # DOCX 3.0: абзац 34215
        ns_devola "Значит, останется незаконченной."
        # DOCX 3.0: абзац 34215
        ns_devola "Ничего страшного в этом не вижу."
        # DOCX 3.0: абзац 34216
        "Я улыбнулся в ответ."
        # DOCX 3.0: абзац 34216
        "Песня вполне могла подождать."
        # DOCX 3.0: абзац 34216
        "Смена ещё шла, и завтра меня снова ждал день рядом с Деволой."
        # DOCX 34217: HIDE Девола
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
        # DOCX 34217: SET v6_d5_ending = "dev_rom"
        $ ns_edition_flags['v6_d5_ending'] = "dev_rom"
        # DOCX 34217: ENDING V6_DEV_ROMANCE | complete
        # DOCX 34217: JUMP V6D5_TAG
        jump ns_lit_d5_taga
        # D5-DEVF2. Пока звучит гитара
    else:
        # DOCX 34219: SHOW Девола
        show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(.5)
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
        # DOCX 3.0: абзац 34220
        "Мы дошли до дальнего конца причала, но Девола постояла пару мгновений у воды и обернулась в сторону лагеря."
        # DOCX 3.0: абзац 34221
        ns_devola "Слушай, а давай всё-таки вернёмся на эстраду?"
        # DOCX 3.0: абзац 34222
        ns_semyon "Это ещё зачем?"
        # DOCX 3.0: абзац 34223
        ns_devola "Играть здесь отлично, а вот петь тебе придётся в полный голос."
        # DOCX 3.0: абзац 34223
        ns_devola "Перепугаешь всю местную рыбу."
        # DOCX 3.0: абзац 34224
        "Я покосился на спокойную гладь озера."
        # DOCX 3.0: абзац 34225
        ns_semyon "Неужели всё настолько запущено?"
        # DOCX 3.0: абзац 34226
        ns_devola "Вот сейчас и проверим!"
        # DOCX 3.0: абзац 34227
        "Она рассмеялась и бодро зашагала обратно к дорожке."
        # DOCX 3.0: абзац 34227
        "Я перехватил ручку гитарного чехла правой рукой и поплёлся следом."
        # DOCX 34228: BG ext_stage_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_d3_bg03_stage_dusk', 'ext_ns_d3_bg03_stage_dusk')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_ns_d3_bg03_stage_dusk'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_ns_d3_bg03_stage_dusk')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34228: AMB ambience_camp_center_evening
        $ ns_play_ambience('ambience_camp_center_evening')
        # DOCX 34228: MUSIC lets_be_friends
        $ ns_play_music('lets_be_friends', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 34229
        "Эстрада по-прежнему была пуста."
        # DOCX 3.0: абзац 34229
        "Над боковым входом уже зажёгся тёплый вечерний фонарь."
        # DOCX 3.0: абзац 34229
        "Девола поднялась на сцену и заглянула за кулисы."
        # DOCX 3.0: абзац 34230
        ns_devola "Отлично, стулья на месте!"
        # DOCX 3.0: абзац 34231
        "Я опустил гитарный чехол на деревянный ящик."
        # DOCX 3.0: абзац 34231
        "Девола подхватила один стул за спинку и вытащила его в круг света под фонарём."
        # DOCX 3.0: абзац 34231
        "Я вынес второй правой рукой."
        # DOCX 3.0: абзац 34231
        "Она положила нотную тетрадь на край ящика и достала гитару."
        # DOCX 3.0: абзац 34231
        "Я устроился напротив, осторожно положив левую руку с пластырем на колено."
        # DOCX 3.0: абзац 34231
        "Девола пробежала пальцами по струнам."
        # DOCX 3.0: абзац 34232
        ns_devola "Ну что, Семён?"
        # DOCX 3.0: абзац 34232
        ns_devola "Помнишь про обещанный зачёт по третьему куплету?"
        # DOCX 3.0: абзац 34233
        ns_semyon "Я до последнего надеялся, что экзаменатор про него забудет."
        # DOCX 3.0: абзац 34234
        ns_devola "Не дождёшься."
        # DOCX 3.0: абзац 34235
        ns_semyon "А пересдача в регламенте предусмотрена?"
        # DOCX 3.0: абзац 34236
        ns_devola "Неограниченное число подходов."
        # DOCX 34237: MUSIC STOP
        stop music fadeout 2.0
        # DOCX 34237: SFX вступительные гитарные аккорды
        # DOCX 3.0: абзац 34238
        "Девола сыграла вступление и коротко кивнула мне."
        # DOCX 3.0: абзац 34238
        "Я набрал в грудь воздуха и вступил."
        # DOCX 3.0: абзац 34238
        "Уже на первом слоге стало ясно, что я улетел куда-то совершенно не туда: её аккорд сидел ниже, а я потянулся за высокой нотой, оставшейся от вступления."
        # DOCX 3.0: абзац 34238
        "Девола сразу приглушила струны."
        # DOCX 3.0: абзац 34239
        ns_devola "Семён, куда тебя так под потолок унесло?"
        # DOCX 3.0: абзац 34240
        ns_semyon "Пытался добавить вокалу драматической выразительности."
        # DOCX 3.0: абзац 34241
        ns_devola "Выразительности хватило на два концерта вперёд."
        # DOCX 3.0: абзац 34242
        "Она дёрнула нужную ноту отдельно."
        # DOCX 3.0: абзац 34243
        ns_devola "Вот отсюда заходи."
        # DOCX 3.0: абзац 34244
        "Я аккуратно подстроился голосом."
        # DOCX 3.0: абзац 34244
        "Девола одобрительно кивнула и зашла на вступление заново."
        # DOCX 34245: SFX повторное гитарное вступление
        # DOCX 3.0: абзац 34246
        "На этот раз старт вышел ровным."
        # DOCX 3.0: абзац 34246
        "Но ближе к середине куплета язык зацепился сам за себя, и вместо нужного слова я на полном серьёзе выдал совершенно другое."
        # DOCX 3.0: абзац 34247
        ns_devola "Какая ещё табуретка?!"
        # DOCX 3.0: абзац 34248
        "Я попытался дотянуть строчку с каменным лицом, но, осознав, что именно только что пропел, не выдержал и рассмеялся."
        # DOCX 3.0: абзац 34248
        "Девола тоже фыркнула и сбилась с аккорда."
        # DOCX 34249: SFX оборвавшийся гитарный аккорд
        # DOCX 3.0: абзац 34250
        ns_semyon "Всё, сдаюсь."
        # DOCX 3.0: абзац 34250
        ns_semyon "Мне самому дико интересно, откуда она там выскочила."
        # DOCX 3.0: абзац 34251
        "Девола прижала ладонь к струнам и согнулась пополам от смеха."
        # DOCX 3.0: абзац 34252
        ns_semyon "Считай это смелой авторской импровизацией."
        # DOCX 3.0: абзац 34253
        ns_devola "Прибереги её для следующего шедевра."
        # DOCX 3.0: абзац 34254
        "Кое-как отдышавшись, Девола поправила гитару на коленях."
        # DOCX 3.0: абзац 34255
        ns_devola "Так, собираемся."
        # DOCX 3.0: абзац 34255
        ns_devola "Я буду отчётливее выделять опорный аккорд перед каждой строчкой."
        # DOCX 3.0: абзац 34255
        ns_devola "Держись за него."
        # DOCX 34256: SFX гитарное вступление в спокойном темпе
        # DOCX 3.0: абзац 34257
        "Я дождался кивка и запел."
        # DOCX 3.0: абзац 34257
        "В этот раз Девола повела мелодию спокойнее и размереннее."
        # DOCX 3.0: абзац 34257
        "Перед каждой новой строкой она мягко подсвечивала нужный аккорд."
        # DOCX 3.0: абзац 34257
        "Через пару тактов я перестал судорожно ловить каждую ноту и просто поймал её ритм."
        # DOCX 3.0: абзац 34257
        "Дотянув куплет до конца, я выдохнул и замолчал."
        # DOCX 3.0: абзац 34257
        "Девола поставила чистую точку заключительным аккордом."
        # DOCX 34258: SFX затихающий гитарный аккорд
        # DOCX 3.0: абзац 34259
        ns_devola "Вот!"
        # DOCX 3.0: абзац 34259
        ns_devola "Можешь же, когда захочешь!"
        # DOCX 3.0: абзац 34260
        ns_semyon "И заметь — ни одной табуретки не пострадало."
        # DOCX 3.0: абзац 34261
        "Девола рассмеялась."
        # DOCX 3.0: абзац 34262
        ns_devola "Зачёт принят."
        # DOCX 3.0: абзац 34263
        "Она опустила гитару на колени и перевела взгляд на пустые зрительские лавки."
        # DOCX 3.0: абзац 34264
        ns_devola "Знаешь, отличный сегодня вышел день."
        # DOCX 3.0: абзац 34265
        ns_semyon "Третий куплет?"
        # DOCX 3.0: абзац 34266
        ns_devola "Да не только."
        # DOCX 3.0: абзац 34267
        "Она повернулась ко мне."
        # DOCX 3.0: абзац 34268
        ns_devola "Помнишь, как мы сегодня спорили за кулисами про переход к припеву?"
        # DOCX 3.0: абзац 34269
        ns_semyon "Про музыкальные грабли?"
        # DOCX 3.0: абзац 34270
        ns_devola "Ага."
        # DOCX 3.0: абзац 34270
        ns_devola "Мне так понравилось, что ты действительно слушал."
        # DOCX 3.0: абзац 34270
        ns_devola "Не просто ждал, пока я заведу что-нибудь весёленькое для фона, а вникал в то, что я пытаюсь сложить."
        # DOCX 3.0: абзац 34271
        "Я посмотрел на потёртую нотную тетрадь."
        # DOCX 3.0: абзац 34272
        ns_semyon "Ну так песня действительно цепляет."
        # DOCX 3.0: абзац 34273
        ns_devola "Вот именно."
        # DOCX 3.0: абзац 34273
        ns_devola "Моя песня."
        # DOCX 3.0: абзац 34274
        "Она тихо задела нижнюю струну."
        # DOCX 3.0: абзац 34275
        ns_devola "От меня вечно ждут, что я сейчас устрою балаган и всех развеселю."
        # DOCX 3.0: абзац 34275
        ns_devola "А если рядом оказывается Попола, сразу просят спеть дуэтом — «как положено»."
        # DOCX 3.0: абзац 34276
        ns_semyon "А сегодня тебе достался один сомнительный вокалист."
        # DOCX 3.0: абзац 34277
        "Девола тепло улыбнулась."
        # DOCX 3.0: абзац 34278
        ns_devola "Зато он ни разу не попросил позвать Пополу, чтобы вышло «правильно»."
        # DOCX 3.0: абзац 34279
        ns_semyon "Захочу послушать дуэт — позову обеих."
        # DOCX 3.0: абзац 34279
        ns_semyon "А сегодня мы работали над твоей песней."
        # DOCX 3.0: абзац 34280
        "Она кивнула."
        # DOCX 3.0: абзац 34281
        ns_devola "Спасибо, Семён."
        # DOCX 3.0: абзац 34281
        ns_devola "Хороший ты друг."
        # DOCX 3.0: абзац 34282
        ns_semyon "Даже с поправкой на мой музыкальный слух?"
        # DOCX 3.0: абзац 34283
        ns_devola "Слух мы тебе ещё подтянем."
        # DOCX 3.0: абзац 34284
        "Я рассмеялся."
        # DOCX 3.0: абзац 34285
        ns_semyon "Значит, завтра снова на репетицию?"
        # DOCX 3.0: абзац 34286
        ns_devola "Если выкроим свободный час."
        # DOCX 3.0: абзац 34286
        ns_devola "Добьём песню и ещё раз прогоним третий куплет."
        # DOCX 3.0: абзац 34287
        ns_semyon "Только без аттестационной комиссии."
        # DOCX 3.0: абзац 34288
        "Девола придержала гриф и протянула мне сжатый кулак."
        # DOCX 3.0: абзац 34288
        "Я легко стукнулся с ней правым."
        # DOCX 3.0: абзац 34289
        ns_devola "За соавторство!"
        # DOCX 3.0: абзац 34290
        ns_semyon "И за дорогу без грабель."
        # DOCX 34291: SFX отдалённый сигнал к ужину
        # DOCX 3.0: абзац 34292
        "Девола глянула в сторону столовой."
        # DOCX 3.0: абзац 34293
        ns_devola "Вот теперь точно сворачиваемся."
        # DOCX 3.0: абзац 34294
        "Она уложила гитару в чехол, сунула тетрадь с карандашом в боковой карман и застегнула молнию."
        # DOCX 3.0: абзац 34294
        "Мы занесли оба стула обратно за кулисы."
        # DOCX 3.0: абзац 34294
        "Девола проверила ящик, убедилась, что ничего не забыто, и щёлкнула выключателем фонаря над боковым входом."
        # DOCX 3.0: абзац 34294
        "Я подхватил чехол правой рукой, и мы пошли к столовой."
        # DOCX 34295: BG int_dining_hall_people_sunset
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_people_sunset', 'int_dining_hall_people_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_dining_hall_people_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_dining_hall_people_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34295: AMB ambience_dining_hall_full
        $ ns_play_ambience('ambience_dining_hall_full')
        # DOCX 34295: MUSIC my_daily_life
        $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 34296
        "За ужином Девола снова допытывалась, каким вообще чудом в третьем куплете материализовалась табуретка."
        # DOCX 3.0: абзац 34296
        "Я честно прогнал пропущенную строчку про себя, но никакой логической связи так и не нашёл."
        # DOCX 3.0: абзац 34297
        ns_devola "Ладно."
        # DOCX 3.0: абзац 34297
        ns_devola "Запишем это в единственную загадку смены, к которой не нужно привлекать Девятку."
        # DOCX 3.0: абзац 34298
        ns_semyon "Хоть одна пусть останется без графиков и отчётов."
        # DOCX 3.0: абзац 34299
        "Доев, мы отнесли подносы, забрали гитару у её стула и вышли на вечерний воздух."
        # DOCX 34300: BG ext_aidpost_night | fade
        $ ns_d1_time = "НОЧЬ"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_night', 'ext_aidpost_night')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_aidpost_night'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_aidpost_night')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 34300: AMB ambience_camp_center_night
        $ ns_play_ambience('ambience_camp_center_night')
        # DOCX 3.0: абзац 34301
        "Попола слово сдержала."
        # DOCX 3.0: абзац 34301
        "На столике под навесом ждали две чистые тарелки, прикрытые салфеткой."
        # DOCX 3.0: абзац 34301
        "Девола поставила гитарный чехол к стене и заглянула внутрь медпункта."
        # DOCX 3.0: абзац 34302
        ns_popola "Чайник на столе!"
        # DOCX 3.0: абзац 34302
        ns_popola "Кружки в шкафу!"
        # DOCX 3.0: абзац 34303
        ns_devola "Спасибо!"
        # DOCX 3.0: абзац 34304
        "Пока она ходила за чаем, я выудил из кармана шорт завёрнутую антоновку."
        # DOCX 3.0: абзац 34304
        "Вернувшись, Девола сразу приметила яблоко и улыбнулась."
        # DOCX 3.0: абзац 34305
        ns_devola "А вот и главный виновник утренней травмы."
        # DOCX 3.0: абзац 34306
        ns_semyon "Прошу заметить — он так и не извинился."
        # DOCX 3.0: абзац 34307
        "Девола нарезала оставшуюся мякоть на обе тарелки и разлила горячий чай по кружкам."
        # DOCX 34308: SFX чай льётся в кружки
        # DOCX 3.0: абзац 34309
        "Я попробовал дольку антоновки и поспешно запил её чаем."
        # DOCX 3.0: абзац 34310
        ns_semyon "За день она слаще не стала."
        # DOCX 3.0: абзац 34311
        "Девола рассмеялась."
        # DOCX 3.0: абзац 34311
        "Мы спокойно допили чай, собрали посуду и отнесли всё обратно в медпункт."
        # DOCX 3.0: абзац 34311
        "До отбоя ещё оставалось несколько минут."
        # DOCX 3.0: абзац 34311
        "Девола вышла на крыльцо, вытащила гитару и села на верхнюю ступеньку."
        # DOCX 3.0: абзац 34311
        "Я устроился рядом."
        # DOCX 3.0: абзац 34312
        ns_devola "Давай ещё разок послушаем начало."
        # DOCX 3.0: абзац 34312
        ns_devola "Обещаю, петь сегодня больше не заставлю."
        # DOCX 3.0: абзац 34313
        ns_semyon "Неслыханное милосердие."
        # DOCX 3.0: абзац 34314
        "Она улыбнулась и тихо взяла знакомый мотив."
        # DOCX 34315: SFX несколько тихих гитарных аккордов
        # DOCX 3.0: абзац 34316
        "Последняя нота ещё таяла в воздухе, когда со стороны тёмного леса вдруг долетел слабый, обрывистый отголосок, отдалённо напоминавший продолжение мелодии."
        # DOCX 34317: SFX отдалённый прерывистый звук, напоминающий эхо мелодии и человеческого голоса
        # DOCX 3.0: абзац 34318
        "Мне почудилось, что в этом отзвуке снова промелькнуло моё имя."
        # DOCX 3.0: абзац 34318
        "Девола резко прижала ладонь к струнам."
        # DOCX 3.0: абзац 34319
        ns_devola "Слышал?"
        # DOCX 3.0: абзац 34320
        ns_semyon "Да."
        # DOCX 3.0: абзац 34320
        ns_semyon "Будто снова позвали меня."
        # DOCX 3.0: абзац 34321
        "Она всмотрелась в тёмные сосны."
        # DOCX 3.0: абзац 34321
        "Я тоже прислушался, но ночь вокруг снова была абсолютно тихой."
        # DOCX 3.0: абзац 34322
        ns_devola "Похоже, у нас завёлся слишком настойчивый поклонник."
        # DOCX 3.0: абзац 34322
        ns_devola "Мог бы хотя бы дождаться конца репетиции."
        # DOCX 3.0: абзац 34323
        "Она коротко улыбнулась, но продолжать игру не стала."
        # DOCX 3.0: абзац 34324
        ns_devola "Утром расскажем Белой и Девятке."
        # DOCX 3.0: абзац 34324
        ns_devola "Пусть знают, что мы это слышали."
        # DOCX 3.0: абзац 34325
        ns_semyon "Только без заявлений, что лес действительно подпевал гитаре."
        # DOCX 3.0: абзац 34326
        ns_devola "Само собой."
        # DOCX 3.0: абзац 34326
        ns_devola "Мы даже не знаем, откуда именно шёл звук."
        # DOCX 3.0: абзац 34327
        "Она аккуратно уложила гитару в чехол и застегнула молнию."
        # DOCX 3.0: абзац 34327
        "Я перевёл взгляд на пустую дорожку под фонарями."
        # DOCX 3.0: абзац 34328
        ns_semyon "Ещё два дня."
        # DOCX 3.0: абзац 34329
        ns_devola "Угу."
        # DOCX 3.0: абзац 34329
        ns_devola "Успеем и с загадками разобраться, и порепетировать."
        # DOCX 3.0: абзац 34330
        ns_semyon "Главное — не перепутать одно с другим."
        # DOCX 3.0: абзац 34331
        "Она рассмеялась и поднялась со ступеньки."
        # DOCX 3.0: абзац 34332
        ns_devola "Ну всё, соавтор."
        # DOCX 3.0: абзац 34332
        ns_devola "До завтра!"
        # DOCX 3.0: абзац 34333
        ns_semyon "Спокойной ночи, Девола."
        # DOCX 3.0: абзац 34334
        "Она закинула ремень чехла на плечо, помахала мне и пошла к своему домику."
        # DOCX 34335: HIDE Девола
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
        # DOCX 3.0: абзац 34336
        "Я встал с крыльца, машинально проверил пластырь на левом запястье и зашагал домой."
        # DOCX 3.0: абзац 34336
        "Завтра впереди ждало немало дел."
        # DOCX 3.0: абзац 34336
        "Но третий куплет я твёрдо решил прогнать про себя ещё до завтрака."
        # DOCX 34337: SET v6_d5_ending = "dev_fr"
        $ ns_edition_flags['v6_d5_ending'] = "dev_fr"
        # DOCX 34337: ENDING V6_DEV_FRIENDSHIP | complete
        # DOCX 34337: JUMP V6D5_TAG
        jump ns_lit_d5_taga
    jump ns_lit_d5_popa
