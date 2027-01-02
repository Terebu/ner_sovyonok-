# -*- coding: utf-8 -*-
label ns_lit_d4_o21w:
    $ save_name = "D4-O21W · Ночная вахта: формуляр и старый корешок"
    $ ns_v611_scene = "D4-O21W"
    $ ns_d1_scene_name = "Ночная вахта: формуляр и старый корешок"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 23981: BG у библиотеки, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_library_exterior_evening', 'ext_ns_library_exterior_evening')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_ns_library_exterior_evening'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_library_exterior_evening')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 23981: AMB стрекот сверчков, шелест сосновых крон
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 23981: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 23982
    "Возле библиотеки мы столкнулись с Белой."
    # DOCX 3.0: абзац 23982
    "Она стояла под фонарём и сверяла лист с графиком ночных дежурств."
    # DOCX 23983: SHOW Белая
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
    # DOCX 3.0: абзац 23984
    ns_white "А вот и вы."
    # DOCX 3.0: абзац 23984
    ns_white "Семён, не возражаешь против короткого дежурства?"
    # DOCX 3.0: абзац 23985
    ns_semyon "Смотря где."
    # DOCX 3.0: абзац 23986
    ns_white "У старой калитки за библиотекой."
    # DOCX 3.0: абзац 23986
    ns_white "Нужно присмотреть за этим участком до прихода следующей пары."
    # DOCX 3.0: абзац 23988
    ns_twentyone "Первая смена ещё не закрыта?"
    # DOCX 3.0: абзац 23989
    ns_white "Именно."
    # DOCX 3.0: абзац 23989
    ns_white "Выйдете вдвоём?"
    # DOCX 3.0: абзац 23991
    ns_semyon "Почему бы и нет?"
    # DOCX 3.0: абзац 23992
    ns_twentyone "Тогда запишем нас обоих."
    # DOCX 3.0: абзац 23993
    "Белая протянула лист и карандаш."
    # DOCX 3.0: абзац 23993
    "21O пристроила бумагу на подоконнике и вписала наши имена."
    # DOCX 3.0: абзац 23994
    ns_white "Держитесь так, чтобы просматривалась лагерная дорога."
    # DOCX 3.0: абзац 23994
    ns_white "За калитку не выходите."
    # DOCX 3.0: абзац 23995
    ns_semyon "Понял."
    # DOCX 3.0: абзац 23996
    "Вернув Белой расписание и карандаш, 21O обернулась к двери библиотеки."
    # DOCX 3.0: абзац 23997
    ns_twentyone "Подожди минуту."
    # DOCX 3.0: абзац 23997
    ns_twentyone "Возьму фонарик."
    # DOCX 3.0: абзац 23998
    ns_semyon "Только фонарик?"
    # DOCX 3.0: абзац 24000
    ns_twentyone "Возможно, ещё кое-что."
    # DOCX 24001: Пауза
    # DOCX 24001: BG библиотека, вид снаружи, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_night', 'ext_library_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 24002
    "Через пару минут 21O вышла с другим, нетолстым сборником рассказов."
    # DOCX 3.0: абзац 24002
    "Из кармана торчал фонарик, между страницами книги виднелся бумажный свёрток."
    # DOCX 3.0: абзац 24003
    ns_semyon "Даже на ночную вахту с литературой?"
    # DOCX 3.0: абзац 24004
    ns_twentyone "Не вижу смысла отказываться от чтения, если обстановка позволит."
    # DOCX 3.0: абзац 24005
    "Она заперла дверь на ключ и убрала его в карман."
    # DOCX 3.0: абзац 24006
    ns_semyon "А я уж решил, что ты собираешься принимать экзамен у дежурных."
    # DOCX 3.0: абзац 24007
    ns_twentyone "При необходимости могу организовать."
    # DOCX 3.0: абзац 24008
    ns_semyon "Нет уж, спасибо."
    # DOCX 3.0: абзац 24009
    "Она обогнула здание библиотеки."
    # DOCX 24010: BG старая калитка за библиотекой, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_gate_behind_library_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_gate_behind_library_night')
    show ns_d1_bg v611_ext_ns_gate_behind_library_night zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 24010: Новая сцена (нет в оригинальном БЛ): тихий участок за зданием библиотеки, старая деревянная калитка в ограде лагеря и скамейка под деревьями; вдали сквозь стволы просматривается освещённая лагерная дорожка







    # DOCX 24010: AMB шелест опавшей листвы, стрекот сверчков, негромкое поскрипывание ветвей
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 24011
    "За библиотекой пахло сырой листвой."
    # DOCX 3.0: абзац 24011
    "Со скамьи возле старой калитки хорошо просматривались ограда и освещённая дорожка."
    # DOCX 3.0: абзац 24011
    "21O посветила под ноги."
    # DOCX 3.0: абзац 24012
    ns_twentyone "Подходящая точка."
    # DOCX 3.0: абзац 24013
    "Я сел."
    # DOCX 3.0: абзац 24014
    ns_semyon "Не далековато от неё устроились?"
    # DOCX 3.0: абзац 24015
    ns_twentyone "Сорок два шага от угла библиотеки."
    # DOCX 3.0: абзац 24015
    ns_twentyone "Вполне приемлемая дистанция."
    # DOCX 3.0: абзац 24016
    ns_semyon "Ты даже шаги успела отсчитать?"
    # DOCX 3.0: абзац 24017
    ns_twentyone "Да."
    # DOCX 3.0: абзац 24017
    ns_twentyone "А заодно заметила, что у тебя развязался шнурок."
    # DOCX 3.0: абзац 24018
    "Шнурок действительно волочился по земле."
    # DOCX 3.0: абзац 24019
    ns_semyon "Удивительно, как я вообще досюда дошёл живым."
    # DOCX 3.0: абзац 24020
    "21O подсветила мне ботинок фонариком."
    # DOCX 3.0: абзац 24020
    "Работая здоровой правой рукой и аккуратно прихватывая конец шнурка пальцами левой, я кое-как завязал узел."
    # DOCX 3.0: абзац 24021
    ns_semyon "Благодарю за своевременное выявление нарушения."
    # DOCX 3.0: абзац 24022
    ns_twentyone "Постарайся больше его не допускать."
    # DOCX 3.0: абзац 24023
    "Она присела и положила сборник на колени."
    # DOCX 3.0: абзац 24024
    ns_semyon "Кстати, что это у тебя заложено?"
    # DOCX 3.0: абзац 24026
    ns_twentyone "Хорошо, что спросил."
    # DOCX 3.0: абзац 24026
    ns_twentyone "Я как раз хотела тебе показать."
    # DOCX 3.0: абзац 24027
    "Она развернула свёрток: внутри лежал пожелтевший библиотечный формуляр."
    # DOCX 3.0: абзац 24027
    "Посветила на него."
    # DOCX 3.0: абзац 24028
    ns_twentyone "Сегодня я подняла старые библиотечные записи за три даты, которые мы нашли в архиве."
    # DOCX 3.0: абзац 24029
    "21O указала на последнюю заполненную строку."
    # DOCX 24030: Реквизит: последний августовский формуляр, 1985. «А. Соколов. Сборник. Без номера». Графа возврата пуста
    # DOCX 3.0: абзац 24031
    ns_semyon "Соколов?"
    # DOCX 3.0: абзац 24032
    ns_twentyone "Да."
    # DOCX 3.0: абзац 24032
    ns_twentyone "Те же фамилия и инициалы, что в августовской записи."
    # DOCX 3.0: абзац 24033
    "Рядом с названием шла мелкая приписка о местном издании и двух повестях под одной обложкой."
    # DOCX 3.0: абзац 24034
    ns_semyon "Погоди."
    # DOCX 3.0: абзац 24034
    ns_semyon "Это же описание моего сборника."
    # DOCX 3.0: абзац 24035
    ns_twentyone "Именно поэтому формуляр сразу бросился в глаза."
    # DOCX 3.0: абзац 24036
    ns_semyon "Про мой, который я сегодня оставил тебе подклеить?"
    # DOCX 3.0: абзац 24037
    ns_twentyone "Издание совпадает."
    # DOCX 3.0: абзац 24037
    ns_twentyone "Отсутствие номера — тоже."
    # DOCX 3.0: абзац 24037
    ns_twentyone "Но утверждать, что это один и тот же экземпляр, мы пока не можем."
    # DOCX 3.0: абзац 24039
    ns_semyon "Выходит, Соколов так и не сдал книгу?"
    # DOCX 3.0: абзац 24040
    ns_twentyone "По крайней мере, возврат в журнале не зафиксирован."
    # DOCX 3.0: абзац 24041
    ns_semyon "А если он просто бросил её в домике?"
    # DOCX 3.0: абзац 24041
    ns_semyon "Например, на седьмой день?"
    # DOCX 3.0: абзац 24043
    ns_twentyone "Возможно."
    # DOCX 3.0: абзац 24043
    ns_twentyone "Вот только мы даже не знаем, уехал ли он тогда из лагеря."
    # DOCX 3.0: абзац 24044
    ns_semyon "Да уж."
    # DOCX 3.0: абзац 24044
    ns_semyon "Один незакрытый формуляр, а вопросов только прибавилось."
    if ns_edition_flags.get('v6_council_vote', '') == "strict":
        # DOCX 3.0: абзац 24047
        ns_twentyone "Вот почему я и настаивала на системном учёте."
        # DOCX 3.0: абзац 24049
        ns_twentyone "Без этих записей мы бы даже не сопоставили сборник с архивом."
        # DOCX 3.0: абзац 24050
        ns_semyon "Ладно, тут спорить не буду."
        # DOCX 3.0: абзац 24050
        ns_semyon "Результат действительно есть."
        # DOCX 3.0: абзац 24051
        ns_twentyone "Приятно слышать."
        # DOCX 3.0: абзац 24052
        ns_semyon "Только не заводи теперь отдельный формуляр на каждую мою версию."
        # DOCX 3.0: абзац 24053
        ns_twentyone "Пока обойдёмся существующими документами."
    else:
        # DOCX 3.0: абзац 24056
        ns_twentyone "Я решила сначала показать это тебе."
        # DOCX 3.0: абзац 24057
        ns_semyon "Почему?"
        # DOCX 3.0: абзац 24058
        ns_twentyone "Потому что похожую книгу принёс именно ты."
        # DOCX 3.0: абзац 24058
        ns_twentyone "Считаю, ты вправе увидеть запись раньше, чем я передам её Белой."
        # DOCX 3.0: абзац 24060
        ns_semyon "Спасибо."
        # DOCX 3.0: абзац 24061
        ns_twentyone "Завтра покажем ей и формуляр, и твой экземпляр."
        # DOCX 3.0: абзац 24061
        ns_twentyone "Может быть, удастся зацепиться за что-то ещё."
        # DOCX 3.0: абзац 24062
        ns_semyon "Хорошо."
        # DOCX 3.0: абзац 24062
        ns_semyon "Только пока не будем записывать, что книга точно принадлежала ему."
        # DOCX 3.0: абзац 24063
        ns_twentyone "Разумеется."
    # DOCX 24064: Общая ветка
    # DOCX 3.0: абзац 24065
    "21O завернула формуляр в бумагу и убрала в карман."
    # DOCX 3.0: абзац 24065
    "У калитки всё оставалось неподвижным."
    # DOCX 3.0: абзац 24067
    "Она раскрыла принесённый сборник."
    # DOCX 3.0: абзац 24068
    ns_twentyone "Почитаем?"
    # DOCX 3.0: абзац 24069
    ns_semyon "Прямо на посту?"
    # DOCX 3.0: абзац 24070
    ns_twentyone "Почему нет?"
    # DOCX 3.0: абзац 24070
    ns_twentyone "Пока один читает, второй поглядывает на дорожку."
    # DOCX 3.0: абзац 24071
    "Она подсветила страницу фонариком."
    # DOCX 3.0: абзац 24072
    ns_twentyone "Начну?"
    # DOCX 3.0: абзац 24073
    ns_semyon "Давай."
    # DOCX 24074: SFX шелест книжных страниц
    # DOCX 3.0: абзац 24075
    "В рассказе, который она открыла, пожилой садовник пытался вычислить, кто каждое утро переставляет его лейку."
    # DOCX 3.0: абзац 24075
    "Сначала он подозревал соседских мальчишек, потом принялся за собственного помощника."
    # DOCX 3.0: абзац 24075
    "Когда садовник завёл тетрадь, чтобы записывать расположение инвентаря перед уходом, 21O на миг запнулась."
    # DOCX 3.0: абзац 24076
    ns_semyon "Что такое?"
    # DOCX 3.0: абзац 24077
    ns_twentyone "Вполне здравый подход."
    # DOCX 3.0: абзац 24078
    ns_semyon "А просто спросить у помощника он не догадался?"
    # DOCX 3.0: абзац 24080
    ns_twentyone "Судя по тексту — нет."
    # DOCX 3.0: абзац 24081
    ns_semyon "Вот тебе и корень всех его бед."
    # DOCX 3.0: абзац 24082
    "21O продолжила читать."
    # DOCX 24083: Пауза
    # DOCX 3.0: абзац 24084
    "Когда она дошла до конца страницы, я протянул правую руку."
    # DOCX 3.0: абзац 24085
    ns_semyon "Теперь моя очередь?"
    # DOCX 3.0: абзац 24086
    "21O передала мне сборник и посветила на него."
    # DOCX 3.0: абзац 24086
    "Оказалось, помощник убирал лейку, чтобы на неё не капало с дырявой крыши сарая."
    # DOCX 3.0: абзац 24087
    ns_semyon "Вот так."
    # DOCX 3.0: абзац 24087
    ns_semyon "Человек хотел помочь, а на него уже почти уголовное дело сшили."
    # DOCX 3.0: абзац 24088
    ns_twentyone "Садовнику стоило начать с проверки исходных условий."
    # DOCX 3.0: абзац 24089
    ns_semyon "Или хотя бы голову поднять и глянуть на потолок."
    # DOCX 3.0: абзац 24090
    "Я перелистнул страницу."
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal":
        # DOCX 3.0: абзац 24092
        "Когда я закончил следующий абзац, 21O придвинулась ближе, чтобы свет ровнее ложился на бумагу."
        # DOCX 3.0: абзац 24092
        "Наши плечи соприкоснулись."
        # DOCX 3.0: абзац 24093
        ns_twentyone "Семён."
        # DOCX 3.0: абзац 24095
        ns_semyon "Что такое?"
        # DOCX 3.0: абзац 24096
        ns_twentyone "Читай дальше."
        # DOCX 3.0: абзац 24096
        ns_twentyone "Мне нравится слушать."
        # DOCX 3.0: абзац 24097
        "Я дочитал страницу."
        # DOCX 3.0: абзац 24097
        "Она положила фонарик на скамью лучом к книге и коснулась моей правой ладони."
        # DOCX 3.0: абзац 24098
        ns_twentyone "Не останавливайся."
        # DOCX 3.0: абзац 24098
        # LIT31: redundant observation omitted.
        # DOCX 3.0: абзац 24100
        ns_twentyone "Мне всё равно, сколько страниц мы успеем прочесть."
        # DOCX 3.0: абзац 24101
        ns_semyon "Тогда не будем считать."
        # DOCX 3.0: абзац 24102
        ns_twentyone "Согласна."
        # DOCX 3.0: абзац 24103
        "Она убрала ладонь, давая мне перевернуть лист."
    else:
        # DOCX 3.0: абзац 24106
        ns_twentyone "Признаюсь, логика главного героя оставляет желать лучшего."
        # DOCX 3.0: абзац 24107
        ns_semyon "А ведь сперва ты одобрила его методику расследования."
        # DOCX 3.0: абзац 24108
        ns_twentyone "Методика была рабочей."
        # DOCX 3.0: абзац 24108
        ns_twentyone "Исходные допущения — нет."
        # DOCX 3.0: абзац 24109
        ns_semyon "Предлагаю отправить автору письменное замечание."
        # DOCX 3.0: абзац 24110
        ns_twentyone "Боюсь, автор уже не примет наши правки."
        # DOCX 3.0: абзац 24111
        ns_semyon "Тогда остаётся надеяться, что хотя бы лейка больше не пострадает."
        # DOCX 3.0: абзац 24112
        "Я вернул ей сборник, сам оглядел дорожку."
        # DOCX 3.0: абзац 24112
        "Она продолжила читать."
    # DOCX 24113: Общая ветка
    # DOCX 24113: Пауза
    # DOCX 24113: SFX приближающиеся шаги по опавшей листве
    # DOCX 3.0: абзац 24114
    "21O направила луч фонарика на тропинку."
    # DOCX 3.0: абзац 24115
    ns_pioneer "Добрый вечер!"
    # DOCX 3.0: абзац 24115
    ns_pioneer "Мы на смену."
    # DOCX 3.0: абзац 24116
    "Из-за угла вышли двое пионеров."
    # DOCX 3.0: абзац 24116
    "21O забрала сборник, и я поднялся."
    # DOCX 3.0: абзац 24117
    ns_pioneer "Всё спокойно?"
    # DOCX 3.0: абзац 24118
    ns_twentyone "Да."
    # DOCX 3.0: абзац 24118
    ns_twentyone "У калитки без изменений, возле ограды никого не было."
    # DOCX 3.0: абзац 24119
    ns_semyon "Осторожнее возле скамейки — в темноте легко зацепиться."
    # DOCX 3.0: абзац 24120
    ns_pioneer "Понятно."
    # DOCX 3.0: абзац 24120
    ns_pioneer "Спасибо."
    # DOCX 3.0: абзац 24121
    "Попрощавшись со сменщиками, мы двинулись к библиотеке."
    # DOCX 24122: BG библиотека, вид снаружи, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_night', 'ext_library_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 24122: AMB стрекот сверчков, шелест сосновых крон
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 24123
    "На освещённой дорожке 21O погасила фонарик и убрала его в карман."
    # DOCX 3.0: абзац 24123
    "У библиотеки она зашла внутрь, вынесла мой сборник с подклеенным уголком и заперла дверь."
    # DOCX 3.0: абзац 24124
    ns_semyon "Неплохое вышло дежурство."
    # DOCX 3.0: абзац 24125
    ns_twentyone "Согласна."
    # DOCX 3.0: абзац 24125
    ns_twentyone "Правда, рассказ мы так и не дочитали."
    # DOCX 3.0: абзац 24126
    ns_semyon "Оставим на следующий раз?"
    # DOCX 3.0: абзац 24128
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 24129
    "У развилки я поблагодарил её за починенный переплёт."
    # DOCX 3.0: абзац 24130
    ns_semyon "Тогда спокойной ночи."
    # DOCX 3.0: абзац 24131
    ns_twentyone "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 24132
    "Она пошла к своему домику, унося с собой книгу и старый формуляр."
    # DOCX 24133: HIDE 21O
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
    # DOCX 3.0: абзац 24134
    "Прижав книгу локтем к боку, я свернул к домику."
    # DOCX 3.0: абзац 24134
    "Дома первым делом верну на место закладку — билет лежал под черновиком."
    # DOCX 24135: JUMP V6D4_NIGHT
    jump ns_lit_d4_nighta
