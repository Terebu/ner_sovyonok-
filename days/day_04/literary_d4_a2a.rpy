# -*- coding: utf-8 -*-
label ns_lit_d4_a2a:
    $ save_name = "D4-A2A · Карточная коробка и яблоки"
    $ ns_v611_scene = "D4-A2A"
    $ ns_d1_scene_name = "Карточная коробка и яблоки"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 22222: BG дорожка между жилыми домиками, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22222: AMB пение птиц, шелест листвы
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 22222: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 22223
    "Я неспешно прошёл между жилыми домиками и уже собирался свернуть на тенистую дорожку к саду, когда заметил знакомые белые волосы за углом самой крайней постройки."
    # DOCX 3.0: абзац 22224
    "A2 сидела на заднем крыльце, вытянув ноги."
    # DOCX 3.0: абзац 22224
    "Перед ней стоял перевёрнутый деревянный ящик, на котором лежали потёртая картонная коробка с картами и два яблока."
    # DOCX 3.0: абзац 22225
    "Она аккуратно открыла потёртую картонную коробку, вытряхнула колоду прямо в ладонь и принялась спокойно перебирать карты."
    # DOCX 3.0: абзац 22226
    "Я сошёл с дорожки."
    # DOCX 22227: SFX хруст сухой ветки под ногами
    # DOCX 3.0: абзац 22228
    "A2 вскинула голову."
    # DOCX 22229: SHOW A2
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(.5)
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
    if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "distance":
        # DOCX 3.0: абзац 22231
        ns_a2 "Чего хотел?"
        # DOCX 3.0: абзац 22232
        ns_semyon "Да ничего особенного."
        # DOCX 3.0: абзац 22232
        ns_semyon "Поблагодарить зашёл."
        # DOCX 3.0: абзац 22232
        ns_semyon "Вчера, когда встретились, ты мне хотя бы кивнула."
        # DOCX 3.0: абзац 22232
        ns_semyon "Тогда и этого хватило."
        # DOCX 3.0: абзац 22233
        "Она отмахнулась."
        # DOCX 3.0: абзац 22234
        ns_a2 "Нашёл за что благодарить."
        # DOCX 3.0: абзац 22235
        "Я не стал развивать тему и кивнул на колоду."
        # DOCX 3.0: абзац 22236
        ns_semyon "А второй игрок тебе случайно не нужен?"
        # DOCX 3.0: абзац 22237
        "A2 глянула на карты."
        # DOCX 3.0: абзац 22238
        ns_a2 "Играть умеешь?"
        # DOCX 3.0: абзац 22239
        ns_semyon "Смотря насколько жёсткий у тебя отбор участников."
        # DOCX 3.0: абзац 22240
        "Она подвинула коробку к краю ящика, и одно из яблок покатилось в мою сторону."
        # DOCX 3.0: абзац 22240
        "A2 придержала его пальцем, чтобы не свалилось в траву."
        # DOCX 3.0: абзац 22241
        ns_a2 "Садись."
        # DOCX 3.0: абзац 22242
        "Я устроился на освободившемся месте, сохраняя ровно ту дистанцию, которую она сама отмерила."
        # DOCX 3.0: абзац 22243
        "С этого края ступеньки вполне удобно было дотягиваться до ящика здоровой рукой."
    else:
        if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "romance":
            # DOCX 3.0: абзац 22246
            "A2 бросила взгляд на моё забинтованное запястье."
            # DOCX 3.0: абзац 22247
            ns_a2 "Опять от Белой?"
            # DOCX 3.0: абзац 22248
            ns_semyon "Уже нет."
            # DOCX 3.0: абзац 22248
            ns_semyon "После тихого часа решил немного пройтись."
            # DOCX 3.0: абзац 22249
            ns_a2 "Надоело пялиться в схемы?"
            # DOCX 3.0: абзац 22250
            ns_semyon "На сегодня вполне хватило."
            # DOCX 3.0: абзац 22251
            "Она взяла одно из яблок и слегка подкинула его на ладони."
            # DOCX 3.0: абзац 22252
            ns_a2 "Лови."
            # DOCX 3.0: абзац 22252
            ns_a2 "Правой."
            # DOCX 3.0: абзац 22253
            "Я успел выставить здоровую руку и перехватил яблоко."
            # DOCX 3.0: абзац 22254
            ns_semyon "А предупреждать заранее не принято?"
            # DOCX 3.0: абзац 22255
            ns_a2 "Я предупредила."
            # DOCX 3.0: абзац 22256
            ns_semyon "За полсекунды до броска."
            # DOCX 3.0: абзац 22257
            ns_a2 "Поймал же."
            # DOCX 3.0: абзац 22258
            "Она усмехнулась и немного сдвинулась по ступеньке."
            # DOCX 3.0: абзац 22259
            "Я сел рядом и повертел яблоко в пальцах."
            # DOCX 3.0: абзац 22259
            "На боку темнела маленькая вмятина, но в остальном оно выглядело вполне съедобно."
            # DOCX 3.0: абзац 22260
            ns_semyon "Спасибо."
            # DOCX 3.0: абзац 22261
            ns_a2 "Ешь."
            # DOCX 3.0: абзац 22261
            ns_a2 "Только огрызок на крыльце не бросай."
            # DOCX 3.0: абзац 22262
            "Я положил яблоко на свободный край ящика."
            # DOCX 3.0: абзац 22263
            ns_semyon "А карты на кого рассчитывала?"
            # DOCX 3.0: абзац 22264
            ns_a2 "Теперь на тебя."
        else:
            # DOCX 3.0: абзац 22266
            "A2 отложила колоду на ящик."
            # DOCX 3.0: абзац 22267
            ns_a2 "Яблоко будешь?"
            # DOCX 3.0: абзац 22268
            ns_semyon "Почему бы и нет."
            # DOCX 3.0: абзац 22269
            "Она протянула мне одно из яблок."
            # DOCX 3.0: абзац 22269
            "Я взял его правой рукой и уселся на свободное место у ящика."
            # DOCX 3.0: абзац 22270
            ns_semyon "Спасибо, Ашечка."
            # DOCX 3.0: абзац 22271
            "A2 медленно повернула ко мне голову."
            # DOCX 3.0: абзац 22272
            ns_a2 "Как ты меня сейчас назвал?"
            # DOCX 3.0: абзац 22273
            ns_semyon "Уже никак."
            # DOCX 3.0: абзац 22274
            "Она хмыкнула и забрала с ящика коробку."
            # DOCX 3.0: абзац 22275
            ns_a2 "Играть будешь?"
            # DOCX 3.0: абзац 22276
            ns_semyon "Давай."
            # DOCX 3.0: абзац 22277
            ns_a2 "Только при раздаче не мухлюй."
            # DOCX 3.0: абзац 22277
            ns_a2 "И сразу говорю: шестёрки пик в колоде нет."
            # DOCX 3.0: абзац 22278
            ns_semyon "Уже начинаются какие-то мутные условия."
            # DOCX 3.0: абзац 22279
            ns_a2 "Можешь пересчитать."
            # DOCX 3.0: абзац 22280
            ns_semyon "Нет уж."
            # DOCX 3.0: абзац 22280
            ns_semyon "Поверю профессионалу на слово."
    # DOCX 22283: Общая ветка
    # DOCX 3.0: абзац 22284
    "A2 собрала колоду и начала тасовать."
    # DOCX 3.0: абзац 22285
    "Я думал, она разложит карты на ящике, но A2 ловко перебрасывала их прямо в руках."
    # DOCX 3.0: абзац 22286
    "Когда она повернула кисть, у самого запястья мелькнула тонкая полоска кожи другого оттенка."
    # DOCX 3.0: абзац 22287
    "Я задержал на ней взгляд, но так и не понял, что это за след."
    # DOCX 3.0: абзац 22288
    "Спрашивать не стал."
    # DOCX 3.0: абзац 22289
    "A2 постучала торцом колоды о доску ящика, выравнивая край."
    # DOCX 3.0: абзац 22290
    ns_a2 "В подкидного?"
    # DOCX 3.0: абзац 22291
    ns_semyon "Давай."
    # DOCX 3.0: абзац 22291
    ns_semyon "Только раздавай сама."
    # DOCX 3.0: абзац 22291
    ns_semyon "Одной рукой тасовать то ещё удовольствие."
    # DOCX 3.0: абзац 22292
    "Она скользнула взглядом по повязке."
    # DOCX 3.0: абзац 22293
    ns_a2 "Ладно."
    # DOCX 22294: SFX шелест игральных карт
    # DOCX 3.0: абзац 22295
    "Раздав по шесть, A2 перевернула следующую карту и подсунула её под колоду."
    # DOCX 3.0: абзац 22296
    "Червовая дама."
    # DOCX 3.0: абзац 22297
    ns_semyon "Значит, козыри черви."
    # DOCX 3.0: абзац 22298
    ns_a2 "Угу."
    # DOCX 3.0: абзац 22299
    "Я сдвинул свои карты к краю ящика и собрал их правой рукой."
    # DOCX 3.0: абзац 22300
    "Держать шесть карт веером оказалось несложно."
    # DOCX 3.0: абзац 22300
    "Куда труднее было вытаскивать нужную, не засветив остальные сопернице."
    # DOCX 3.0: абзац 22301
    "Пришлось осторожно раздвигать их пальцами."
    # DOCX 3.0: абзац 22302
    "A2 наблюдала за моей вознёй."
    # DOCX 3.0: абзац 22303
    ns_a2 "Ты определись — играешь или фокусы показываешь."
    # DOCX 3.0: абзац 22304
    ns_semyon "Не мешай творческому процессу."
    # DOCX 3.0: абзац 22305
    "Она взяла свой веер."
    # DOCX 3.0: абзац 22306
    ns_a2 "Козырей сколько?"
    # DOCX 3.0: абзац 22307
    ns_semyon "А номер сберкнижки тебе случайно не продиктовать?"
    # DOCX 3.0: абзац 22308
    ns_a2 "Ладно."
    # DOCX 3.0: абзац 22308
    ns_a2 "Сама выясню."
    # DOCX 3.0: абзац 22309
    "Она показала червовую семёрку."
    # DOCX 3.0: абзац 22309
    "Мой младший козырь оказался старше, так что первый ход достался ей."
    # DOCX 3.0: абзац 22310
    "На ящик легла восьмёрка треф."
    # DOCX 3.0: абзац 22311
    "Я вытянул трефового валета и накрыл восьмёрку."
    # DOCX 3.0: абзац 22312
    "A2 тут же подкинула бубнового валета."
    # DOCX 3.0: абзац 22313
    ns_semyon "Вот ведь…"
    # DOCX 3.0: абзац 22314
    "Пришлось отдавать червовую девятку."
    # DOCX 3.0: абзац 22315
    "Она кивнула на стол."
    # DOCX 3.0: абзац 22316
    ns_a2 "Уже козырями швыряешься?"
    # DOCX 3.0: абзац 22317
    ns_semyon "Инвестирую в собственное будущее."
    # DOCX 3.0: абзац 22318
    ns_a2 "Так себе инвестиция."
    # DOCX 3.0: абзац 22319
    "Больше подкидывать ей было нечего, и A2 смахнула отбой в отдельную стопку рядом с коробкой."
    # DOCX 3.0: абзац 22320
    "Мы добрали из колоды."
    # DOCX 3.0: абзац 22321
    "Теперь ходить предстояло мне."
    # DOCX 22322: Пауза
    # DOCX 3.0: абзац 22323
    "Я выложил десятку бубен."
    # DOCX 3.0: абзац 22324
    "A2 спокойно накрыла её королём той же масти."
    # DOCX 3.0: абзац 22325
    "У меня на руках лежал ещё один король."
    # DOCX 3.0: абзац 22325
    "Я уже потянулся подкинуть его, но сообразил, что тогда останусь почти без старших карт."
    # DOCX 3.0: абзац 22326
    "Пока я прикидывал варианты, A2 не спускала глаз с моего лица."
    # DOCX 3.0: абзац 22327
    ns_a2 "Ну?"
    # DOCX 3.0: абзац 22328
    ns_semyon "Думаю."
    # DOCX 3.0: абзац 22329
    ns_a2 "Заметно."
    # DOCX 3.0: абзац 22330
    "Я всё-таки выложил короля."
    # DOCX 3.0: абзац 22331
    "Она без малейшего напряжения отбилась козырем."
    # DOCX 3.0: абзац 22332
    ns_semyon "Да чтоб тебя."
    # DOCX 3.0: абзац 22333
    ns_a2 "Сам подкинул."
    # DOCX 3.0: абзац 22334
    "Я сгрёб отбитые карты и бросил поверх первой стопки."
    # DOCX 3.0: абзац 22335
    "Затем снова взял свой веер."
    # DOCX 3.0: абзац 22336
    "К моей досаде, A2 никуда не спешила."
    # DOCX 3.0: абзац 22336
    "Пока я мучительно выдумывал хитрый ход, она спокойно откусила яблоко и дождалась, пока я решусь."
    # DOCX 3.0: абзац 22337
    "Я тоже решил сделать перерыв."
    # DOCX 3.0: абзац 22338
    "Поднял своё яблоко и откусил кусочек."
    # DOCX 3.0: абзац 22339
    "Оказалось немного кисловатым, но сочным."
    # DOCX 3.0: абзац 22340
    ns_semyon "Слушай, а где ты вообще яблоки добыла?"
    # DOCX 3.0: абзац 22341
    ns_a2 "Не нравятся, что ли?"
    # DOCX 3.0: абзац 22342
    ns_semyon "Нравятся."
    # DOCX 3.0: абзац 22342
    ns_semyon "Просто проверяю, не часть ли это твоего хитрого плана."
    # DOCX 3.0: абзац 22343
    ns_a2 "Какого ещё плана?"
    # DOCX 3.0: абзац 22344
    ns_semyon "Пока я жую, ты изучаешь мои карты."
    # DOCX 3.0: абзац 22345
    "Она усмехнулась."
    # DOCX 3.0: абзац 22346
    ns_a2 "Мне и смотреть на твои карты не надо."
    # DOCX 3.0: абзац 22346
    ns_a2 "Ты сам всё время сдаёшь, где у тебя что лежит."
    # DOCX 3.0: абзац 22347
    ns_semyon "Это ещё как?"
    # DOCX 3.0: абзац 22348
    "A2 поставила яблоко на край ящика."
    # DOCX 3.0: абзац 22349
    ns_a2 "Когда собираешься крыть козырем — сразу косишься в один край веера."
    # DOCX 3.0: абзац 22349
    ns_a2 "Когда крыть нечем — начинаешь перебирать всё подряд."
    # DOCX 3.0: абзац 22350
    "Я уставился на свои карты."
    # DOCX 3.0: абзац 22351
    "Вот же зараза."
    # DOCX 3.0: абзац 22351
    "А я ещё старательно раскладывал их по мастям, чтобы удобнее было ориентироваться."
    # DOCX 3.0: абзац 22352
    ns_semyon "Значит, меняем тактику."
    # DOCX 3.0: абзац 22353
    ns_a2 "Давно пора."
    # DOCX 3.0: абзац 22354
    "Я перетасовал пару карт в руке и продолжил игру."
    # DOCX 22355: Пауза
    # DOCX 3.0: абзац 22356
    "Пока A2 добирала из колоды, я глянул на кусок лагерного забора, видневшийся за домиками."
    # DOCX 3.0: абзац 22357
    "Отсюда хорошо просматривалась дорожка, по которой я пришёл, и край территории возле сада."
    # DOCX 3.0: абзац 22358
    ns_semyon "Кстати, насчёт утреннего собрания."
    # DOCX 3.0: абзац 22359
    "A2 подняла взгляд от колоды."
    # DOCX 3.0: абзац 22360
    ns_a2 "Что?"
    # DOCX 3.0: абзац 22361
    ns_semyon "Ты и у эстрады про периметр говорила, и потом на совете настойчиво предлагала разобраться с тем узлом."
    # DOCX 3.0: абзац 22362
    ns_a2 "Ну и?"
    # DOCX 3.0: абзац 22363
    ns_semyon "А сейчас вместо обхода забора сидишь тут с картами."
    # DOCX 3.0: абзац 22364
    "Она перевела взгляд на ограду."
    # DOCX 3.0: абзац 22365
    ns_a2 "Отсюда тоже отлично видно, что творится у забора."
    # DOCX 3.0: абзац 22366
    ns_semyon "Значит, всё-таки караулишь?"
    # DOCX 3.0: абзац 22367
    ns_a2 "Иногда."
    # DOCX 3.0: абзац 22368
    "Она бросила передо мной пиковую девятку."
    # DOCX 3.0: абзац 22369
    "Я накрыл её пиковой дамой."
    # DOCX 3.0: абзац 22370
    ns_semyon "Не надоедает вечно туда пялиться?"
    # DOCX 3.0: абзац 22371
    "A2 подкинула бубновую даму."
    # DOCX 3.0: абзац 22372
    ns_a2 "Надоедает."
    # DOCX 3.0: абзац 22373
    "Пришлось тратить последний мелкий козырь."
    # DOCX 3.0: абзац 22374
    "A2 доела яблоко и аккуратно поставила огрызок на пустую коробку, чтобы не пачкать ступеньку."
    # DOCX 3.0: абзац 22375
    ns_a2 "Когда вокруг долго ничего не происходит, начинаешь ждать, что вот-вот что-нибудь рванёт."
    # DOCX 3.0: абзац 22376
    ns_semyon "Даже если поводов нет?"
    # DOCX 3.0: абзац 22377
    ns_a2 "Особенно когда их нет."
    # DOCX 3.0: абзац 22378
    "Она немного помолчала."
    # DOCX 3.0: абзац 22379
    ns_a2 "Бывало, что всё вокруг стихало."
    # DOCX 3.0: абзац 22379
    ns_a2 "И чем дольше держалась такая тишина, тем меньше хотелось узнавать, чем она кончится."
    # DOCX 3.0: абзац 22380
    "Я перестал перебирать карты."
    # DOCX 3.0: абзац 22381
    "С другой стороны деревянного домика донёсся весёлый смех нескольких пионеров."
    # DOCX 3.0: абзац 22381
    "Кто-то торопливо пробежал по песчаной дорожке, громко окликая своего товарища."
    # DOCX 3.0: абзац 22382
    "A2 переждала, пока голоса стихнут вдали."
    # DOCX 3.0: абзац 22383
    ns_a2 "Здесь хотя бы люди шумят."
    # DOCX 3.0: абзац 22384
    "Она кивнула на карты у меня в ладони."
    # DOCX 3.0: абзац 22385
    ns_a2 "И есть на что смотреть, кроме этой проклятой ограды."
    # DOCX 3.0: абзац 22386
    "Я снова глянул на свой веер."
    # DOCX 3.0: абзац 22387
    ns_semyon "Судя по моим успехам, наблюдение за мной даёт довольно богатый материал."
    # DOCX 3.0: абзац 22388
    ns_a2 "Это точно."
    # DOCX 3.0: абзац 22389
    "Она подкинула ещё одну девятку."
    # DOCX 3.0: абзац 22390
    "Крыть мне было нечем."
    # DOCX 3.0: абзац 22391
    "Пришлось сгребать всё, что лежало на ящике."
    # DOCX 3.0: абзац 22392
    ns_semyon "Чёрт."
    # DOCX 3.0: абзац 22393
    "A2 довольно усмехнулась."
    # DOCX 3.0: абзац 22394
    ns_a2 "Вот теперь начинаешь понимать, как надо играть."
    # DOCX 3.0: абзац 22395
    ns_semyon "Пока я понимаю только одно — сейчас проиграю."
    # DOCX 22396: Пауза
    # DOCX 3.0: абзац 22397
    "Когда колода иссякла, A2 заходила строго с той масти, которой у меня почти не осталось."
    # DOCX 3.0: абзац 22397
    "Я дважды глянул в край веера, куда перепрятал козырь."
    # DOCX 3.0: абзац 22397
    "В третий раз она терпеливо дождалась, пока я его выложу, и подкинула последнюю карту того же достоинства."
    # DOCX 3.0: абзац 22397
    "Отбить её было нечем."
    # DOCX 3.0: абзац 22398
    ns_a2 "Всё."
    # DOCX 3.0: абзац 22399
    "Я посмотрел на оставшиеся карты в руке."
    # DOCX 3.0: абзац 22400
    ns_semyon "Как-то даже неприлично быстро."
    # DOCX 3.0: абзац 22401
    "A2 собрала отбой, придвинула к себе мои карты и сложила колоду возле коробки."
    # DOCX 3.0: абзац 22402
    ns_a2 "Меньше болтать надо было."
    # DOCX 3.0: абзац 22402
    ns_a2 "И меньше пялиться на собственные козыри."
    # DOCX 3.0: абзац 22403
    ns_semyon "Зато яблоко спокойно доел."
    # DOCX 3.0: абзац 22404
    "Я поднял с ящика свой огрызок."
    # DOCX 3.0: абзац 22405
    "A2 перевела взгляд с него на меня."
    # DOCX 3.0: абзац 22406
    ns_a2 "Ага."
    # DOCX 3.0: абзац 22406
    ns_a2 "Пришёл, уселся, яблоко съел, в карты продул."
    # DOCX 3.0: абзац 22406
    ns_a2 "Умудрился даже из караула устроить пикник."
    # DOCX 3.0: абзац 22407
    ns_semyon "Между прочим, весьма неплохой пикник."
    # DOCX 3.0: абзац 22408
    "Она усмехнулась и накрыла собранную колоду ладонью."
    # DOCX 3.0: абзац 22409
    "Я положил огрызок на крышку коробки рядом с её огрызком."
    # DOCX 3.0: абзац 22409
    "Из-под ладони A2 выглядывал уголок червовой дамы; мне уже не терпелось вытянуть её и раздать по новой."
    jump ns_lit_d4_a2b
