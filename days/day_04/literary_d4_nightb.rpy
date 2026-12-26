# -*- coding: utf-8 -*-
label ns_lit_d4_nightb:
    $ save_name = "D4-NIGHTB · Новый сигнал на старой частоте"
    $ ns_v611_scene = "D4-NIGHTB"
    $ ns_d1_scene_name = "Новый сигнал на старой частоте"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 25923
    "Я уже собирался нажать на выключатель, когда в дверь негромко постучали."
    # DOCX 25924: SFX sfx_knock_door7_polite
    # DOCX 3.0: абзац 25925
    "Я отдёрнул руку от лампы и прислушался."
    # DOCX 3.0: абзац 25925
    "Стук повторился — всё такой же осторожный, но уже настойчивее."
    # DOCX 3.0: абзац 25926
    ns_semyon "Сейчас, иду."
    # DOCX 3.0: абзац 25927
    "Я поднялся с кровати и босиком дошёл по прохладным половицам до двери."
    # DOCX 3.0: абзац 25927
    "Кого ещё могло принести в такой час?"
    # DOCX 3.0: абзац 25927
    "Я провернул замок, потянул створку на себя и увидел на крыльце Девятку."
    # DOCX 3.0: абзац 25927
    "В руках он держал знакомый поцарапанный прибор; экран светился, а на бледное лицо соседа падал жёлтый свет из комнаты."
    # DOCX 25928: MUSIC just_think
    $ ns_play_music('just_think', loop=True, restart=False, fadein=2.0)
    # DOCX 25928: SHOW 9S
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(.5)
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
    # DOCX 3.0: абзац 25929
    ns_semyon "Девятка?"
    # DOCX 3.0: абзац 25929
    ns_semyon "А чего стучишь?"
    # DOCX 3.0: абзац 25929
    ns_semyon "Это вообще-то и твой домик тоже."
    # DOCX 3.0: абзац 25930
    ns_nines "Извини."
    # DOCX 3.0: абзац 25930
    ns_nines "Подумал, что ты уже лёг и спишь."
    # DOCX 3.0: абзац 25931
    "Он быстро оглянулся на соседние домики и понизил голос."
    # DOCX 3.0: абзац 25932
    ns_nines "Можно я тебе кое-что покажу?"
    # DOCX 3.0: абзац 25933
    "Я перевёл взгляд на светящийся экран."
    # DOCX 3.0: абзац 25934
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 25934
    ns_semyon "Заходи, не стой на пороге."
    # DOCX 3.0: абзац 25935
    "Я отступил в сторону, освобождая проход."
    # DOCX 3.0: абзац 25935
    "Девятка шагнул внутрь, аккуратно прикрыл дверь и прошёл к тумбочке."
    # DOCX 3.0: абзац 25935
    "Заметив лежавший у лампы ключ, он подождал, пока я сдвину его к краю, и только тогда поставил прибор на освободившееся место."
    # DOCX 3.0: абзац 25936
    ns_nines "Смотри."
    # DOCX 3.0: абзац 25937
    "Он повернул корпус экраном так, чтобы нам обоим было хорошо видно показания."
    # DOCX 3.0: абзац 25937
    "Я подошёл поближе."
    # DOCX 3.0: абзац 25937
    "В верхней части дисплея вспыхнул маленький зелёный маркер."
    # DOCX 25938: SFX короткий электронный импульс
    # DOCX 3.0: абзац 25939
    "Через несколько секунд он мигнул снова."
    # DOCX 3.0: абзац 25940
    ns_nines "Каждые четыре секунды."
    # DOCX 3.0: абзац 25940
    ns_nines "Интервал держится мёртво, без малейшего сбоя."
    # DOCX 3.0: абзац 25941
    ns_semyon "Давно это началось?"
    # DOCX 3.0: абзац 25942
    ns_nines "Заметил минут двадцать назад."
    # DOCX 3.0: абзац 25942
    ns_nines "Сначала решил, что приёмник снова ловит обычные фоновые помехи."
    # DOCX 3.0: абзац 25943
    "Он ткнул пальцем в экран."
    # DOCX 3.0: абзац 25944
    ns_nines "Но раньше сигнал всё время плавал: куски данных терялись, фрагменты повторялись вразнобой."
    # DOCX 3.0: абзац 25944
    ns_nines "А сейчас…"
    # DOCX 3.0: абзац 25945
    "Зелёный маркер снова вспыхнул."
    # DOCX 25946: SFX короткий электронный импульс
    # DOCX 25946: ЭКРАН: «Человек. Подожди.»
    show expression Text("Человек. Подожди.", style="nier_ui_text", color="#eee7d3", size=ns_scale(30), text_align=.5, xmaximum=int(config.screen_width * .70), outlines=[(2, "#25271f", 0, 0)]) as ns_lit_caption at Transform(xalign=.5, yalign=.35) zorder 110
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 25947
    "Я наклонился ниже над прибором."
    # DOCX 3.0: абзац 25947
    "Перечитал строку пару раз, хотя состояла она всего из двух слов."
    # DOCX 3.0: абзац 25948
    ns_semyon "Это же почти один в один то, что я слышал вчера в городе."
    # DOCX 3.0: абзац 25949
    ns_nines "Да."
    # DOCX 3.0: абзац 25949
    ns_nines "Поэтому я сразу и пришёл к тебе."
    # DOCX 3.0: абзац 25950
    "Девятка нажал боковую клавишу на корпусе."
    # DOCX 3.0: абзац 25950
    "Под текстом выплыла длинная строка координат; при следующей вспышке зелёного маркера строка мигнула и обновилась, но сами цифры не сдвинулись ни на знак."
    # DOCX 3.0: абзац 25951
    ns_nines "Узнаёшь место?"
    # DOCX 3.0: абзац 25952
    ns_semyon "По голым координатам?"
    # DOCX 3.0: абзац 25952
    ns_semyon "Я не навигатор."
    # DOCX 3.0: абзац 25953
    ns_nines "Ах, да."
    # DOCX 3.0: абзац 25953
    ns_nines "Извини."
    # DOCX 3.0: абзац 25954
    "Он переключил режим отображения."
    # DOCX 3.0: абзац 25954
    "На схематичной карте лагеря зелёная точка легла ровно на изгиб тропинки."
    # DOCX 3.0: абзац 25955
    ns_nines "Лесной поворот."
    # DOCX 3.0: абзац 25955
    ns_nines "Именно его мы сегодня отметили на карте."
    # DOCX 3.0: абзац 25956
    "Я выпрямился и посмотрел в тёмное окно."
    # DOCX 3.0: абзац 25956
    "За стеклом стеной стояли сосны, а в соседних домиках почти везде уже погас свет."
    # DOCX 3.0: абзац 25957
    ns_semyon "Белая об этом знает?"
    # DOCX 3.0: абзац 25958
    ns_nines "Пока нет."
    # DOCX 3.0: абзац 25958
    ns_nines "Я дождался нескольких повторов, убедился, что это не случайный всплеск, и сразу пошёл к тебе."
    # DOCX 3.0: абзац 25958
    ns_nines "Не хотелось поднимать на ноги весь лагерь среди ночи, пока сам не пойму, с чем имею дело."
    # DOCX 3.0: абзац 25959
    "Он убавил громкость прибора."
    # DOCX 3.0: абзац 25959
    "Следующий импульс отозвался совсем тихим писком."
    # DOCX 3.0: абзац 25960
    ns_semyon "Выходит, кто-то меня зовёт?"
    # DOCX 3.0: абзац 25961
    "Девятка на мгновение задумался."
    # DOCX 3.0: абзац 25962
    ns_nines "Возможно."
    # DOCX 3.0: абзац 25962
    ns_nines "В распознанной части пакета зашит запрос на отклик."
    # DOCX 3.0: абзац 25962
    ns_nines "Передача крутится по кругу, но ответа пока не получила."
    # DOCX 3.0: абзац 25963
    ns_semyon "А если ответить?"
    # DOCX 3.0: абзац 25964
    ns_nines "Я бы пока не рисковал."
    # DOCX 3.0: абзац 25965
    "Он снова посмотрел на экран."
    # DOCX 3.0: абзац 25966
    ns_nines "В самом тексте нет признаков агрессии или атаки."
    # DOCX 3.0: абзац 25966
    ns_nines "Но это ещё не значит, что отправитель настроен дружелюбно."
    # DOCX 3.0: абзац 25967
    ns_semyon "Или вообще понимает, кому именно отправляет это сообщение."
    # DOCX 3.0: абзац 25968
    ns_nines "Именно."
    # DOCX 3.0: абзац 25969
    "Я опустился на край кровати, устроив перевязанное левое предплечье на колене."
    # DOCX 3.0: абзац 25969
    "Девятка развернул прибор ко мне поудобнее."
    # DOCX 3.0: абзац 25970
    ns_semyon "А почему он повторяется без конца?"
    # DOCX 3.0: абзац 25970
    ns_semyon "Даже координаты не меняются."
    # DOCX 3.0: абзац 25971
    ns_nines "У меня пока две рабочие версии."
    # DOCX 3.0: абзац 25972
    "Он дождался очередного обновления строки."
    # DOCX 3.0: абзац 25973
    ns_nines "Первая — где-то поблизости уцелел старый узел связи."
    # DOCX 3.0: абзац 25973
    ns_nines "Он не получает ожидаемого подтверждения и потому методично шлёт последний запрос снова и снова."
    # DOCX 3.0: абзац 25974
    ns_semyon "То есть на том конце может вообще никого не быть?"
    # DOCX 3.0: абзац 25975
    ns_nines "Да."
    # DOCX 3.0: абзац 25975
    ns_nines "Просто автономная система, которая отрабатывает цикл."
    # DOCX 3.0: абзац 25976
    "Я снова глянул на зелёные буквы на экране."
    # DOCX 3.0: абзац 25977
    ns_semyon "А вторая версия?"
    # DOCX 3.0: абзац 25978
    "Девятка вернул на экран строку с координатами."
    # DOCX 3.0: абзац 25979
    ns_nines "Возможно, важен не только сам запрос, но и точка, к которой он привязан."
    # DOCX 3.0: абзац 25979
    ns_nines "Если источник находится по ту сторону границы, он может пытаться удержать связь с нашим миром именно через это место."
    # DOCX 3.0: абзац 25980
    ns_semyon "И для этого ему нужен человек?"
    # DOCX 3.0: абзац 25981
    ns_nines "Судя по тексту, он запрашивает именно человеческий отклик."
    # DOCX 3.0: абзац 25981
    ns_nines "Зачем — пока не ясно."
    # DOCX 3.0: абзац 25982
    "Девятка убрал руку от корпуса."
    # DOCX 3.0: абзац 25983
    ns_nines "Обе версии объясняют стабильный повтор."
    # DOCX 3.0: абзац 25983
    ns_nines "Но данных слишком мало, чтобы уверенно подтвердить или отбросить хотя бы одну из них."
    # DOCX 25984: SFX тихий электронный импульс
    # DOCX 3.0: абзац 25985
    "Зелёный маркер снова вспыхнул."
    # DOCX 3.0: абзац 25985
    "На дисплее выскочили те же два слова и те же координаты."
    # DOCX 3.0: абзац 25985
    "Девятка повернулся ко мне."
    # DOCX 3.0: абзац 25986
    ns_nines "А ты сам что об этом думаешь, Семён?"
    jump ns_lit_d4_nightc
