# -*- coding: utf-8 -*-
label ns_lit_d4_n9w:
    $ save_name = "D4-N9W · Ночная вахта: сигнал на двое"
    $ ns_v611_scene = "D4-N9W"
    $ ns_d1_scene_name = "Ночная вахта: сигнал на двое"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 22000: BG интерьер столовой, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_sunset', 'int_dining_hall_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_dining_hall_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_dining_hall_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22000: AMB негромкие разговоры, звон посуды
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 22001
    "К нашему возвращению в столовой оставалось совсем немного людей."
    # DOCX 3.0: абзац 22002
    "Гречка успела остыть, но после прогулки и нескольких часов возни в мастерской я был готов простить ей этот небольшой недостаток."
    # DOCX 3.0: абзац 22003
    "Девятка поставил чехол с прибором рядом с собой и принялся за ужин."
    # DOCX 3.0: абзац 22004
    "Когда мы уже собирали пустую посуду на поднос, возле нашего стола остановилась Белая."
    # DOCX 22005: SHOW Белая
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
    # DOCX 3.0: абзац 22006
    ns_white "Хорошо, что застала вас обоих."
    # DOCX 3.0: абзац 22006
    ns_white "Девятка, оборудование, которое вы сегодня собрали, можно использовать для наблюдения непосредственно возле леса?"
    # DOCX 3.0: абзац 22007
    ns_nines "Да."
    # DOCX 3.0: абзац 22007
    ns_nines "Только придётся немного перекинуть подключение."
    # DOCX 3.0: абзац 22008
    ns_white "Тогда прошу вас вдвоём проверить участок перед северным поворотом."
    # DOCX 3.0: абзац 22008
    ns_white "Останетесь там до полуночи, пока не подойдёт сменная пара."
    # DOCX 3.0: абзац 22009
    "Я поставил пустую кружку на поднос."
    # DOCX 3.0: абзац 22010
    ns_semyon "До самого поворота идти не нужно?"
    # DOCX 3.0: абзац 22011
    ns_white "Нет."
    # DOCX 3.0: абзац 22011
    ns_white "Остановитесь перед обозначенной границей и не пересекайте её ни при каких обстоятельствах."
    # DOCX 3.0: абзац 22012
    "Девятка коротко кивнул."
    # DOCX 3.0: абзац 22013
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 22013
    ns_nines "Тогда сначала зайдём в клуб за приёмником."
    # DOCX 3.0: абзац 22014
    "Белая достала из кармана небольшой фонарик и протянула мне."
    # DOCX 3.0: абзац 22015
    ns_white "Возьмите."
    # DOCX 3.0: абзац 22015
    ns_white "На обратном пути пригодится."
    # DOCX 3.0: абзац 22016
    "Я забрал фонарик правой рукой и щёлкнул выключателем, проверяя батарейку."
    # DOCX 3.0: абзац 22017
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 22017
    ns_semyon "Без него я опять начну пересчитывать корни носками."
    # DOCX 3.0: абзац 22018
    ns_white "Именно поэтому смотрите под ноги."
    # DOCX 22019: Пауза
    # DOCX 22020: BG интерьер технического клуба, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_clubs_male_day', 'int_clubs_male_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_clubs_male_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_clubs_male_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 22021
    "Девятка положил чехол со своим прибором на верстак и проверил брезентовую сумку, которую мы оставили здесь после спуска с крыши."
    # DOCX 3.0: абзац 22022
    "«ВЭФ» лежал внутри вместе со свёрнутым кабелем."
    # DOCX 3.0: абзац 22023
    "Девятка снял с полки моток синей изоленты и сунул его в боковой карман сумки."
    # DOCX 3.0: абзац 22024
    "Я заметил это и усмехнулся."
    # DOCX 3.0: абзац 22025
    ns_semyon "Всё-таки признал её необходимость?"
    # DOCX 3.0: абзац 22026
    ns_nines "Пригодится, если разъём начнёт разбалтываться."
    # DOCX 3.0: абзац 22027
    ns_semyon "Вот с этого и начинается настоящая вера."
    # DOCX 3.0: абзац 22028
    "Девятка рассмеялся."
    # DOCX 3.0: абзац 22029
    "Он перекинул ремень брезентовой сумки через плечо, подхватил чехол с прибором и направился к выходу."
    # DOCX 3.0: абзац 22030
    "Я щёлкнул выключателем света и вышел следом."
    # DOCX 22031: Пауза
    # DOCX 22032: BG лесная тропинка, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path2_night', 'ext_path2_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path2_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path2_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22032: AMB шум сосновых крон, стрекот ночных насекомых
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 22032: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 22033
    "За пределами освещённых лагерных дорожек фонарик оказался куда полезнее, чем я думал."
    # DOCX 3.0: абзац 22034
    "Его тусклый жёлтый луч выхватывал из темноты торчащие корни, сухие ветки и мелкие выбоины в земле."
    # DOCX 3.0: абзац 22035
    "Девятка шёл рядом, придерживая сумку, чтобы не хлопала по боку при каждом шаге."
    # DOCX 3.0: абзац 22036
    "Когда мы вышли к разрешённому участку перед поворотом, я опустил луч на землю возле его кед."
    # DOCX 3.0: абзац 22037
    ns_nines "Посвети немного выше, пожалуйста."
    # DOCX 3.0: абзац 22038
    "Я приподнял фонарик."
    # DOCX 3.0: абзац 22039
    "Девятка сразу отвернулся."
    # DOCX 3.0: абзац 22040
    ns_nines "Не в глаза!"
    # DOCX 3.0: абзац 22041
    ns_semyon "Отлично распределили обязанности."
    # DOCX 3.0: абзац 22041
    ns_semyon "Ты заземляешь, я ослепляю."
    # DOCX 3.0: абзац 22042
    "Он рассмеялся и кивнул на широкий пень неподалёку."
    # DOCX 3.0: абзац 22043
    ns_nines "Давай здесь устроимся."
    # DOCX 3.0: абзац 22044
    "Возле пня нашлось достаточно ровное место под аппаратуру."
    # DOCX 3.0: абзац 22045
    "Девятка опустил сумку на сухую хвою, вытащил приёмник и поставил перед собой."
    # DOCX 3.0: абзац 22045
    "Затем достал собственный прибор из чехла и занялся проводами."
    # DOCX 3.0: абзац 22046
    "Я продолжал светить ему на рабочее место."
    # DOCX 3.0: абзац 22047
    ns_semyon "Надеюсь, советский радиоприёмник рассчитан на такие условия эксплуатации?"
    # DOCX 3.0: абзац 22048
    ns_nines "Не знаю."
    # DOCX 3.0: абзац 22048
    ns_nines "Надо глянуть соответствующий ГОСТ."
    # DOCX 3.0: абзац 22049
    ns_semyon "Только не сегодня."
    # DOCX 3.0: абзац 22050
    "Он улыбнулся и включил аппаратуру."
    # DOCX 22051: SFX ровное шипение радиоприёмника
    # DOCX 3.0: абзац 22052
    "Из динамика полился знакомый шум."
    # DOCX 3.0: абзац 22053
    "Девятка несколько секунд следил за показаниями, потом немного подкрутил настройку."
    # DOCX 3.0: абзац 22054
    "Ничего не поменялось."
    # DOCX 3.0: абзац 22055
    "Стрелка лениво дрожала у нуля, а из динамика всё так же тянулось ровное шипение."
    # DOCX 3.0: абзац 22056
    ns_nines "Пока один фон."
    # DOCX 3.0: абзац 22057
    ns_semyon "Ну, тогда предлагаю не стоять над ним всей делегацией."
    # DOCX 3.0: абзац 22058
    "Я смахнул с широкого пня сухие сосновые иголки и сел с краю."
    # DOCX 3.0: абзац 22059
    "Девятка устроился рядом."
    # DOCX 3.0: абзац 22059
    "«ВЭФ» и его прибор остались на сухой хвое у наших ног, а пустая сумка сползла к боку."
    # DOCX 3.0: абзац 22059
    "Ремень с плеча он так и не снял."
    # DOCX 3.0: абзац 22060
    "Я положил фонарик на свободный край пня, направив луч в землю прямо перед нами."
    if ns_edition_flags.get('v6_council_vote', '') == "open":
        # DOCX 3.0: абзац 22062
        "Девятка посмотрел на освещённую хвою."
        # DOCX 3.0: абзац 22063
        ns_nines "Кстати, спасибо, что сегодня поддержал меня на совете."
        # DOCX 3.0: абзац 22064
        ns_semyon "Насчёт архива?"
        # DOCX 3.0: абзац 22065
        ns_nines "Да."
        # DOCX 3.0: абзац 22065
        ns_nines "Мне не хотелось снова что-то прятать от остальных."
        # DOCX 3.0: абзац 22066
        "Он поправил ремень сумки на плече."
        # DOCX 3.0: абзац 22067
        ns_nines "Особенно после того, как утром мы сами пообещали обсуждать новые сведения вместе."
        # DOCX 3.0: абзац 22068
        ns_semyon "Ну, одно дело — не знать ответа."
        # DOCX 3.0: абзац 22068
        ns_semyon "Совсем другое — делать вид, будто вопроса вообще не существует."
        # DOCX 3.0: абзац 22069
        ns_nines "Именно."
        # DOCX 3.0: абзац 22070
        ns_semyon "Только давай не будем докладывать о каждой помехе так, будто нашли новое пересечение."
        # DOCX 3.0: абзац 22071
        "Девятка глянул на приёмник."
        # DOCX 3.0: абзац 22072
        ns_nines "Конечно."
        # DOCX 3.0: абзац 22072
        ns_nines "Например, сейчас докладывать вообще не о чем."
        # DOCX 3.0: абзац 22073
        ns_semyon "И замечательно."
    elif ns_edition_flags.get('v6_council_vote', '') == "wait":
        # DOCX 3.0: абзац 22075
        "Девятка прислушался к ровному шипению приёмника."
        # DOCX 3.0: абзац 22076
        ns_nines "Знаешь, я сначала немного разозлился, когда ты предложил отложить разговор про архив."
        # DOCX 3.0: абзац 22077
        ns_semyon "Заметил."
        # DOCX 3.0: абзац 22078
        ns_nines "Мне казалось, мы снова начинаем что-то скрывать."
        # DOCX 3.0: абзац 22079
        "Он посмотрел в сторону лагеря."
        # DOCX 3.0: абзац 22079
        "Между соснами просвечивали редкие жёлтые окна."
        # DOCX 3.0: абзац 22080
        ns_nines "Но сейчас думаю, остальным правда не помешает хотя бы нормально выспаться."
        # DOCX 3.0: абзац 22081
        ns_semyon "Особенно если за ночь выйдет нащупать что-нибудь толковое."
        # DOCX 3.0: абзац 22082
        ns_nines "Да."
        # DOCX 3.0: абзац 22082
        ns_nines "Только утром обязательно вернёмся к этому разговору."
        # DOCX 3.0: абзац 22083
        ns_semyon "Помню."
        # DOCX 3.0: абзац 22083
        ns_semyon "Мы ведь договорились дальше его не тянуть."
        # DOCX 3.0: абзац 22084
        "Девятка кивнул."
    else:
        # DOCX 3.0: абзац 22086
        "Девятка достал блокнот и сверился с записанным временем начала дежурства."
        # DOCX 3.0: абзац 22087
        ns_nines "По новому протоколу придётся указать точное время возвращения."
        # DOCX 3.0: абзац 22088
        ns_semyon "Прямо до минуты?"
        # DOCX 3.0: абзац 22089
        ns_nines "Желательно."
        # DOCX 3.0: абзац 22090
        ns_semyon "А если задержимся на пару минут?"
        # DOCX 3.0: абзац 22091
        "Он задумался."
        # DOCX 3.0: абзац 22092
        ns_nines "Наверное, надо будет объяснить причину."
        # DOCX 3.0: абзац 22093
        ns_semyon "Так и вижу: «Опоздание вызвано необходимостью обойти особо крупный сосновый корень»."
        # DOCX 3.0: абзац 22094
        ns_nines "В двух экземплярах."
        # DOCX 3.0: абзац 22095
        "Я повернулся к нему."
        # DOCX 3.0: абзац 22096
        ns_semyon "Девятка, ты слишком много общаешься с 21O."
        # DOCX 3.0: абзац 22097
        "Он рассмеялся, захлопнул блокнот и сунул его обратно в карман."
    # DOCX 22099: Общая ветка
    # DOCX 22100: Пауза
    # DOCX 3.0: абзац 22101
    "Время от времени Девятка наклонялся к аппаратуре."
    # DOCX 3.0: абзац 22102
    "Он уже несколько раз проверил показания, но стрелка приёмника по-прежнему держалась примерно на одном месте."
    # DOCX 3.0: абзац 22103
    "В очередной раз он потянулся к разъёму, проверил, плотно ли сидит штекер, и поправил кабель."
    # DOCX 3.0: абзац 22104
    ns_semyon "Ты его уже проверял."
    # DOCX 3.0: абзац 22105
    ns_nines "Знаю."
    # DOCX 3.0: абзац 22106
    "Он убрал руку, но через несколько секунд снова наклонился к экрану своего прибора."
    # DOCX 3.0: абзац 22107
    "Я глянул на брезентовый ремень, который всё ещё висел у него на плече."
    # DOCX 3.0: абзац 22108
    ns_semyon "Девятка, тебя что-то грызёт?"
    # DOCX 3.0: абзац 22109
    "Он перестал теребить кабель."
    # DOCX 3.0: абзац 22110
    ns_nines "Можно кое-что спросить?"
    # DOCX 3.0: абзац 22111
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 22112
    ns_nines "Только давай без шуток."
    # DOCX 3.0: абзац 22113
    "Я развернулся к нему на пне."
    # DOCX 3.0: абзац 22114
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 22115
    "Девятка опустил ладонь на корпус приёмника."
    # DOCX 3.0: абзац 22116
    ns_nines "Допустим, мы разберёмся с пересечением."
    # DOCX 3.0: абзац 22116
    ns_nines "Найдём способ его закрыть, и тебе больше не понадобится этот прибор."
    # DOCX 3.0: абзац 22117
    ns_semyon "Допустим."
    # DOCX 3.0: абзац 22118
    ns_nines "А я тогда буду тебе нужен?"
    # DOCX 3.0: абзац 22119
    "Я не сразу уловил, куда он клонит."
    # DOCX 3.0: абзац 22120
    ns_semyon "В каком смысле?"
    # DOCX 3.0: абзац 22121
    "Он провёл пальцем по металлической решётке динамика."
    # DOCX 3.0: абзац 22122
    ns_nines "Сейчас ты приходишь ко мне, потому что я помогаю разобраться в происходящем."
    # DOCX 3.0: абзац 22122
    ns_nines "Поймать сигнал, прочитать данные, починить технику."
    # DOCX 3.0: абзац 22123
    "Девятка сделал короткую паузу."
    # DOCX 3.0: абзац 22124
    ns_nines "Это как с ключом."
    # DOCX 3.0: абзац 22124
    ns_nines "Пока дверь закрыта — он нужен."
    # DOCX 3.0: абзац 22124
    ns_nines "А когда открылась, его можно убрать в карман."
    # DOCX 3.0: абзац 22125
    "Я посмотрел на сумку у его ног."
    # DOCX 3.0: абзац 22126
    ns_semyon "Сними, пожалуйста, всё это и поставь рядом."
    # DOCX 3.0: абзац 22126
    ns_semyon "А то сидишь так, будто в любую секунду готов куда-то сорваться."
    # DOCX 3.0: абзац 22127
    "Девятка глянул на ремень."
    # DOCX 3.0: абзац 22128
    "Он стянул его с плеча, прислонил сумку к пню и немного отодвинул аппаратуру, чтобы случайно не задеть кабель."
    # DOCX 3.0: абзац 22129
    ns_semyon "Вот."
    # DOCX 3.0: абзац 22129
    ns_semyon "А теперь давай спокойно разберёмся."
    # DOCX 3.0: абзац 22130
    "Он повернулся ко мне."
    # DOCX 3.0: абзац 22131
    ns_semyon "Помнишь, как вчера в домике осталась гореть лампа?"
    # DOCX 3.0: абзац 22132
    ns_nines "Да."
    # DOCX 3.0: абзац 22133
    ns_semyon "Мне тогда вообще не нужен был сканер."
    # DOCX 3.0: абзац 22133
    ns_semyon "Мне хватало знать, что на соседней кровати кто-то есть."
    # DOCX 3.0: абзац 22134
    "Девятка опустил взгляд."
    # DOCX 3.0: абзац 22135
    ns_semyon "А сегодня мы договаривались, кто в следующий раз пойдёт за хлебом."
    # DOCX 3.0: абзац 22135
    ns_semyon "Помнишь, чья очередь?"
    # DOCX 3.0: абзац 22136
    ns_nines "Твоя."
    # DOCX 3.0: абзац 22137
    ns_semyon "Вот."
    # DOCX 3.0: абзац 22137
    ns_semyon "Мне для этого не нужно, чтобы у тебя работал сканер."
    # DOCX 3.0: абзац 22138
    "Я немного сдвинул фонарик в сторону, чтобы луч не бил Девятке прямо в ботинки."
    # DOCX 3.0: абзац 22139
    ns_semyon "С тобой можно поговорить, сыграть в шахматы или просто посидеть рядом."
    # DOCX 3.0: абзац 22139
    ns_semyon "Для этого совершенно необязательно, чтобы посреди лагеря творилась какая-то чертовщина."
    # DOCX 3.0: абзац 22140
    "Девятка поднял на меня глаза."
    # DOCX 3.0: абзац 22141
    ns_semyon "Ты мне нужен не как отвёртка, а как ты."
    # DOCX 3.0: абзац 22142
    "Он какое-то время молчал."
    # DOCX 3.0: абзац 22143
    "Из динамика приёмника всё так же неслось ровное шипение."
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 22145
        "Девятка придвинулся ближе."
        # DOCX 3.0: абзац 22146
        "Я положил правую ладонь на колено, и он осторожно взял меня за руку."
        # DOCX 3.0: абзац 22147
        ns_nines "Значит, мне необязательно постоянно придумывать повод, чтобы побыть с тобой?"
        # DOCX 3.0: абзац 22148
        ns_semyon "Необязательно."
        # DOCX 3.0: абзац 22149
        "Он переплёл свои пальцы с моими."
        # DOCX 3.0: абзац 22150
        ns_nines "Хорошо."
        # DOCX 3.0: абзац 22151
        "Я покосился на приёмник."
        # DOCX 3.0: абзац 22152
        ns_semyon "Правда, совсем отключать сканер посреди вахты нам, пожалуй, не стоит."
        # DOCX 3.0: абзац 22153
        "Девятка улыбнулся."
        # DOCX 3.0: абзац 22154
        ns_nines "21O этого точно не пропустит."
        # DOCX 3.0: абзац 22155
        ns_semyon "Ещё потребует занести в журнал причину отключения."
        # DOCX 3.0: абзац 22156
        ns_nines "И что мы напишем?"
        # DOCX 3.0: абзац 22157
        ns_semyon "Плановый отдых оборудования."
        # DOCX 3.0: абзац 22158
        "Он рассмеялся и прислонился плечом к моему правому плечу."
        # DOCX 3.0: абзац 22159
        "Мы продолжили сидеть рядом."
        # DOCX 3.0: абзац 22159
        "Девятка изредка поглядывал на экран прибора, но к разъёму больше не тянулся."
    else:
        # DOCX 3.0: абзац 22161
        "Девятка полез в карман рубашки и вытащил две карамельки."
        # DOCX 3.0: абзац 22162
        "Одну протянул мне."
        # DOCX 3.0: абзац 22163
        ns_semyon "Ого."
        # DOCX 3.0: абзац 22163
        ns_semyon "А вот про эту часть снаряжения ты мне ничего не говорил."
        # DOCX 3.0: абзац 22164
        ns_nines "Приберёг на случай, если захочется сладкого."
        # DOCX 3.0: абзац 22165
        "Я взял конфету и, немного повозившись одной рукой с фантиком, отправил её в рот."
        # DOCX 3.0: абзац 22166
        "Девятка развернул свою."
        # DOCX 3.0: абзац 22167
        ns_nines "Спасибо, Семён."
        # DOCX 3.0: абзац 22168
        "Я легонько толкнул его правым плечом."
        # DOCX 3.0: абзац 22169
        ns_semyon "Не за что."
        # DOCX 3.0: абзац 22169
        ns_semyon "Лучше готовься к завтрашним шахматам."
        # DOCX 3.0: абзац 22170
        ns_nines "Рассчитываешь выиграть?"
        # DOCX 3.0: абзац 22171
        ns_semyon "Как минимум попробую."
        # DOCX 3.0: абзац 22172
        "Он ответил таким же лёгким толчком."
        # DOCX 3.0: абзац 22173
        "Глянув на приёмник, я вспомнил странную мелкую деталь с сегодняшнего верстака."
        # DOCX 3.0: абзац 22174
        ns_semyon "Кстати, а та мелкая штуковина с цветными полосками — это конденсатор?"
        # DOCX 3.0: абзац 22175
        ns_nines "Резистор."
        # DOCX 3.0: абзац 22176
        ns_semyon "Точно?"
        # DOCX 3.0: абзац 22177
        ns_nines "Точно."
        # DOCX 3.0: абзац 22178
        ns_semyon "А выглядит совсем несерьёзно для штуки, которая ограничивает электрический ток."
        # DOCX 3.0: абзац 22179
        ns_nines "А как она должна выглядеть?"
        # DOCX 3.0: абзац 22180
        ns_semyon "Не знаю."
        # DOCX 3.0: абзац 22180
        ns_semyon "Хоть бы небольшой шлагбаум приделали."
        # DOCX 3.0: абзац 22181
        "Девятка рассмеялся."
        # DOCX 3.0: абзац 22182
        "Я свернул пустой фантик и сунул в карман."
    # DOCX 22184: Общая ветка
    # DOCX 22185: Пауза
    # DOCX 22186: SFX приближающиеся шаги по лесной тропинке
    # DOCX 3.0: абзац 22187
    "Со стороны лагеря донеслись негромкие голоса."
    # DOCX 3.0: абзац 22188
    "Я подхватил фонарик и направил луч на землю перед подходящими людьми."
    # DOCX 3.0: абзац 22189
    "Вскоре между соснами показалась сменная пара."
    # DOCX 3.0: абзац 22190
    ns_pioneer "Ребята, мы на смену."
    # DOCX 3.0: абзац 22190
    ns_pioneer "Как здесь?"
    # DOCX 3.0: абзац 22191
    "Девятка наклонился к прибору и в последний раз проверил экран."
    # DOCX 3.0: абзац 22192
    ns_nines "Ничего необычного."
    # DOCX 3.0: абзац 22192
    ns_nines "За всю вахту шёл только фоновый шум."
    # DOCX 3.0: абзац 22193
    ns_semyon "Зато корней на тропинке хватает."
    # DOCX 3.0: абзац 22193
    ns_semyon "Смотрите под ноги."
    # DOCX 3.0: абзац 22194
    ns_pioneer "Поняли."
    # DOCX 3.0: абзац 22194
    ns_pioneer "Дальше поворота не ходили?"
    # DOCX 3.0: абзац 22195
    ns_nines "Нет."
    # DOCX 3.0: абзац 22195
    ns_nines "Всё время были здесь."
    # DOCX 3.0: абзац 22196
    "Пока сменная пара устраивалась у пня, Девятка выключил аппаратуру."
    # DOCX 22197: SFX щелчок выключателя, прекращение шипения
    # DOCX 3.0: абзац 22198
    "Я посветил ему, пока он отцеплял кабель и укладывал «ВЭФ» обратно в брезентовую сумку."
    # DOCX 3.0: абзац 22199
    "Свой прибор Девятка убрал в чехол и застегнул молнию."
    # DOCX 3.0: абзац 22200
    "Встав с пня, он перекинул ремень сумки через плечо."
    # DOCX 3.0: абзац 22201
    "Я опустил луч пониже, чтобы не слепить сменщиков."
    # DOCX 3.0: абзац 22202
    ns_semyon "Ну что, пойдём?"
    # DOCX 3.0: абзац 22203
    ns_nines "Да."
    # DOCX 3.0: абзац 22204
    "Мы попрощались со сменной парой и пошли обратно по знакомой тропинке."
    # DOCX 22205: Пауза
    # DOCX 22206: BG лагерная аллея, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_night', 'ext_path_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22206: AMB стрекот сверчков, шелест листвы
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 22207
    "Выйдя на освещённую аллею, я погасил фонарик."
    # DOCX 3.0: абзац 22208
    "Девятка остановился у развилки, от которой одна дорожка уходила к техническому клубу."
    # DOCX 3.0: абзац 22209
    ns_nines "Мне ещё приёмник убрать надо."
    # DOCX 3.0: абзац 22209
    ns_nines "Не тащить же его в домик."
    # DOCX 3.0: абзац 22210
    "Я посмотрел на брезентовую сумку."
    # DOCX 3.0: абзац 22211
    ns_semyon "Помочь?"
    # DOCX 3.0: абзац 22212
    ns_nines "Нет, сам донесу."
    # DOCX 3.0: абзац 22212
    ns_nines "Иди домой, я скоро приду."
    # DOCX 3.0: абзац 22213
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 22213
    ns_semyon "Только не вздумай по дороге найти ещё какую-нибудь железку, которую надо срочно починить."
    # DOCX 3.0: абзац 22214
    ns_nines "Постараюсь."
    # DOCX 3.0: абзац 22215
    "Он улыбнулся и свернул к клубам."
    # DOCX 22216: HIDE 9S
    hide ns_d1_nines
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
    # DOCX 3.0: абзац 22217
    "Я пошёл по дорожке между домиками, на ходу нащупав в кармане ключ."
    # DOCX 3.0: абзац 22218
    "После дневной возни на крыше, прогулки у озера и ночного дежурства хотелось поскорее скинуть ботинки и вытянуть ноги на кровати."
    # DOCX 3.0: абзац 22219
    "На этот раз я возвращался в домик первым."
    # DOCX 22220: JUMP V6D4_NIGHT
    jump ns_lit_d4_nighta
