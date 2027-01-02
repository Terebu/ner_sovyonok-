# -*- coding: utf-8 -*-
label ns_lit_d4_b2e1:
    $ save_name = "D4-B2E1 · 2B: разговор у воды"
    $ ns_v611_scene = "D4-B2E1"
    $ ns_d1_scene_name = "2B: разговор у воды"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 20884: BG лодочная станция, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 20884: AMB тихий плеск воды, шелест прибрежного камыша, отдалённое пение птиц
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 20884: MUSIC silhouette_in_sunset, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('silhouette_in_sunset', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 20885
    "После ужина я спустился к лодочной вместе с группой пионеров."
    # DOCX 3.0: абзац 20885
    "Солнце уже опускалось к верхушкам деревьев."
    # DOCX 3.0: абзац 20886
    "На противоположном берегу удлинялись тени, а на воде блестела золотистая полоса закатного света."
    # DOCX 3.0: абзац 20887
    "2B сидела на самом краю причала."
    # DOCX 3.0: абзац 20887
    "Рядом аккуратно стояли её кеды."
    # DOCX 3.0: абзац 20888
    "Я ступил на настил."
    # DOCX 20889: SFX скрип деревянной доски
    # DOCX 20891: SHOW 2B
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(.5)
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
    # DOCX 3.0: абзац 20892
    ns_twob "Ты опоздал на четыре минуты."
    # DOCX 3.0: абзац 20894
    ns_semyon "А мы разве договаривались о точном времени?"
    # DOCX 3.0: абзац 20895
    ns_twob "Не считаю."
    # DOCX 3.0: абзац 20895
    ns_twob "Четыре минуты, Семён."
    # DOCX 3.0: абзац 20898
    ns_semyon "Ну, солнце-то ещё на месте."
    # DOCX 3.0: абзац 20899
    ns_twob "Я заметила."
    # DOCX 3.0: абзац 20900
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 20900
    ns_semyon "Подвинься чуть-чуть."
    # DOCX 3.0: абзац 20901
    "Она подвинулась, освобождая место рядом."
    # DOCX 3.0: абзац 20902
    "Я сел на доски, развязал шнурки правой рукой и стащил кеды."
    # DOCX 3.0: абзац 20902
    "Отставил их подальше от края, аккуратно развернулся и свесил ноги над водой."
    # DOCX 3.0: абзац 20903
    "Под причалом тихо плескались волны."
    # DOCX 3.0: абзац 20903
    "Одна доска негромко поскрипывала каждый раз, когда я переносил на неё вес."
    # DOCX 3.0: абзац 20904
    "Несколько минут мы просто молчали."
    # DOCX 3.0: абзац 20905
    "2B неспешно покачивала ногой над самой водой, наблюдая за маленькой водомеркой на гладкой поверхности озера."
    # DOCX 3.0: абзац 20905
    "Та на мгновение замерла возле деревянной сваи, потом резко сменила направление и скрылась в тени под причалом."
    # DOCX 3.0: абзац 20907
    "В вечернем свете серо-голубые глаза 2B казались светлее обычного."
    # DOCX 3.0: абзац 20908
    "Вчера в городе она была в чёрном платье."
    # DOCX 3.0: абзац 20908
    "Я так и не успел расспросить её об экипировке."
    # DOCX 3.0: абзац 20909
    ns_semyon "Слушай, вы в своём мире носили что-нибудь кроме той формы?"
    # DOCX 3.0: абзац 20911
    ns_twob "Да."
    # DOCX 3.0: абзац 20911
    ns_twob "Например, визор."
    # DOCX 3.0: абзац 20912
    ns_semyon "Визор?"
    # DOCX 3.0: абзац 20912
    ns_semyon "Это что?"
    # DOCX 3.0: абзац 20913
    ns_twob "Он выводит нужные данные прямо перед глазами."
    # DOCX 3.0: абзац 20913
    ns_twob "Позволяет сосредоточиться на задаче и отсекает всё, что к ней не относится."
    # DOCX 3.0: абзац 20914
    ns_semyon "Он закрывает глаза, но ты всё равно видишь?"
    # DOCX 3.0: абзац 20915
    ns_twob "Вижу достаточно хорошо."
    # DOCX 3.0: абзац 20916
    ns_semyon "Удобно."
    # DOCX 3.0: абзац 20916
    ns_semyon "Даже не поймёшь, человек на тебя смотрит или уже мысленно отправил куда подальше."
    # DOCX 3.0: абзац 20918
    ns_twob "Да."
    # DOCX 3.0: абзац 20918
    ns_twob "По лицу иногда слишком многое можно понять."
    # DOCX 3.0: абзац 20918
    ns_twob "А показывать это нам не разрешалось."
    # DOCX 3.0: абзац 20919
    ns_semyon "Значит, с тобой в таком визоре вообще невозможно нормально играть в карты."
    # DOCX 3.0: абзац 20920
    ns_twob "Почему?"
    # DOCX 3.0: абзац 20921
    ns_semyon "Непонятно, куда ты глядишь."
    # DOCX 3.0: абзац 20921
    ns_semyon "Ни одного шанса угадать, что у тебя на руках."
    # DOCX 3.0: абзац 20922
    ns_twob "Для этого необязательно следить за глазами противника."
    # DOCX 3.0: абзац 20923
    ns_semyon "Вот поэтому я и боюсь играть с тобой."
    # DOCX 3.0: абзац 20925
    "Я опёрся правой ладонью о настил."
    # DOCX 3.0: абзац 20926
    ns_semyon "А эмоции вам правда запрещалось показывать?"
    # DOCX 3.0: абзац 20927
    "2B перестала качать ногой."
    # DOCX 3.0: абзац 20928
    ns_twob "Да."
    # DOCX 3.0: абзац 20929
    ns_semyon "Даже когда они никому не мешали?"
    # DOCX 3.0: абзац 20930
    ns_twob "Заранее этого не узнаешь."
    # DOCX 3.0: абзац 20932
    ns_twob "Представь: есть задача."
    # DOCX 3.0: абзац 20932
    ns_twob "При её выполнении может пострадать тот, кто тебе дорог."
    # DOCX 3.0: абзац 20933
    ns_semyon "И что, всё равно приходится выполнять?"
    # DOCX 3.0: абзац 20934
    ns_twob "Семён."
    # DOCX 3.0: абзац 20934
    ns_twob "У нас не было возможности выбирать приказ."
    # DOCX 3.0: абзац 20935
    ns_semyon "А если можно сделать то же самое по-другому?"
    # DOCX 3.0: абзац 20936
    ns_twob "Если можно."
    # DOCX 3.0: абзац 20936
    ns_twob "Обычно так не выходило."
    # DOCX 3.0: абзац 20938
    ns_twob "От меня могли зависеть и остальные."
    # DOCX 3.0: абзац 20938
    ns_twob "Я не имела права о них забыть."
    # DOCX 3.0: абзац 20939
    "Вспомнилось, как на кухне она дала мне свой нож и не позволила нести тяжёлый бак."
    # DOCX 3.0: абзац 20941
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 20941
    ns_semyon "А с киселём сегодня как было?"
    # DOCX 3.0: абзац 20941
    ns_semyon "Это тоже приказ?"
    # DOCX 3.0: абзац 20943
    ns_twob "О чём ты?"
    # DOCX 3.0: абзац 20944
    ns_semyon "Ты мне нож свой сунула."
    # DOCX 3.0: абзац 20944
    ns_semyon "Потом бак у меня отобрала."
    # DOCX 3.0: абзац 20945
    ns_twob "Так было быстрее."
    # DOCX 3.0: абзац 20945
    ns_twob "И рука у тебя болит, забыл?"
    # DOCX 3.0: абзац 20946
    ns_semyon "А пенку кто приказал оставить на дне кружки?"
    # DOCX 3.0: абзац 20948
    ns_twob "Нет."
    # DOCX 3.0: абзац 20949
    ns_semyon "Так я и думал."
    # DOCX 3.0: абзац 20951
    ns_twob "У тебя, кстати, шансов тоже не было."
    # DOCX 3.0: абзац 20952
    ns_semyon "Вот видишь."
    # DOCX 3.0: абзац 20952
    ns_semyon "У нас осталось незаконченное дело."
    # DOCX 20953: SFX волна ударяет о сваю под причалом
    # DOCX 3.0: абзац 20954
    "Я вытянул ноги."
    # DOCX 3.0: абзац 20954
    "На светлой доске под пяткой остался влажный след от брызг, хотя до самой воды я так и не дотянулся."
    if ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 20956
        "Когда я немного сменил позу, край левого рукава зацепился за бинт и завернулся внутрь."
        # DOCX 3.0: абзац 20958
        ns_twob "Подожди."
        # DOCX 3.0: абзац 20958
        ns_twob "У тебя рукав загнулся."
        # DOCX 3.0: абзац 20959
        "Я приподнял левое предплечье и попытался поправить ткань правой рукой."
        # DOCX 3.0: абзац 20960
        ns_twob "Давай помогу."
        # DOCX 3.0: абзац 20961
        "Она протянула ладонь и дождалась, пока я сам положу на неё руку."
        # DOCX 3.0: абзац 20963
        "2B расправила рукав, потом заметила торчавший край бинта у запястья."
        # DOCX 3.0: абзац 20963
        "Придержав мою руку снизу, она аккуратно заправила край под соседний виток повязки."
        # DOCX 3.0: абзац 20964
        ns_twob "Так не мешает?"
        # DOCX 3.0: абзац 20965
        "Я пошевелил пальцами."
        # DOCX 3.0: абзац 20966
        ns_semyon "Нет."
        # DOCX 3.0: абзац 20966
        ns_semyon "Спасибо."
        # DOCX 3.0: абзац 20967
        "Она отпустила мою руку."
        # DOCX 3.0: абзац 20968
        ns_twob "Раньше я, куда бы ни пришла, обязательно смотрела, где выход."
        # DOCX 3.0: абзац 20968
        ns_twob "Что в углах."
        # DOCX 3.0: абзац 20968
        ns_twob "Кто стоит рядом."
        # DOCX 3.0: абзац 20969
        ns_semyon "А теперь?"
        # DOCX 3.0: абзац 20970
        ns_twob "А теперь..."
        # DOCX 3.0: абзац 20970
        ns_twob "Сначала смотрю, в каком ты состоянии."
        # DOCX 3.0: абзац 20972
        ns_semyon "Чего?"
        # DOCX 3.0: абзац 20972
        ns_semyon "Я уж совсем разваливаюсь?"
        # DOCX 3.0: абзац 20974
        ns_twob "Нет, Семён."
        # DOCX 3.0: абзац 20974
        ns_twob "Раньше меня бы такая привычка беспокоила."
        # DOCX 3.0: абзац 20975
        ns_semyon "А сейчас?"
        # DOCX 3.0: абзац 20977
        ns_twob "Теперь не хочу от неё избавляться."
        # DOCX 3.0: абзац 20978
        "Я сдвинулся ближе."
        # DOCX 3.0: абзац 20978
        "Она не отодвинулась."
    # DOCX 20980: Общая ветка
    # DOCX 20981: Пауза
    # DOCX 3.0: абзац 20982
    "Золотистая полоса на воде понемногу сужалась."
    # DOCX 3.0: абзац 20984
    ns_twob "Если завтра снова понадобится проверить пересечение, я буду готова."
    # DOCX 3.0: абзац 20985
    ns_semyon "В этом я почему-то не сомневаюсь."
    # DOCX 3.0: абзац 20986
    ns_twob "Раньше я бы думала только о том, как её выполнить."
    # DOCX 3.0: абзац 20987
    ns_semyon "А если что-то пойдёт не так?"
    # DOCX 3.0: абзац 20989
    ns_twob "Вот об этом теперь и думаю."
    # DOCX 3.0: абзац 20990
    "Один её кед стоял носком к моим."
    # DOCX 3.0: абзац 20990
    "Я смахнул с него сухую сосновую иголку и положил правую ладонь на тёплую доску между нами."
    jump ns_lit_d4_b2e2
