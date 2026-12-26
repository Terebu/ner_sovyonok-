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
    "Солнце уже опускалось к верхушкам деревьев, когда я добрался до лодочной станции."
    # DOCX 3.0: абзац 20886
    "На противоположном берегу постепенно удлинялись тёмные вечерние тени, а прямо посреди тихого озера всё ещё блестела широкая золотистая полоса закатного света."
    # DOCX 3.0: абзац 20887
    "2B сидела на самом краю причала."
    # DOCX 3.0: абзац 20887
    "Рядом аккуратно стояли её кеды."
    # DOCX 3.0: абзац 20888
    "Я ступил на настил."
    # DOCX 20889: SFX скрип деревянной доски
    # DOCX 3.0: абзац 20890
    "2B повернула голову на звук."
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
    # DOCX 3.0: абзац 20893
    "Я остановился."
    # DOCX 3.0: абзац 20894
    ns_semyon "А мы разве договаривались о точном времени?"
    # DOCX 3.0: абзац 20895
    ns_twob "Нет."
    # DOCX 3.0: абзац 20896
    "Она слегка улыбнулась."
    # DOCX 3.0: абзац 20897
    "Я глянул на заходящее солнце."
    # DOCX 3.0: абзац 20898
    ns_semyon "Ну, солнце ещё не село."
    # DOCX 3.0: абзац 20898
    ns_semyon "Значит, моя совесть практически чиста."
    # DOCX 3.0: абзац 20899
    ns_twob "Практически?"
    # DOCX 3.0: абзац 20900
    ns_semyon "Оставляю небольшой запас на непредвиденные обстоятельства."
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
    # DOCX 3.0: абзац 20906
    "Я проводил её взглядом, потом повернулся к своей соседке."
    # DOCX 3.0: абзац 20907
    "В вечернем свете серо-голубые глаза 2B казались светлее обычного."
    # DOCX 3.0: абзац 20908
    "Вспомнилось, что вчера в разрушенном городе я вообще не мог их видеть."
    # DOCX 3.0: абзац 20909
    ns_semyon "Слушай, а зачем тебе та чёрная повязка?"
    # DOCX 3.0: абзац 20910
    "2B повернулась ко мне."
    # DOCX 3.0: абзац 20911
    ns_twob "Ты имеешь в виду визор?"
    # DOCX 3.0: абзац 20912
    ns_semyon "Да."
    # DOCX 3.0: абзац 20912
    ns_semyon "Тот, что был на тебе вчера."
    # DOCX 3.0: абзац 20913
    ns_twob "Он выводит нужные данные прямо перед глазами."
    # DOCX 3.0: абзац 20913
    ns_twob "Позволяет сосредоточиться на задаче и отсекает всё, что к ней не относится."
    # DOCX 3.0: абзац 20914
    ns_semyon "А я ещё гадал, как ты вообще умудряешься что-то видеть сквозь него."
    # DOCX 3.0: абзац 20915
    ns_twob "Вижу достаточно хорошо."
    # DOCX 3.0: абзац 20916
    ns_semyon "Удобная штука."
    # DOCX 3.0: абзац 20916
    ns_semyon "Особенно если не хочешь, чтобы окружающие знали, куда ты смотришь."
    # DOCX 3.0: абзац 20917
    "Она на миг задержала на мне взгляд."
    # DOCX 3.0: абзац 20918
    ns_twob "В том числе."
    # DOCX 3.0: абзац 20918
    ns_twob "По лицу всё равно проще понять, о чём ты думаешь."
    # DOCX 3.0: абзац 20918
    ns_twob "А нам не полагалось это показывать."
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
    # DOCX 3.0: абзац 20924
    "Она улыбнулась и снова повернулась к озеру."
    # DOCX 3.0: абзац 20925
    "Я опёрся правой ладонью о доски и слегка откинулся назад."
    # DOCX 3.0: абзац 20926
    ns_semyon "А эмоции вам правда запрещалось показывать?"
    # DOCX 3.0: абзац 20927
    "2B перестала качать ногой."
    # DOCX 3.0: абзац 20928
    ns_twob "Да."
    # DOCX 3.0: абзац 20929
    ns_semyon "Даже когда они никому не мешали?"
    # DOCX 3.0: абзац 20930
    ns_twob "Проблема в том, что заранее нельзя знать, помешают они или нет."
    # DOCX 3.0: абзац 20931
    "Она провела пальцем по тонкой трещине в доске."
    # DOCX 3.0: абзац 20932
    ns_twob "Допустим, нужно выполнить задачу, но она подвергает опасности того, кто тебе дорог."
    # DOCX 3.0: абзац 20933
    ns_semyon "И приходится выбирать?"
    # DOCX 3.0: абзац 20934
    ns_twob "Приказ не оставляет такого выбора."
    # DOCX 3.0: абзац 20935
    ns_semyon "Даже если есть другой способ сделать то же самое?"
    # DOCX 3.0: абзац 20936
    ns_twob "Если есть — им можно воспользоваться."
    # DOCX 3.0: абзац 20936
    ns_twob "Но так выходит не всегда."
    # DOCX 3.0: абзац 20937
    "Она убрала руку с настила."
    # DOCX 3.0: абзац 20938
    ns_twob "Когда начинаешь учитывать интересы одного человека, можно поставить под угрозу всю операцию."
    # DOCX 3.0: абзац 20939
    "Мне вспомнилось, как сегодня на кухне она протянула свой нож рукояткой вперёд."
    # DOCX 3.0: абзац 20939
    "А потом не дала поднять тяжёлый бак с киселём."
    # DOCX 3.0: абзац 20940
    "В обоих случаях она спокойно могла просто заниматься своим делом."
    # DOCX 3.0: абзац 20941
    ns_semyon "Выходит, сегодня ты дважды поставила под угрозу операцию по приготовлению ужина."
    # DOCX 3.0: абзац 20942
    "2B посмотрела на меня с искренним недоумением."
    # DOCX 3.0: абзац 20943
    ns_twob "Каким образом?"
    # DOCX 3.0: абзац 20944
    ns_semyon "Сначала отдала мне свой нож, потом отобрала бак с киселём."
    # DOCX 3.0: абзац 20945
    ns_twob "Это позволило нам быстрее закончить работу."
    # DOCX 3.0: абзац 20946
    ns_semyon "А попытка оставить пенку на дне кружки тоже входила в задание?"
    # DOCX 3.0: абзац 20947
    "Она отвела взгляд."
    # DOCX 3.0: абзац 20948
    ns_twob "Нет."
    # DOCX 3.0: абзац 20949
    ns_semyon "Так я и думал."
    # DOCX 3.0: абзац 20950
    "2B тихо рассмеялась."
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
        # DOCX 3.0: абзац 20957
        "2B сразу заметила."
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
        # DOCX 3.0: абзац 20962
        "Я повернулся к ней и осторожно вытянул предплечье."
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
        "Она отпустила мою руку, но взгляд на повязке задержала."
        # DOCX 3.0: абзац 20968
        ns_twob "Раньше, приходя куда угодно, я первым делом осматривала пространство."
        # DOCX 3.0: абзац 20968
        ns_twob "Проверяла углы, пути отхода."
        # DOCX 3.0: абзац 20969
        ns_semyon "А теперь?"
        # DOCX 3.0: абзац 20970
        ns_twob "Когда вижу тебя, сначала смотрю, как ты себя чувствуешь."
        # DOCX 3.0: абзац 20971
        "Я опустил предплечье на колено."
        # DOCX 3.0: абзац 20972
        ns_semyon "И тебя это беспокоит?"
        # DOCX 3.0: абзац 20973
        "Она немного подумала."
        # DOCX 3.0: абзац 20974
        ns_twob "Раньше я постаралась бы избавиться от такой привычки."
        # DOCX 3.0: абзац 20975
        ns_semyon "А сейчас?"
        # DOCX 3.0: абзац 20976
        "2B подняла на меня глаза."
        # DOCX 3.0: абзац 20977
        ns_twob "Сейчас мне впервые не хочется ничего исправлять."
        # DOCX 3.0: абзац 20978
        "Я совсем немного сдвинулся ближе по доске."
        # DOCX 3.0: абзац 20978
        "Теперь наш общий край настила тихо поскрипывал при каждом движении, но 2B никуда не отодвинулась."
    # DOCX 20980: Общая ветка
    # DOCX 20981: Пауза
    # DOCX 3.0: абзац 20982
    "Золотистая полоса на воде понемногу сужалась."
    # DOCX 3.0: абзац 20983
    "2B посмотрела на противоположный берег."
    # DOCX 3.0: абзац 20984
    ns_twob "Если завтра снова понадобится проверить пересечение, я буду готова."
    # DOCX 3.0: абзац 20985
    ns_semyon "В этом я почему-то не сомневаюсь."
    # DOCX 3.0: абзац 20986
    ns_twob "Только раньше меня интересовало бы лишь выполнение самой задачи."
    # DOCX 3.0: абзац 20987
    ns_semyon "А теперь?"
    # DOCX 3.0: абзац 20988
    "Она глянула на наши кеды, стоявшие рядом на досках."
    # DOCX 3.0: абзац 20989
    ns_twob "Теперь я думаю ещё и о том, что останется после неё."
    # DOCX 3.0: абзац 20990
    "Один её кед стоял носком к моим."
    # DOCX 3.0: абзац 20990
    "Я смахнул с него сухую сосновую иголку и положил правую ладонь на тёплую доску между нами."
    jump ns_lit_d4_b2e2
