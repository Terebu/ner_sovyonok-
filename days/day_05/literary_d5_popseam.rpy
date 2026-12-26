# -*- coding: utf-8 -*-
label ns_lit_d5_popseam:
    $ save_name = "D5-POPSEAM · Выбор у шва: страница без отчёта"
    $ ns_v611_scene = "D5-POPSEAM"
    $ ns_d1_scene_name = "Выбор у шва: страница без отчёта"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 34717: BG дорожка за медпунктом, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_day', 'ext_aidpost_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_aidpost_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_aidpost_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 34717: AMB дневные звуки лагеря, отдалённый шум сосен
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 34717: MUSIC just_think, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('just_think', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 34718
    "Мы дошли до поворота, и Попола вдруг сбавила шаг."
    # DOCX 3.0: абзац 34718
    "Из-за сосен поднялся низкий протяжный гул."
    # DOCX 34719: AMB низкий гул за соснами
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 34720
    "Я остановился рядом."
    # DOCX 3.0: абзац 34720
    "Ветер шевелил верхушки, но этот звук тянулся слишком ровно — совсем не так, как шумит хвоя."
    # DOCX 34721: SHOW Попола, задумчивая
    show ns_ed_popola pioneer_idle_thoughtful as ns_d1_popola at ns_middle(.5)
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
    # DOCX 3.0: абзац 34722
    ns_semyon "Тоже слышишь?"
    # DOCX 3.0: абзац 34723
    ns_popola "Да."
    # DOCX 3.0: абзац 34723
    ns_popola "И кое-что вспомнила."
    # DOCX 3.0: абзац 34724
    "Я снова глянул в сторону леса."
    # DOCX 3.0: абзац 34725
    ns_semyon "О вчерашнем разговоре у Белой?"
    # DOCX 3.0: абзац 34726
    "Попола кивнула."
    # DOCX 3.0: абзац 34727
    ns_popola "О том, что мы тогда услышали."
    # DOCX 3.0: абзац 34728
    "Она крепче перехватила ремень парусиновой сумки."
    # DOCX 3.0: абзац 34729
    ns_popola "Помнишь те три слова?"
    # DOCX 3.0: абзац 34729
    ns_popola "Или имя… Я до сих пор не уверена, что правильно их разобрала."
    # DOCX 3.0: абзац 34730
    "В памяти сразу всплыл вчерашний вечер."
    # DOCX 3.0: абзац 34731
    ns_semyon "Помню."
    # DOCX 3.0: абзац 34731
    ns_semyon "А что с ними?"
    # DOCX 3.0: абзац 34732
    ns_popola "Я хотела их записать."
    # DOCX 3.0: абзац 34732
    ns_popola "Пока ещё помню, как именно они прозвучали."
    # DOCX 3.0: абзац 34733
    "Она опустила взгляд на сумку."
    # DOCX 3.0: абзац 34734
    ns_popola "Только утром сама же решила, что сегодня обойдусь без записей."
    # DOCX 3.0: абзац 34735
    ns_semyon "У тебя как раз чистый блокнот с собой."
    # DOCX 3.0: абзац 34736
    ns_popola "Да."
    # DOCX 3.0: абзац 34736
    ns_popola "И я собиралась оставить его чистым хотя бы до вечера."
    # DOCX 3.0: абзац 34737
    "Попола немного помедлила, но всё-таки сняла сумку с плеча."
    # DOCX 3.0: абзац 34737
    "Поставила её на землю, раскрыла и достала личный блокнот."
    # DOCX 3.0: абзац 34737
    "Книга и термос остались внутри."
    # DOCX 3.0: абзац 34737
    "Она открыла первую страницу."
    # DOCX 3.0: абзац 34738
    ns_popola "Но это ведь не рабочая запись."
    # DOCX 3.0: абзац 34739
    ns_semyon "Тогда из-за чего ты сомневаешься?"
    # DOCX 3.0: абзац 34740
    "Она провела пальцем по пустому листу."
    # DOCX 3.0: абзац 34741
    ns_popola "Потому что стоит мне что-то записать, как сразу включается привычка: разобрать, перепроверить, свести в выводы…"
    # DOCX 3.0: абзац 34742
    ns_semyon "И отнести начальству отчёт?"
    # DOCX 3.0: абзац 34743
    "Попола подняла на меня глаза."
    # DOCX 3.0: абзац 34744
    ns_popola "Вот именно."
    # DOCX 3.0: абзац 34745
    "Я прислонился плечом к ограде и не стал её торопить."
    # DOCX 3.0: абзац 34745
    "Попола вытащила из блокнота карандаш, положила его на раскрытую страницу и снова прислушалась к лесу."
    # DOCX 34746: AMB затихающий гул сосен
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 34747
    "На этот раз ветер стих быстро."
    # DOCX 3.0: абзац 34747
    "Попола опустила взгляд обратно на бумагу."
    # DOCX 3.0: абзац 34748
    ns_popola "Странно."
    # DOCX 3.0: абзац 34748
    ns_popola "Вчера я думала об этих словах совсем по-другому."
    # DOCX 3.0: абзац 34749
    ns_semyon "А сейчас?"
    # DOCX 3.0: абзац 34750
    ns_popola "Сейчас мне просто хочется сохранить то, что я помню."
    # DOCX 3.0: абзац 34750
    ns_popola "Не объяснять, не доказывать."
    # DOCX 3.0: абзац 34750
    ns_popola "Хотя бы пока."
    # DOCX 3.0: абзац 34751
    "Она положила блокнот на ровную верхнюю перекладину ограды и взяла карандаш левой рукой."
    # DOCX 3.0: абзац 34751
    "Я отступил в сторону, чтобы не стоять над душой."
    # DOCX 3.0: абзац 34751
    "Попола неторопливо вывела первую строку."
    # DOCX 3.0: абзац 34751
    "Остановилась, перечитала написанное и добавила вторую."
    # DOCX 3.0: абзац 34751
    "Перед последней задержалась дольше."
    # DOCX 3.0: абзац 34752
    ns_popola "Вот здесь я не до конца уверена."
    # DOCX 3.0: абзац 34753
    ns_semyon "Тогда так и пометь."
    # DOCX 3.0: абзац 34753
    ns_semyon "Необязательно делать вид, что мы всё разгадали."
    # DOCX 3.0: абзац 34754
    "Она кивнула и дописала третью строку."
    # DOCX 3.0: абзац 34754
    "Отложив карандаш, Попола ещё какое-то время молча смотрела на страницу."
    # DOCX 3.0: абзац 34755
    ns_popola "Готово."
    # DOCX 3.0: абзац 34756
    "Я шагнул ближе."
    # DOCX 3.0: абзац 34757
    ns_semyon "Ну что, яснее стало?"
    # DOCX 3.0: абзац 34758
    "Попола покачала головой."
    # DOCX 3.0: абзац 34759
    ns_popola "Нет."
    # DOCX 3.0: абзац 34759
    ns_popola "Зато я хотя бы не боюсь это забыть."
    # DOCX 3.0: абзац 34760
    "Она осторожно провела пальцем по чистому краю листа, не задевая грифель."
    # DOCX 3.0: абзац 34761
    ns_popola "Только я не знаю, что делать с этой страницей дальше."
    # DOCX 3.0: абзац 34762
    "Я посмотрел на блокнот."
    # DOCX 3.0: абзац 34762
    "Вчерашний разговор у Белой никуда не делся от того, что мы пару часов спокойно посидели у озера и в саду."
    # DOCX 3.0: абзац 34762
    "Но и превращать каждую передышку в очередную главу расследования мне совсем не хотелось."
    # DOCX 3.0: абзац 34762
    "Попола подняла на меня взгляд."
    # DOCX 3.0: абзац 34763
    ns_popola "Как думаешь, Семён?"
    window hide
    menu:
        "Оставить страницу в блокноте":
            # DOCX 3.0: абзац 34765
            ns_semyon "Оставляем страницу у нас."
            # DOCX 3.0: абзац 34765
            ns_semyon "Это твой блокнот, не тащи его в отчёты."
            # DOCX 3.0: абзац 34765
            ns_semyon "Завтра спокойно проверим вдвоём."
            # DOCX 3.0: абзац 34766
            "Попола посмотрела на раскрытую страницу."
            # DOCX 3.0: абзац 34767
            ns_popola "Значит, пока никому не показывать?"
            # DOCX 3.0: абзац 34768
            ns_semyon "Пока нет."
            # DOCX 3.0: абзац 34768
            ns_semyon "Сама решишь, когда захочешь."
            # DOCX 3.0: абзац 34769
            "Она ещё раз пробежала глазами строчки."
            # DOCX 3.0: абзац 34770
            ns_popola "А если завтра мы ничего нового так и не поймём?"
            # DOCX 3.0: абзац 34771
            ns_semyon "Значит, не поймём."
            # DOCX 3.0: абзац 34771
            ns_semyon "Мир от этого не рухнет."
            # DOCX 3.0: абзац 34772
            "Попола улыбнулась."
            # DOCX 3.0: абзац 34773
            ns_popola "Удивительно, как спокойно ты к этому относишься."
            # DOCX 3.0: абзац 34774
            ns_semyon "У меня богатый опыт в непонимании происходящего."
            # DOCX 3.0: абзац 34775
            "Она рассмеялась и покачала головой."
            # DOCX 3.0: абзац 34776
            ns_popola "Ладно."
            # DOCX 3.0: абзац 34776
            ns_popola "Тогда завтра посмотрим вместе."
            # DOCX 3.0: абзац 34777
            "Она закрыла блокнот, вложила карандаш между страницами и накрыла обложку ладонью."
            # DOCX 3.0: абзац 34778
            ns_popola "Знаешь, мне нравится, что эту запись можно оставить просто для себя."
            # DOCX 3.0: абзац 34779
            ns_semyon "Вот и оставь."
            # DOCX 3.0: абзац 34780
            "Она убрала блокнот обратно в сумку, к книге и термосу."
            # DOCX 3.0: абзац 34781
            ns_popola "Спасибо, Семён."
            # DOCX 3.0: абзац 34782
            "Я пожал плечами."
            # DOCX 3.0: абзац 34783
            ns_semyon "Да за что?"
            # DOCX 3.0: абзац 34784
            ns_popola "За то, что не стал уговаривать меня поступить «правильно»."
            # DOCX 3.0: абзац 34785
            ns_semyon "А кто вообще сказал, как тут правильно?"
            # DOCX 3.0: абзац 34786
            "Она на миг задумалась."
            # DOCX 3.0: абзац 34787
            ns_popola "Никто."
            # DOCX 3.0: абзац 34788
            "На этот раз её улыбка стала заметно увереннее."
            # DOCX 34789: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 34789: SET v6_pop_seam = "keep_notebook"
            $ ns_edition_flags['v6_pop_seam'] = "keep_notebook"
        "Передать копию Девятке и Белой":
            # DOCX 3.0: абзац 34791
            ns_semyon "Давай отдадим копию Девятке и Белой."
            # DOCX 3.0: абзац 34791
            ns_semyon "Ради лагеря."
            # DOCX 3.0: абзац 34791
            ns_semyon "А сам блокнот оставь себе."
            # DOCX 3.0: абзац 34792
            "Попола взглянула на страницу."
            # DOCX 3.0: абзац 34793
            ns_popola "Только копию?"
            # DOCX 3.0: абзац 34794
            ns_semyon "Да."
            # DOCX 3.0: абзац 34794
            ns_semyon "Оригинал твой."
            # DOCX 3.0: абзац 34794
            ns_semyon "Незачем сдавать в архив личные записи."
            # DOCX 3.0: абзац 34795
            "Она немного подумала."
            # DOCX 3.0: абзац 34796
            ns_popola "Девятка, пожалуй, сможет сверить их с тем, что уже собрано."
            # DOCX 3.0: абзац 34796
            ns_popola "Да и Белой стоит знать, что мы вспомнили."
            # DOCX 3.0: абзац 34797
            ns_semyon "Тогда после ужина передадим им лист."
            # DOCX 3.0: абзац 34797
            ns_semyon "Пусть разбираются."
            # DOCX 3.0: абзац 34798
            ns_popola "А если потребуют сам блокнот?"
            # DOCX 3.0: абзац 34799
            ns_semyon "Скажешь, что это твоя личная тетрадь."
            # DOCX 3.0: абзац 34799
            ns_semyon "Всё нужное они получат на отдельном листе."
            # DOCX 3.0: абзац 34800
            "Она посмотрела на меня и кивнула."
            # DOCX 3.0: абзац 34801
            ns_popola "Хорошо."
            # DOCX 3.0: абзац 34801
            ns_popola "Согласна."
            # DOCX 3.0: абзац 34802
            "Она перевернула страницу на чистый разворот."
            # DOCX 3.0: абзац 34803
            ns_popola "Тогда перепишу прямо сейчас, чтобы вечером ничего не напутать."
            # DOCX 3.0: абзац 34804
            "Попола взяла карандаш левой рукой и аккуратно перенесла первую строку."
            # DOCX 3.0: абзац 34804
            "Сверилась с оригиналом и вывела вторую."
            # DOCX 3.0: абзац 34804
            "Третью она переписывала особенно тщательно, несколько раз сверяя каждую букву."
            # DOCX 3.0: абзац 34804
            "Закончив, она отложила карандаш рядом с блокнотом."
            # DOCX 3.0: абзац 34805
            ns_popola "Кажется, всё точно."
            # DOCX 3.0: абзац 34806
            ns_semyon "Проверишь ещё раз?"
            # DOCX 3.0: абзац 34807
            "Она внимательно пробежала глазами оба листа."
            # DOCX 3.0: абзац 34808
            ns_popola "Проверила."
            # DOCX 3.0: абзац 34808
            ns_popola "Ничего не упустила."
            # DOCX 3.0: абзац 34809
            "Попола осторожно вырвала страницу с копией, стараясь не надорвать соседние."
            # DOCX 3.0: абзац 34809
            "Сложила лист пополам, потом ещё раз."
            # DOCX 3.0: абзац 34810
            ns_popola "После ужина передадим это Девятке и Белой."
            # DOCX 3.0: абзац 34811
            "Она открыла внешний карман сумки и спрятала сложенный листок отдельно от остальных вещей."
            # DOCX 3.0: абзац 34811
            "Оригинал остался в блокноте."
            # DOCX 3.0: абзац 34811
            "Попола закрыла его, вложила карандаш внутрь и убрала в сумку."
            # DOCX 3.0: абзац 34812
            ns_popola "Вот теперь можно считать, что мы обо всём договорились."
            # DOCX 3.0: абзац 34813
            ns_semyon "Главное, чтобы сегодняшний день окончательно не превратился в рабочую смену."
            # DOCX 3.0: абзац 34814
            "Попола посмотрела на меня."
            # DOCX 3.0: абзац 34815
            ns_popola "Не превратится."
            # DOCX 3.0: абзац 34815
            ns_popola "До ужина больше никаких записей."
            # DOCX 3.0: абзац 34816
            ns_semyon "Вот это уже дело."
            # DOCX 3.0: абзац 34817
            "Она улыбнулась."
            # DOCX 34818: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 34818: SET v6_pop_seam = "share_copy"
            $ ns_edition_flags['v6_pop_seam'] = "share_copy"
        "Предложить сжечь страницу":
            # DOCX 3.0: абзац 34820
            "Я посмотрел на три строки в раскрытом блокноте."
            # DOCX 3.0: абзац 34821
            ns_semyon "Может, вообще вырвать и сжечь страницу?"
            # DOCX 3.0: абзац 34821
            ns_semyon "Хватит отдавать шву ещё и твои мысли."
            # DOCX 3.0: абзац 34822
            "Попола ответила не сразу."
            # DOCX 3.0: абзац 34822
            "Она опустила взгляд на бумагу и медленно провела пальцем по краю листа."
            # DOCX 3.0: абзац 34823
            ns_popola "Думаешь, так будет лучше?"
            # DOCX 3.0: абзац 34824
            ns_semyon "Не знаю."
            # DOCX 3.0: абзац 34824
            ns_semyon "Но если эта запись тебе самой в тягость, никто не заставляет её хранить."
            # DOCX 3.0: абзац 34825
            "Она подняла на меня глаза."
            # DOCX 3.0: абзац 34826
            ns_popola "А если пригодится?"
            # DOCX 3.0: абзац 34827
            ns_semyon "Тогда решать тебе."
            # DOCX 3.0: абзац 34827
            ns_semyon "Это твои воспоминания."
            # DOCX 3.0: абзац 34828
            "Попола задумалась."
            # DOCX 3.0: абзац 34828
            "Ветер снова прошёлся по соснам, но на этот раз она даже не повела головой в сторону леса."
            # DOCX 3.0: абзац 34829
            ns_popola "Я слишком часто записываю всё подряд просто из страха потерять данные."
            # DOCX 3.0: абзац 34830
            "Она взглянула на исписанный лист."
            # DOCX 3.0: абзац 34831
            ns_popola "А потом возвращаюсь к этим строчкам снова и снова, хотя ничего нового в них уже нет."
            # DOCX 3.0: абзац 34832
            ns_semyon "Значит, не хочешь оставлять?"
            # DOCX 3.0: абзац 34833
            "Попола немного помедлила."
            # DOCX 3.0: абзац 34834
            ns_popola "Нет."
            # DOCX 3.0: абзац 34834
            ns_popola "Не хочу."
            # DOCX 3.0: абзац 34835
            "Она взялась левой рукой за верхний угол страницы, придерживая переплёт правой."
            # DOCX 3.0: абзац 34835
            "Бумага негромко затрещала."
            # DOCX 34836: SFX шелест разрываемой бумаги
            # DOCX 3.0: абзац 34837
            "Попола ровно отделила лист от корешка."
            # DOCX 3.0: абзац 34837
            "На мгновение задержала его в пальцах, глядя на три строчки."
            # DOCX 3.0: абзац 34838
            ns_popola "Странно."
            # DOCX 3.0: абзац 34838
            ns_popola "Я думала, будет тяжелее."
            # DOCX 3.0: абзац 34839
            ns_semyon "Передумала?"
            # DOCX 3.0: абзац 34840
            "Она покачала головой."
            # DOCX 3.0: абзац 34841
            ns_popola "Нет."
            # DOCX 3.0: абзац 34842
            "Попола аккуратно сложила страницу и сунула её в отдельный карман сумки."
            # DOCX 3.0: абзац 34843
            ns_semyon "Пока придержишь?"
            # DOCX 3.0: абзац 34844
            ns_popola "До общего костра."
            # DOCX 3.0: абзац 34844
            ns_popola "Там и сожгу."
            # DOCX 3.0: абзац 34845
            "Она захлопнула блокнот и убрала его вместе с карандашом обратно в сумку."
            # DOCX 3.0: абзац 34846
            ns_semyon "Хорошо."
            # DOCX 3.0: абзац 34847
            "Попола посмотрела в сторону леса."
            # DOCX 3.0: абзац 34848
            ns_popola "Я ведь всё равно помню, что услышала."
            # DOCX 3.0: абзац 34849
            ns_semyon "Значит, бумага тут ничего не решает."
            # DOCX 3.0: абзац 34850
            "Она кивнула."
            # DOCX 3.0: абзац 34851
            ns_popola "Похоже на то."
            # DOCX 3.0: абзац 34852
            "На этот раз в её голосе не осталось прежней нерешительности."
            # DOCX 34853: SET v6_pop_seam = "burn_page"
            $ ns_edition_flags['v6_pop_seam'] = "burn_page"
    window auto
    # DOCX 3.0: абзац 34855
    "Попола застегнула сумку и снова перекинула ремень через плечо."
    # DOCX 3.0: абзац 34855
    "Я отступил от ограды, освобождая дорожку."
    # DOCX 34856: AMB обычный дневной шум лагеря
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 34857
    "Низкий гул из-за леса постепенно растворился в обычном шелесте хвои."
    # DOCX 3.0: абзац 34857
    "Со стороны площади снова долетели голоса пионеров."
    # DOCX 3.0: абзац 34857
    "Попола глянула туда, потом перевела взгляд на медпункт."
    # DOCX 3.0: абзац 34858
    ns_popola "Ну что, теперь действительно пора возвращаться."
    # DOCX 3.0: абзац 34859
    ns_semyon "А то Девола решит, что мы заблудились в трёх соснах."
    # DOCX 3.0: абзац 34860
    "Попола улыбнулась."
    # DOCX 3.0: абзац 34861
    ns_popola "Сосен там было куда больше."
    # DOCX 3.0: абзац 34862
    ns_semyon "Тем более."
    # DOCX 3.0: абзац 34862
    ns_semyon "Солидное оправдание."
    # DOCX 3.0: абзац 34863
    "Она рассмеялась и пошла по дорожке к зданию."
    # DOCX 3.0: абзац 34863
    "Я шагал рядом."
    # DOCX 34864: BG медпункт, снаружи, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_day', 'ext_aidpost_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_aidpost_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_aidpost_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 34864: AMB дневные звуки лагеря
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 34865
    "Мы вышли к знакомому крыльцу."
    # DOCX 3.0: абзац 34865
    "Попола остановилась у ступенек и поправила ремень сумки."
    # DOCX 3.0: абзац 34866
    ns_popola "Спасибо, что выслушал меня, Семён."
    # DOCX 3.0: абзац 34867
    ns_semyon "Да не за что."
    # DOCX 3.0: абзац 34868
    "Она посмотрела на открытую дверь медпункта."
    # DOCX 3.0: абзац 34869
    ns_popola "И всё-таки день хорошо сложился."
    # DOCX 3.0: абзац 34870
    "Я вспомнил озеро, прогретые доски причала и старый плед под соснами."
    # DOCX 3.0: абзац 34871
    ns_semyon "Согласен."
    # DOCX 3.0: абзац 34871
    ns_semyon "Для дня без расписания мы успели прилично."
    # DOCX 3.0: абзац 34872
    "Попола улыбнулась."
    # DOCX 3.0: абзац 34873
    ns_popola "Тогда увидимся вечером?"
    # DOCX 3.0: абзац 34874
    ns_semyon "На крыльце."
    # DOCX 3.0: абзац 34874
    ns_semyon "Я помню."
    # DOCX 3.0: абзац 34875
    "Она кивнула, но на ступеньки так и не шагнула."
    # DOCX 3.0: абзац 34875
    "Снизу тихо звякнула гитарная струна."
    # DOCX 34876: SFX один гитарный аккорд
    # DOCX 3.0: абзац 34877
    "Мы замерли перед крыльцом."
    # DOCX 34878: JUMP V6D5_POP_CROSS
    jump ns_lit_d5_popcross
