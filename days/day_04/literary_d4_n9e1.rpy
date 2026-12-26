# -*- coding: utf-8 -*-
label ns_lit_d4_n9e1:
    $ save_name = "D4-N9E1 · Не только про прибор"
    $ ns_v611_scene = "D4-N9E1"
    $ ns_d1_scene_name = "Не только про прибор"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 21750: BG берег озера, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_beach_sunset', 'ext_beach_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_beach_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_beach_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21750: AMB тихий плеск воды, шелест камыша, пение птиц
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 21750: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 21751
    "Пока мы спускались к воде, солнце успело ощутимо опуститься к верхушкам деревьев на дальнем берегу."
    # DOCX 3.0: абзац 21752
    "Девятка шёл рядом, время от времени перекладывая чехол с прибором из одной руки в другую."
    # DOCX 21753: SFX отдалённый сигнал горна к ужину
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.25
    # DOCX 3.0: абзац 21754
    "Я остановился и оглянулся в сторону лагеря."
    # DOCX 3.0: абзац 21755
    ns_semyon "Уже?"
    # DOCX 3.0: абзац 21756
    ns_nines "Похоже, мы немного засиделись за работой."
    # DOCX 3.0: абзац 21757
    "Недалеко от самой кромки воды лежал старый поваленный сосновый ствол."
    # DOCX 3.0: абзац 21757
    "Песок вокруг него оставался сухим и тёплым, а ветви соседних деревьев хорошо прикрывали это место от вечернего ветра."
    # DOCX 3.0: абзац 21758
    "Я кивнул на ствол."
    # DOCX 3.0: абзац 21759
    ns_semyon "Давай немного посидим, а потом пойдём."
    # DOCX 3.0: абзац 21759
    ns_semyon "После сегодняшнего лазания хочется хоть на пару минут вытянуть ноги."
    # DOCX 3.0: абзац 21760
    ns_nines "Давай."
    # DOCX 3.0: абзац 21760
    ns_nines "До конца ужина ещё успеем."
    # DOCX 3.0: абзац 21761
    "Мы подошли к дереву."
    # DOCX 3.0: абзац 21762
    "Я смахнул с коры несколько сухих листьев правой ладонью и уселся."
    # DOCX 3.0: абзац 21762
    "Девятка пристроился рядом, опустив чехол с прибором на песок возле своих ног."
    # DOCX 21763: SHOW 9S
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
    # DOCX 3.0: абзац 21764
    "Несколько мгновений я следил за невысокими волнами, лениво набегавшими на берег."
    # DOCX 3.0: абзац 21765
    "Сбоку прошуршала молния."
    # DOCX 3.0: абзац 21766
    "Я повернул голову."
    # DOCX 3.0: абзац 21767
    "Девятка вытащил прибор, включил экран и пристроил устройство на стволе между нами."
    # DOCX 3.0: абзац 21767
    "Следом достал из кармана шорт блокнот с карандашом."
    # DOCX 3.0: абзац 21768
    ns_nines "Кстати, если завтра повторить замеры примерно в то же время, выйдет сравнить, как гуляет сигнал."
    # DOCX 3.0: абзац 21769
    "Он раскрыл блокнот на чистом листе и провёл две линии, сходившиеся у подписи «поворот»."
    # DOCX 3.0: абзац 21770
    ns_nines "Здесь направление на лесной поворот, а здесь…"
    # DOCX 3.0: абзац 21771
    "Карандаш замер над бумагой."
    # DOCX 3.0: абзац 21772
    "Девятка глянул на прибор, потом на меня."
    # DOCX 3.0: абзац 21773
    ns_nines "Опять я за своё."
    # DOCX 3.0: абзац 21774
    ns_semyon "Что такое?"
    # DOCX 3.0: абзац 21775
    "Он захлопнул блокнот, сунул его с карандашом обратно в карман и погасил экран прибора."
    # DOCX 3.0: абзац 21775
    "После этого перевернул устройство экраном вниз и уложил на раскрытый чехол."
    # DOCX 3.0: абзац 21776
    ns_nines "Просто поймал себя на том, что вечно лезу что-нибудь измерять или разбирать цифры, когда не знаю, о чём говорить."
    # DOCX 3.0: абзац 21777
    ns_semyon "Между прочим, ты продержался почти две минуты."
    # DOCX 3.0: абзац 21778
    ns_nines "Всего?"
    # DOCX 3.0: абзац 21779
    ns_semyon "Могу округлить в твою пользу."
    # DOCX 3.0: абзац 21780
    "Он рассмеялся."
    # DOCX 3.0: абзац 21781
    ns_nines "Спасибо."
    # DOCX 3.0: абзац 21782
    ns_semyon "Да не переживай."
    # DOCX 3.0: абзац 21782
    ns_semyon "Мне самому интересно, что ты там раскопал."
    # DOCX 3.0: абзац 21783
    "Я сделал короткую паузу."
    # DOCX 3.0: абзац 21784
    ns_semyon "Просто сегодня я как-то иначе на всё это смотрю."
    # DOCX 3.0: абзац 21785
    "Девятка нагнулся, подобрал с песка гладкий камешек и начал перекатывать его между пальцами."
    # DOCX 3.0: абзац 21786
    ns_nines "Знаешь, я вообще не думал, что ты полезешь со мной на крышу."
    # DOCX 3.0: абзац 21787
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 21788
    ns_nines "Мог спокойно остаться в мастерской."
    # DOCX 3.0: абзац 21788
    ns_nines "Я бы потом слез и показал тебе результаты."
    # DOCX 3.0: абзац 21789
    ns_semyon "Мог."
    # DOCX 3.0: абзац 21790
    "Он провёл большим пальцем по гладкой грани камня."
    # DOCX 3.0: абзац 21791
    ns_nines "Особенно после того, что было вчера."
    # DOCX 3.0: абзац 21791
    ns_nines "А я снова потащил тебя искать такой же сигнал."
    # DOCX 3.0: абзац 21792
    "На крыше Девятка так громко обрадовался второму отклику, что я даже глянул вниз, к клубам: не услышал ли кто."
    # DOCX 3.0: абзац 21792
    "Никто головы не поднял."
    # DOCX 3.0: абзац 21792
    "Это только для нас двоих было событием."
    # DOCX 3.0: абзац 21793
    ns_semyon "А ты помнишь, как сегодня обрадовался, когда мы поймали сигнал?"
    # DOCX 3.0: абзац 21794
    "Он удивлённо глянул на меня."
    # DOCX 3.0: абзац 21795
    ns_nines "Ну да."
    # DOCX 3.0: абзац 21795
    ns_nines "Вышло принимать его прямо из лагеря."
    # DOCX 3.0: абзац 21796
    ns_semyon "Вот именно."
    # DOCX 3.0: абзац 21796
    ns_semyon "Ты так радовался, что больше не придётся таскаться к лесному повороту ради каждого замера."
    # DOCX 3.0: абзац 21797
    "Девятка перестал вертеть камешек."
    # DOCX 3.0: абзац 21798
    ns_semyon "И мне в тот момент стало гораздо спокойнее."
    # DOCX 3.0: абзац 21799
    ns_nines "Из-за того, что нашли сигнал?"
    # DOCX 3.0: абзац 21800
    ns_semyon "Из-за тебя."
    # DOCX 3.0: абзац 21801
    "Он поднял голову."
    # DOCX 3.0: абзац 21802
    ns_semyon "Вчера меня пугало, что я понятия не имею, чего ждать."
    # DOCX 3.0: абзац 21802
    ns_semyon "От того места, от всего вокруг… Да и от вас, если честно."
    # DOCX 3.0: абзац 21803
    "Я опустил глаза на забинтованное запястье."
    # DOCX 3.0: абзац 21804
    ns_semyon "А сегодня я сидел рядом с тобой на крыше, слушал, как шипит старый приёмник, и чётко понимал, зачем мы вообще туда забрались."
    # DOCX 3.0: абзац 21805
    "Я повернулся к Девятке."
    # DOCX 3.0: абзац 21806
    ns_semyon "Ты хотел найти способ разобраться со всем этим, не подставляя остальных под лишний риск."
    # DOCX 3.0: абзац 21806
    ns_semyon "И когда вышло, даже не пытался прятать, как тебе приятно."
    # DOCX 3.0: абзац 21807
    "Он снова опустил взгляд на камешек."
    # DOCX 3.0: абзац 21808
    ns_semyon "Вот поэтому я тебе и доверяю."
    # DOCX 3.0: абзац 21808
    ns_semyon "Не потому, что ты способен объяснить любую непонятную штуку."
    if ns_edition_flags.get('v6_closeness', 0) >= 1:
        # DOCX 3.0: абзац 21810
        "Я вытянул ноги вперёд и задел его кед носком."
        # DOCX 3.0: абзац 21810
        "Девятка не отпрянул — только легонько толкнул мой ботинок в ответ."
        # DOCX 3.0: абзац 21811
        ns_semyon "Кстати, не кажется, что сегодня нам как-то проще разговаривать?"
        # DOCX 3.0: абзац 21812
        "Девятка повернулся ко мне."
        # DOCX 3.0: абзац 21813
        ns_nines "Проще?"
        # DOCX 3.0: абзац 21814
        ns_semyon "Ну да."
        # DOCX 3.0: абзац 21814
        ns_semyon "Даже когда не знаешь, что сказать, необязательно срочно выдумывать новую тему."
        # DOCX 3.0: абзац 21815
        "Он покосился на прибор, оставленный в песке у ног."
        # DOCX 3.0: абзац 21816
        "Я улыбнулся."
        # DOCX 3.0: абзац 21817
        ns_semyon "Видишь?"
        # DOCX 3.0: абзац 21817
        ns_semyon "Уже целую минуту лежит без дела."
        # DOCX 3.0: абзац 21817
        ns_semyon "И ничего страшного не стряслось."
        # DOCX 3.0: абзац 21818
        "Девятка тихо рассмеялся."
    # DOCX 21820: Общая ветка
    # DOCX 21821: SFX тихий всплеск воды у берега
    # DOCX 3.0: абзац 21822
    "Невысокая волна дошла до тёмной полосы влажного песка и откатилась назад, оставив цепочку мелких пузырьков."
    # DOCX 3.0: абзац 21823
    "Я проводил её взглядом."
    # DOCX 3.0: абзац 21824
    "Девятка всё так же сжимал камешек в ладони."
    # DOCX 3.0: абзац 21825
    "Он открыл рот и снова закрыл."
    # DOCX 3.0: абзац 21825
    "Большой палец ещё раз прошёл по гладкому камню."
    # DOCX 3.0: абзац 21826
    "Я не стал его торопить."
    jump ns_lit_d4_n9e2
