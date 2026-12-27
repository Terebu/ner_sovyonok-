# -*- coding: utf-8 -*-
label ns_ed_1_02672:
    pass
    $ save_name = "Сцена 4. Книга для цветовода"
    $ ns_d1_scene_name = "Сцена 4. Книга для цветовода"
    $ ns_v611_scene = "Сцена 4. Книга для цветовода"
    # Музыкальный акцент: Книга и библиотечный поиск — музыка уступает тишине.
    stop music fadeout 2.0
    hide ns_ed_frame
    hide ns_d1_twob
    hide ns_d1_nines
    hide ns_d1_sixo
    hide ns_d1_twentyone
    hide ns_d1_white
    hide ns_d1_a2
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.45), always=True)
    hide ns_ed_frame
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 4011: Фон: ext_path_day — дорожка к библиотеке (стандартный фон БЛ)
    # DOCX 3.0: абзац 4012
    "По пути 6O вытащила из кармана свою стопку пакетиков с семенами."
    # DOCX 3.0: абзац 4013
    ns_semyon "Ты их прямо с собой носила?"
    # LIT3: physical entrance/return at source paragraph 4014
    if (not renpy.showing('ns_d1_sixo')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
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
    # DOCX 3.0: абзац 4014
    ns_sixo "Конечно!"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4014
    ns_sixo "Чтобы сразу 21O показать, какие сорта мне нужны."
    # DOCX 3.0: абзац 4015
    "Она пересчитала пакетики, убедилась, что ни один не вывалился, и сунула обратно в карман."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4016
    ns_sixo "Хоть бы у неё нашлась подходящая книжка."
    # DOCX 3.0: абзац 4017
    ns_semyon "Если в этом лагере вообще существует книга про цветы, мы её точно откопаем."
    # DOCX 3.0: абзац 4018
    ns_sixo "Очень на это надеюсь!"
    # DOCX служебная ремарка, абзац 4019: Фон: ext_library_day — крыльцо библиотеки (стандартный фон БЛ)
    # DOCX 3.0: абзац 4020
    "До библиотеки оставалось пара десятков шагов."
    # DOCX 3.0: абзац 4021
    "Я поднялся на крыльцо и придержал дверь, пропуская 6O внутрь."
    # DOCX служебная ремарка, абзац 4022: Фон: int_library_day — библиотека днём (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4023: Музыка: тихая спокойная тема библиотеки БЛ
    # DOCX служебная ремарка, абзац 4024: Звук: приглушённый стук закрывающейся двери
    # DOCX 3.0: абзац 4025
    "Внутри стояла прохладная тишина."
    # DOCX 3.0: абзац 4026
    "После шумной столовой она действовала почти мгновенно."
    # DOCX 3.0: абзац 4027
    "Из открытого окна тянуло тёплым воздухом, полосы света ложились на столы и стеллажи, и пахло старой бумагой и деревянными полками."
    hide ns_ed_frame
    $ ns_background('int_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_library_day')
    # DOCX 3.0: абзац 4028
    "За библиотечным столом сидела 21O, методично перебирая стопку читательских карточек."
    # DOCX служебная ремарка, абзац 4029: Спрайт: 21O — спокойная, поднимает взгляд от стола
    # DOCX 3.0: абзац 4030
    "Услышав дверь, она подняла голову."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4031
    ns_twentyone "Добрый день."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4032
    ns_sixo "Привет, 21O!"
    # DOCX 3.0: абзац 4033
    "6O подошла к столу и выложила перед ней веер из пакетиков с семенами."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4034
    ns_sixo "У тебя случайно нет книги про садовые цветы?"
    # DOCX 3.0: абзац 4034
    ns_sixo "Мне нужно пару вещей уточнить."
    # DOCX 3.0: абзац 4035
    "21O отложила карточки и посмотрела на яркие пакетики."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4036
    ns_twentyone "Что именно тебя интересует?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4037
    ns_sixo "Хочу понять, какие из этих нормально растут в полутени."
    # DOCX 3.0: абзац 4037
    ns_sixo "И желательно, чтобы они цвели не все в одну неделю, а по очереди."
    # DOCX 3.0: абзац 4038
    "Она подвинула пакетики поближе, чтобы было видно названия."
    # DOCX 3.0: абзац 4039
    "21O взяла один, прочла надпись, затем пробежала глазами остальные."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4040
    ns_twentyone "Думаю, подберём."
    # DOCX 3.0: абзац 4041
    "Она встала из-за стола и пошла к дальним стеллажам."
    # DOCX 3.0: абзац 4042
    "6O быстро сгребла семена и поспешила за ней, а я пошёл следом — просто за компанию."
    # DOCX 3.0: абзац 4043
    "У одного из стеллажей 21O остановилась и быстро провела взглядом по корешкам."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4044
    ns_twentyone "Здесь общая ботаника."
    # DOCX 3.0: абзац 4044
    ns_twentyone "Справочники по садоводству на полку ниже."
    # DOCX 3.0: абзац 4045
    "Она присела, вытащила довольно увесистый том, быстро пролистала оглавление и протянула книгу 6O."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4046
    ns_twentyone "Начни с этой."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4047
    ns_sixo "Ого, какая толстая!"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4048
    ns_twentyone "Там не только цветы."
    # DOCX 3.0: абзац 4048
    ns_twentyone "Есть разделы по декоративным растениям, кустарникам и составу почвы."
    # DOCX 3.0: абзац 4049
    "Пока 6O открывала оглавление, 21O достала с соседней полки вторую книгу — потоньше, в потёртом тканевом переплёте."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4050
    ns_twentyone "А эта целиком посвящена цветоводству."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4051
    ns_sixo "Можно я обе полистаю?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4052
    ns_twentyone "Разумеется."
    # DOCX 3.0: абзац 4052
    ns_twentyone "Только пройди за читательский стол, в проходе неудобно."
    # DOCX 3.0: абзац 4053
    "Она передала вторую книгу."
    # DOCX 3.0: абзац 4054
    "Мы вернулись к длинному столу, где 6O разложила оба тома и снова выстроила свои пакетики."
    # DOCX 3.0: абзац 4055
    "21O подвинула к ней стул."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4056
    ns_twentyone "Ищи сразу по предметному указателю в конце."
    # DOCX 3.0: абзац 4056
    ns_twentyone "Сэкономишь время."
    # DOCX 3.0: абзац 4057
    ns_sixo "Точно, спасибо!"
    # DOCX 3.0: абзац 4058
    "Она открыла книгу с последних страниц и повела пальцем по строчкам."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4059
    ns_sixo "Так… Астры, анютины глазки…"
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 4060
    "Найдя нужный номер, она быстро перелистала страницы."
    # DOCX 3.0: абзац 4061
    "Я подсел рядом и заглянул в разворот."
    # DOCX 3.0: абзац 4062
    "На цветной вклейке были нарисованы цветы разных оттенков; 6O приложила к странице подходящий пакетик."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4063
    ns_sixo "Вот они, один в один!"
    # DOCX 3.0: абзац 4064
    "21O наклонилась и показала пальцем на короткий абзац под рисунком."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4065
    ns_twentyone "Вот здесь указаны требования к освещению."
    # DOCX 3.0: абзац 4066
    "6O быстро пробежала строчки глазами."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4067
    ns_sixo "Значит, полутень им не страшна?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4068
    ns_twentyone "По описанию — вполне подходят."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4069
    ns_sixo "Тогда их и посажу с теневой стороны!"
    # DOCX 3.0: абзац 4070
    "Она вытащила из кармана небольшой блокнот и огрызок карандаша."
    # DOCX 3.0: абзац 4071
    "На развороте уже хватало мелких заметок, но 6O нашла свободное место и аккуратно выписала название сорта и номер страницы, потом ещё раз сверилась с пакетиком."
    # DOCX 3.0: абзац 4072
    "Я усмехнулся."
    # DOCX 3.0: абзац 4073
    "У человека уже собственная проектная документация по клумбе, причём серьёзнее, чем у иных контор."
    # DOCX 3.0: абзац 4074
    "Пока 6O рылась в указателе дальше, 21O повернулась ко мне."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4075
    ns_twentyone "Кстати, Семён."
    # DOCX 3.0: абзац 4075
    ns_twentyone "Ты уже открывал книгу, которую взял утром?"
    # DOCX 3.0: абзац 4076
    "Я вспомнил про книгу, которая так и лежала на тумбочке в двенадцатом домике."
label ns_ed_1_02733:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 0):
        jump ns_ed_1_02744
    # DOCX 3.0: абзац 4077
    ns_semyon "Пока нет."
    # DOCX 3.0: абзац 4077
    ns_semyon "Утро выдалось слишком бодрым, не добрался ещё."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4078
    ns_twentyone "Понятно."
    # DOCX 3.0: абзац 4078
    ns_twentyone "Я думала, мы сможем продолжить утренний разговор."
    # DOCX 3.0: абзац 4079
    ns_semyon "Тебе самой интересна вся эта научная фантастика?"
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_reserved_thoughtful',):
        show ns_ed_twentyone pioneer_reserved_thoughtful as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4080
    "21O на мгновение задумалась."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4081
    ns_twentyone "В определённой степени."
    # DOCX 3.0: абзац 4081
    ns_twentyone "Любопытно смотреть, как авторы пытаются логично объяснить явления, которых в реальности никто не доказал."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4081
    ns_twentyone "Особенно с поправкой на год, когда книга писалась."
    # DOCX 3.0: абзац 4082
    ns_semyon "То есть тебе важнее не сама выдумка, а то, насколько правдоподобно она собрана?"
    # DOCX 3.0: абзац 4083
    ns_twentyone "Именно."
    # DOCX 3.0: абзац 4083
    ns_twentyone "Иногда сама попытка объяснения оказывается интереснее итогового сюжета."
    # DOCX 3.0: абзац 4084
    "Я призадумался — в этом и правда что-то было."
    # DOCX 3.0: абзац 4085
    "Когда читаешь книжку про путешествия во времени или таинственные острова, сама по себе выдумка держит первые десять страниц."
    # DOCX 3.0: абзац 4086
    "А дальше ты всё равно начинаешь проверять автора на прочность: сходится ли у него механика, не разваливаются ли правила на середине главы, и вообще — веришь ли ты в то, что так могло бы сработать."
    # DOCX 3.0: абзац 4087
    ns_semyon "Тогда сегодня вечером постараюсь начать."
    # DOCX 3.0: абзац 4087
    ns_semyon "Чтобы завтра было что обсуждать."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4088
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 4088
    ns_twentyone "Будет интересно услышать твоё мнение."
    # DOCX 3.0: абзац 4089
    "Я кивнул и заодно вспомнил про утреннюю просьбу соседа."
    # DOCX 3.0: абзац 4090
    ns_semyon "Да, ещё момент."
    jump ns_ed_1_02755
label ns_ed_1_02744:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 1):
        jump ns_ed_1_02755
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4090
    ns_semyon "9S заинтересовался этой книгой — просил дать ему почитать, когда я закончу."
    $ ns_reveal_name('twentyone')
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_reserved_thoughtful',):
        show ns_ed_twentyone pioneer_reserved_thoughtful as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4091
    "21O ответила без колебаний, чётко и по-деловому:"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4092
    ns_twentyone "Если он захочет её взять, пусть сначала зайдёт сюда."
    # DOCX 3.0: абзац 4092
    ns_twentyone "Я переоформлю книгу на его карточку."
    # DOCX 3.0: абзац 4093
    "Никаких «передай сам под честное слово» — учёт есть учёт."
    # DOCX 3.0: абзац 4094
    ns_semyon "Ладно, передам ему."
    # DOCX 3.0: абзац 4095
    "21O кивнула и снова глянула на стол с книгами."
label ns_ed_1_02755:
    pass
    # DOCX 3.0: абзац 4096
    "А 6O уже перелистнула на следующую цветную вклейку и подтолкнула том ближе к нам."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4097
    ns_sixo "Смотрите, какие классные!"
    # DOCX 3.0: абзац 4098
    "На странице была целая россыпь разноцветных астр — светлые, тёмные, с разной формой лепестков."
    # DOCX 3.0: абзац 4099
    "6O полюбовалась ими и повернулась к 21O."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4100
    ns_sixo "А тебе какие больше нравятся?"
    # DOCX 3.0: абзац 4101
    "21O наклонилась над разворотом, внимательно оглядела рисунок и ткнула пальцем в куст насыщенного фиолетового цвета."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4102
    ns_twentyone "Эти."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4103
    ns_sixo "Правда?"
    # DOCX 3.0: абзац 4103
    ns_sixo "Мне фиолетовые тоже нравятся!"
    # DOCX 3.0: абзац 4103
    ns_sixo "Хотя белые тоже красивые."
    # DOCX 3.0: абзац 4103
    ns_sixo "А если посадить их рядом…"
    # DOCX 3.0: абзац 4104
    "Она подтянула блокнот и принялась быстро рисовать ряды кружков."
    # DOCX 3.0: абзац 4105
    ns_semyon "Это уже чертёж клумбы пошёл?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4106
    ns_sixo "Ага!"
    # DOCX 3.0: абзац 4106
    ns_sixo "Сюда белые, рядом фиолетовые."
    # DOCX 3.0: абзац 4106
    ns_sixo "Осталось проверить, какое расстояние между ними оставлять."
    # DOCX 3.0: абзац 4107
    "Она провела между кружками пару линий."
    # DOCX 3.0: абзац 4108
    "Выходило похоже на план посадки, только кружки лепились друг к другу, как пассажиры в электричке в час пик."
    # DOCX 3.0: абзац 4109
    ns_semyon "Ты бы им места побольше оставила."
    # DOCX 3.0: абзац 4109
    ns_semyon "А то вырастут и начнут друг друга локтями толкать."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_idle_curious',):
        show ns_ed_sixo pioneer_idle_curious as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4110
    "6O задумчиво нахмурилась, а 21O спокойно ткнула карандашом в нужную строчку в книге."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4111
    ns_twentyone "Схема посадки и интервал указаны здесь."
    # DOCX 3.0: абзац 4112
    "6O прочитала, взяла ластик, стёрла половину кружков и перерисовала их свободнее."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4113
    ns_sixo "Тогда примерно вот так."
    # DOCX 3.0: абзац 4114
    "Я склонил голову набок, оценивая новый чертёж."
    # DOCX 3.0: абзац 4115
    ns_semyon "Серьёзный подход."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4116
    ns_sixo "А как иначе?"
    # DOCX 3.0: абзац 4116
    ns_sixo "Иначе потом все цветы вылезут в одном углу, а другой будет лысый."
    # DOCX 3.0: абзац 4117
    "Она поправила ещё пару кружков и развернула блокнот к нам."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4118
    ns_sixo "Ну как?"
    # DOCX 3.0: абзац 4119
    "21O внимательно просмотрела схему."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4120
    ns_twentyone "Вполне разумно."
    # DOCX 3.0: абзац 4120
    ns_twentyone "Только сначала проверь, хватит ли тебе семян на такую площадь."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4121
    ns_sixo "Ой… точно!"
    # DOCX 3.0: абзац 4122
    "Она высыпала пакетики рядом с блокнотом и снова взялась сверять названия со своими пометками."
    # DOCX 3.0: абзац 4123
    "Я сидел и смотрел, как из кучки бумажных пакетов и потёртого блокнота постепенно рождается вполне рабочий план."
    # DOCX 3.0: абзац 4124
    "Не просто порыв «хочу красивые цветочки», а нормальная, продуманная затея."
    # DOCX 3.0: абзац 4125
    "И вроде даже моя скромная роль тут пригодилась — не каждый день тебя зовут в консультанты по ландшафтному дизайну, пусть даже твоя работа сводится к тому, чтобы держать книгу и напоминать, что цветам нужно место."
    # DOCX 3.0: абзац 4126
    "В библиотеке было тихо, пахло старой бумагой, никто не гнал на построение и не требовал сдавать нормативы."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4127
    "Похоже, после сегодняшнего дня у меня появилось ещё одно проверенное место, куда можно заглянуть, когда захочется передохнуть от лагерной суеты."
    jump ns_ed_1_02785
