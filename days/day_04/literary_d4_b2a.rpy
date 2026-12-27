# -*- coding: utf-8 -*-
label ns_lit_d4_b2a:
    $ save_name = "D4-B2A · 2B: картошка и кисель"
    $ ns_v611_scene = "D4-B2A"
    $ ns_d1_scene_name = "2B: картошка и кисель"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 20533: BG кухонное крыльцо столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_dining_kitchen_porch_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_dining_kitchen_porch_day')
    show ns_d1_bg v611_ext_ns_dining_kitchen_porch_day zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 20533: AMB пение птиц, звон посуды из открытых окон кухни
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 20533: MUSIC my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 20534
    "Со стороны кухни густо пахло варёными овощами."
    # DOCX 3.0: абзац 20534
    "Из широко открытого окна доносился ровный, мерный стук ножа о деревянную разделочную доску."
    # DOCX 3.0: абзац 20535
    "Я поднялся на крыльцо и заглянул в приоткрытую дверь."
    # DOCX 3.0: абзац 20536
    ns_semyon "Можно к вам?"
    # DOCX 3.0: абзац 20537
    "Повариха у плиты обернулась."
    # DOCX 3.0: абзац 20538
    "Повариха" "Чего хотел?"
    # DOCX 3.0: абзац 20539
    ns_semyon "Свободное время появилось."
    # DOCX 3.0: абзац 20539
    ns_semyon "Решил узнать, не нужна ли помощь к ужину."
    # DOCX 3.0: абзац 20540
    "Повариха" "Нужна, раз пришёл."
    # DOCX 3.0: абзац 20540
    "Повариха" "Только руки сначала вымой."
    # DOCX 3.0: абзац 20541
    "Она кивнула на раковину у входа."
    # DOCX 20542: BG кухня столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_dining_hall_day', 'ext_dining_hall_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_dining_hall_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 20542: AMB гул вентилятора, звон кухонной посуды
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 20543
    "За длинным столом у окна сидела 2B."
    # DOCX 3.0: абзац 20543
    "Перед ней лежала горка очищенной картошки, а на газете у локтя завился первый длинный виток кожуры."
    # DOCX 20544: SHOW 2B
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
    # DOCX 3.0: абзац 20545
    "Заметив меня, она отложила нож."
    # DOCX 3.0: абзац 20546
    ns_twob "Семён?"
    # DOCX 3.0: абзац 20546
    ns_twob "Ты тоже сегодня дежуришь?"
    # DOCX 3.0: абзац 20547
    ns_semyon "Нет."
    # DOCX 3.0: абзац 20547
    ns_semyon "Решил добровольно пополнить ваши ряды."
    # DOCX 3.0: абзац 20548
    ns_twob "Понятно."
    # DOCX 3.0: абзац 20548
    ns_twob "Тогда садись рядом."
    # DOCX 3.0: абзац 20549
    "Я подошёл к глубокой раковине, аккуратно вымыл руки прохладной водой, стараясь не замочить свежую повязку, и вытер пальцы чистым полотенцем, висевшим рядом на гвоздике."
    # DOCX 3.0: абзац 20550
    "Пока я возился с краном, повариха притащила ведро картошки."
    # DOCX 3.0: абзац 20551
    "Опустив тяжёлое ведро прямо возле наших ног, она аккуратно расстелила на столе старую газету, положила второй кухонный нож рядом с ножом 2B и придвинула большую металлическую миску."
    # DOCX 3.0: абзац 20552
    "Повариха" "Очистки сюда, на газету."
    # DOCX 3.0: абзац 20552
    "Повариха" "Картошку в миску."
    # DOCX 3.0: абзац 20552
    "Повариха" "Как закончите — позовите."
    # DOCX 3.0: абзац 20553
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 20554
    "Я придвинул свободный табурет и уселся рядом с 2B."
    # DOCX 3.0: абзац 20555
    "Она взяла следующую картофелину и принялась снимать кожуру."
    # DOCX 3.0: абзац 20556
    "На её работу оказалось даже приятно смотреть."
    # DOCX 3.0: абзац 20557
    "Лезвие двигалось вдоль поверхности почти без остановок."
    # DOCX 3.0: абзац 20557
    "Тонкая кожура спускалась на газету одной непрерывной ровной лентой, а сама картофелина практически не меняла своей первоначальной формы."
    # DOCX 3.0: абзац 20558
    "Когда 2B опустила её в миску, я полез в ведро за своей."
    # DOCX 3.0: абзац 20559
    "Положил картофелину на доску."
    # DOCX 3.0: абзац 20559
    "Левой придерживал, не отрывая запястья от стола, а правой понемногу срезал кожуру."
    # DOCX 3.0: абзац 20560
    "Первая сторона вышла вполне сносно."
    # DOCX 3.0: абзац 20561
    "Со второй пришлось снять побольше."
    # DOCX 3.0: абзац 20562
    "Когда я закончил, на ладони лежал аккуратный кубик со скруглёнными гранями."
    # DOCX 3.0: абзац 20563
    "Я поставил его на газету рядом с очередной картофелиной 2B."
    # DOCX 3.0: абзац 20564
    ns_semyon "Вот."
    # DOCX 3.0: абзац 20564
    ns_semyon "Искусство огранки."
    # DOCX 3.0: абзац 20565
    "Она отложила нож и сравнила оба экземпляра."
    # DOCX 3.0: абзац 20566
    ns_twob "Ты срезал слишком много мякоти."
    # DOCX 3.0: абзац 20567
    ns_semyon "Зато какая геометрия!"
    # DOCX 3.0: абзац 20567
    ns_semyon "Посмотри, её даже на стол поставить можно — никуда не укатится."
    # DOCX 3.0: абзац 20568
    ns_twob "Нам не требуется, чтобы картофель устойчиво стоял на столе."
    # DOCX 3.0: абзац 20569
    ns_semyon "Это всё нож виноват."
    # DOCX 3.0: абзац 20570
    "Я приподнял его и присмотрелся к лезвию."
    # DOCX 3.0: абзац 20571
    ns_semyon "Неудобный какой-то."
    # DOCX 3.0: абзац 20572
    "2B положила свой нож рядом."
    # DOCX 3.0: абзац 20573
    ns_twob "На вид они одинаковые."
    # DOCX 3.0: абзац 20574
    ns_semyon "Значит, попалась особенно неудачная картошка."
    # DOCX 3.0: абзац 20575
    "Она заглянула в ведро."
    # DOCX 3.0: абзац 20576
    ns_twob "Возьми другую."
    # DOCX 3.0: абзац 20577
    "Вот и все мои отговорки."
    # DOCX 3.0: абзац 20578
    "Я закинул свой шедевр в миску и выудил новую картофелину."
    # DOCX 3.0: абзац 20579
    "Теперь старался не спешить."
    # DOCX 3.0: абзац 20579
    "Но когда пришлось провернуть её в левой ладони, у запястья неприятно потянуло."
    # DOCX 3.0: абзац 20580
    "Я отложил нож и пошевелил пальцами."
    # DOCX 3.0: абзац 20581
    "2B сразу заметила паузу."
    # DOCX 3.0: абзац 20582
    ns_twob "Рука беспокоит?"
    # DOCX 3.0: абзац 20583
    ns_semyon "Немного."
    # DOCX 3.0: абзац 20583
    ns_semyon "Когда поворачиваю картошку — тянет."
    # DOCX 3.0: абзац 20584
    "Она положила свою на газету."
    # DOCX 3.0: абзац 20585
    ns_twob "Можно посмотреть?"
    # DOCX 3.0: абзац 20586
    "Я протянул ей левое предплечье."
    # DOCX 3.0: абзац 20587
    "Она внимательно наклонилась ближе к свету от окна, бережно придерживая мою руку."
    # DOCX 3.0: абзац 20587
    "Один край бинта слегка завернулся вверх, но основной узел держался вполне крепко."
    # DOCX 3.0: абзац 20588
    ns_twob "Повязка целая."
    # DOCX 3.0: абзац 20588
    ns_twob "Просто тебе приходится слишком сильно сжимать картофель."
    # DOCX 3.0: абзац 20589
    ns_semyon "Иначе он выскальзывает."
    # DOCX 3.0: абзац 20590
    "2B взяла оба ножа и поднесла их к окну."
    # DOCX 3.0: абзац 20591
    "Несколько секунд изучала лезвия сбоку, а потом протянула мне свой рукояткой вперёд."
    # DOCX 3.0: абзац 20592
    ns_twob "Попробуй этим."
    # DOCX 3.0: абзац 20592
    ns_twob "Лезвие тоньше."
    # DOCX 3.0: абзац 20592
    ns_twob "Не придётся так давить."
    # DOCX 3.0: абзац 20593
    "Я взял нож и подцепил кожуру."
    # DOCX 3.0: абзац 20594
    "И правда — дело пошло заметно легче."
    # DOCX 3.0: абзац 20595
    ns_semyon "А ведь говорил, что нож виноват!"
    # DOCX 3.0: абзац 20596
    "2B забрала второй."
    # DOCX 3.0: абзац 20597
    ns_twob "Это не объясняет форму первой картофелины."
    # DOCX 3.0: абзац 20598
    ns_semyon "Строгий из тебя получился бы завхоз."
    # DOCX 3.0: абзац 20599
    ns_twob "Я дежурная."
    # DOCX 3.0: абзац 20600
    ns_semyon "Что, даже художественные отступления от рецептуры под запретом?"
    # DOCX 3.0: абзац 20601
    "Она взяла картофелину и снова принялась чистить."
    # DOCX 3.0: абзац 20602
    ns_twob "Желательно без них."
    # DOCX 3.0: абзац 20603
    "Я рассмеялся и вернулся к ведру."
    # DOCX 20604: Пауза
    # DOCX 20605: SFX ровный гул кухонного вентилятора
    # DOCX 3.0: абзац 20606
    "Повариха то и дело подходила к плите, переставляла кастрюли и заглядывала в большие металлические миски."
    # DOCX 3.0: абзац 20607
    "Мы с 2B понемногу добрались до дна ведра."
    # DOCX 3.0: абзац 20608
    "Время от времени я поглядывал на её быстрые руки, стараясь в точности повторить движения."
    # DOCX 3.0: абзац 20608
    "Получалось уже заметно приличнее, хотя до такой же непрерывной ленты кожуры мне было ещё очень далеко."
    # DOCX 3.0: абзац 20609
    "Очередную картофелину я опустил в миску и легонько толкнул пальцем."
    # DOCX 3.0: абзац 20610
    "Она покатилась."
    # DOCX 3.0: абзац 20611
    ns_semyon "Смотри."
    # DOCX 3.0: абзац 20611
    ns_semyon "Уже круглая."
    # DOCX 3.0: абзац 20612
    "2B проследила за ней взглядом."
    # DOCX 3.0: абзац 20613
    ns_twob "Значительно лучше."
    # DOCX 3.0: абзац 20614
    ns_semyon "Приятно слышать."
    # DOCX 3.0: абзац 20614
    ns_semyon "Чувствую, к концу смены дорасту до должности младшего картофелечистильщика."
    # DOCX 3.0: абзац 20615
    "Она улыбнулась и достала со дна последнюю картофелину."
    # DOCX 3.0: абзац 20616
    "Я сгрёб рассыпанные очистки на середину газеты."
    # DOCX 3.0: абзац 20617
    "Закончив, 2B положила картофелину в миску."
    # DOCX 3.0: абзац 20618
    ns_twob "Всё."
    # DOCX 3.0: абзац 20619
    ns_semyon "Даже не верится."
    # DOCX 3.0: абзац 20620
    "Я приподнял пустое ведро за дужку и заглянул внутрь."
    # DOCX 3.0: абзац 20621
    "Услышав нас, подошла повариха."
    # DOCX 3.0: абзац 20622
    "Повариха" "Закончили?"
    # DOCX 3.0: абзац 20623
    ns_twob "Да."
    # DOCX 3.0: абзац 20624
    "Повариха оглядела миску."
    # DOCX 3.0: абзац 20625
    "На глаза ей тут же попался мой первый кубик."
    # DOCX 3.0: абзац 20626
    "Она вытащила его, подняла повыше к свету и недоверчиво повертела в пальцах, рассматривая ровные срезанные грани."
    # DOCX 3.0: абзац 20627
    "Повариха" "А это кто так постарался?"
    # DOCX 3.0: абзац 20628
    "Я скосил глаза на 2B."
    # DOCX 3.0: абзац 20629
    "Та с абсолютно невозмутимым видом складывала ножи возле газеты."
    # DOCX 3.0: абзац 20630
    ns_semyon "Экспериментальный образец."
    # DOCX 3.0: абзац 20631
    "Повариха" "Больше не экспериментируй."
    # DOCX 3.0: абзац 20631
    "Повариха" "Картошку жалко."
    # DOCX 3.0: абзац 20632
    ns_semyon "Принято."
    # DOCX 3.0: абзац 20633
    "2B отвернулась к окну, но улыбку я всё-таки успел поймать."
    # DOCX 3.0: абзац 20634
    "Повариха унесла миску к раковине, а мы свернули газету с очистками и отправили в бак для отходов."
    # DOCX 3.0: абзац 20635
    "Ножи я отнёс в мойку, 2B задвинула пустое ведро под стол."
    # DOCX 3.0: абзац 20636
    ns_semyon "Ну что, теперь свободны?"
    # DOCX 3.0: абзац 20637
    "Повариха" "Погодите."
    # DOCX 3.0: абзац 20637
    "Повариха" "Раз уж тут — помогите ещё немного."
    # DOCX 3.0: абзац 20638
    "Она показала на большой металлический бак у плиты."
    # DOCX 3.0: абзац 20639
    "Повариха" "Кисель в зал отнесите."
    # DOCX 3.0: абзац 20639
    "Повариха" "И столы протрите, пока народ к ужину не набежал."
    # DOCX 3.0: абзац 20640
    "Я подошёл к баку."
    # DOCX 3.0: абзац 20641
    "Под крышкой блестело густое варево, от которого ещё шёл лёгкий пар."
    # DOCX 3.0: абзац 20642
    "Я взялся правой рукой за тёплую дужку."
    # DOCX 3.0: абзац 20643
    ns_twob "Семён, подожди."
    # DOCX 3.0: абзац 20644
    "Я остановился, не поднимая бак."
    # DOCX 3.0: абзац 20645
    ns_semyon "Что?"
    # DOCX 3.0: абзац 20646
    "2B шагнула с другой стороны и сдвинула крышку."
    # DOCX 3.0: абзац 20647
    ns_twob "Он почти полный."
    # DOCX 3.0: абзац 20647
    ns_twob "Одной рукой нести неудобно."
    # DOCX 3.0: абзац 20647
    ns_twob "Если наклонится — придётся подхватывать левой."
    # DOCX 3.0: абзац 20648
    "Я глянул на повязку."
    # DOCX 3.0: абзац 20649
    ns_semyon "Можно попробовать не наклонять."
    # DOCX 3.0: абзац 20650
    ns_twob "А если не выйдет?"
    # DOCX 3.0: абзац 20651
    "Я слишком живо представил себе, как буду объяснять Пополе в медпункте, откуда поверх чистого бинта у меня внезапно взялся ещё и липкий слой густого киселя."
    # DOCX 3.0: абзац 20652
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 20652
    ns_semyon "Убедила."
    # DOCX 3.0: абзац 20653
    "Я отпустил дужку."
    # DOCX 3.0: абзац 20654
    "2B взялась за бак обеими руками."
    # DOCX 3.0: абзац 20655
    ns_twob "Лучше займись столами."
    # DOCX 3.0: абзац 20656
    ns_semyon "Только не говори, что тряпка тоже опасный предмет."
    # DOCX 3.0: абзац 20657
    ns_twob "Если не станешь мочить повязку — не опасный."
    # DOCX 3.0: абзац 20658
    "Она подняла бак и пошла в раздаточный зал."
    # DOCX 3.0: абзац 20659
    "Я взял с подоконника чистую тряпку, намочил под краном и отжал правой рукой, прижимая к стенке раковины."
    # DOCX 20660: SFX вода стекает с тряпки в раковину
    # DOCX 20661: Пауза
    # DOCX 20662: BG интерьер столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_day', 'int_dining_hall_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_dining_hall_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_dining_hall_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 20662: AMB гул вентилятора со стороны кухни, редкий звон посуды
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 20663
    "Без пионеров столовая казалась непривычно просторной."
    # DOCX 3.0: абзац 20664
    "2B опустила бак на металлический прилавок у раздачи и поправила крышку."
    # DOCX 3.0: абзац 20665
    "Я подошёл к ближайшему столу."
    # DOCX 3.0: абзац 20666
    "На гладкой столешнице остались засохшие липкие капли компота и несколько разбросанных хлебных крошек."
    # DOCX 3.0: абзац 20667
    "Крошки ушли быстро, а вот одну особенно въевшуюся каплю пришлось тереть несколько раз."
    # DOCX 3.0: абзац 20668
    "2B подошла ближе."
    # DOCX 3.0: абзац 20669
    ns_twob "Тут ещё пятно осталось."
    # DOCX 3.0: абзац 20670
    ns_semyon "Вижу."
    # DOCX 3.0: абзац 20670
    ns_semyon "Похоже, успело оформить постоянную прописку."
    # DOCX 3.0: абзац 20671
    "Я ещё раз прошёлся по нему тряпкой."
    # DOCX 3.0: абзац 20672
    "Пятно наконец сдалось."
    # DOCX 3.0: абзац 20673
    ns_semyon "Всё."
    # DOCX 3.0: абзац 20673
    ns_semyon "Выселил."
    # DOCX 3.0: абзац 20674
    "2B провела пальцем по сухому краю."
    # DOCX 3.0: абзац 20675
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 20676
    "Пока я дотирал последний свободный стол у окна, она молча прошлась по проходу и аккуратно выровняла несколько криво отодвинутых деревянных стульев."
    # DOCX 3.0: абзац 20677
    "Закончив, я вернулся на кухню, тщательно сполоснул тряпку под холодной струёй, отжал правой рукой и аккуратно повесил сушиться возле самого окна, откуда брал."
    # DOCX 3.0: абзац 20678
    "Повариха уже сняла крышку с бака."
    # DOCX 3.0: абзац 20679
    "Повариха" "Кисель попробуете?"
    # DOCX 3.0: абзац 20679
    "Повариха" "Надо проверить, не густоват ли."
    # DOCX 3.0: абзац 20680
    "Она налила две кружки и выставила на край раздаточного окна."
    # DOCX 3.0: абзац 20681
    ns_semyon "Вот это я понимаю."
    # DOCX 3.0: абзац 20681
    ns_semyon "Правильная организация труда."
    # DOCX 3.0: абзац 20682
    "Я забрал свою правой рукой, 2B взяла вторую."
    # DOCX 3.0: абзац 20683
    "Мы отошли к ближайшему свободному столу в стороне от раздаточного окна и остановились рядом."
    # DOCX 3.0: абзац 20684
    "Сверху на киселе уже успела натянуться тонкая плёнка."
    # DOCX 3.0: абзац 20685
    "Я наклонил кружку."
    # DOCX 3.0: абзац 20686
    "Плёнка сморщилась, но с места не сдвинулась."
    # DOCX 3.0: абзац 20687
    "2B заглянула в мою кружку."
    # DOCX 3.0: абзац 20688
    ns_twob "Уже корка."
    # DOCX 3.0: абзац 20689
    ns_semyon "Пенка."
    # DOCX 3.0: абзац 20689
    ns_semyon "Некоторые, между прочим, её даже любят."
    # DOCX 3.0: абзац 20690
    "Она внимательно изучила свой кисель."
    # DOCX 3.0: абзац 20691
    ns_twob "Выглядит как ошибка рецептуры."
    # DOCX 3.0: абзац 20692
    ns_semyon "Не исключено."
    # DOCX 3.0: абзац 20692
    ns_semyon "Но в советской столовой такие особенности идут в базовой комплектации."
    # DOCX 3.0: абзац 20693
    "2B осторожно наклонила кружку и отпила."
    # DOCX 3.0: абзац 20694
    "Я тоже попробовал."
    # DOCX 3.0: абзац 20695
    "Кисель оказался густым, но вполне себе вкусным."
    # DOCX 3.0: абзац 20696
    ns_semyon "Ну как?"
    # DOCX 3.0: абзац 20697
    ns_twob "Неплохо."
    # DOCX 3.0: абзац 20698
    "Она снова отпила."
    # DOCX 3.0: абзац 20699
    "А потом, вместо того чтобы сразу унести кружку, отодвинула стул и села."
    # DOCX 3.0: абзац 20700
    "Я сел напротив."
    # DOCX 3.0: абзац 20701
    "2B какое-то время сосредоточенно разглядывала морщинистую плёнку, затянувшую поверхность оставшегося в кружке киселя."
    # DOCX 3.0: абзац 20702
    "Потом осторожно покачала её, глядя, как та сбивается к одному краю."
    # DOCX 3.0: абзац 20703
    ns_semyon "Ты чего?"
    # DOCX 3.0: абзац 20704
    ns_twob "Пытаюсь выпить так, чтобы она осталась на дне."
    # DOCX 3.0: абзац 20705
    "Я глянул в свою кружку."
    # DOCX 3.0: абзац 20706
    ns_semyon "Достойная задача."
    # DOCX 3.0: абзац 20706
    ns_semyon "Мне ещё в детстве ни разу не удавалось её решить."
    # DOCX 3.0: абзац 20707
    "Она сделала ещё один глоток."
    # DOCX 3.0: абзац 20708
    "Плёнка благополучно соскользнула с края."
    # DOCX 3.0: абзац 20709
    "2B поморщилась."
    # DOCX 3.0: абзац 20710
    ns_semyon "Не вышло?"
    # DOCX 3.0: абзац 20711
    ns_twob "Нет."
    # DOCX 3.0: абзац 20712
    "Я рассмеялся."
    # DOCX 3.0: абзац 20713
    "Она посмотрела на меня и сама негромко рассмеялась."
    # DOCX 20714: Пауза
    # DOCX 3.0: абзац 20715
    "Допив густой остывший кисель, мы оба поднялись и отнесли пустые кружки обратно на раздаточный стол кухни."
    # DOCX 3.0: абзац 20716
    "Повариха забрала их и окинула взглядом зал."
    # DOCX 3.0: абзац 20717
    "Повариха" "Спасибо, ребята."
    # DOCX 3.0: абзац 20717
    "Повариха" "Дальше сами справимся."
    # DOCX 3.0: абзац 20717
    "Повариха" "Идите отдыхайте."
    # DOCX 3.0: абзац 20718
    ns_semyon "Обращайтесь."
    # DOCX 3.0: абзац 20718
    ns_semyon "Только в следующий раз дайте что-нибудь попроще картошки."
    # DOCX 3.0: абзац 20719
    "Повариха" "Свёклу чистить будешь."
    # DOCX 3.0: абзац 20720
    ns_semyon "Всё, молчу."
    # DOCX 3.0: абзац 20721
    "2B придержала дверь, пропуская меня наружу."
    # DOCX 20722: BG кухонное крыльцо столовой, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_dining_kitchen_porch_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_dining_kitchen_porch_day')
    show ns_d1_bg v611_ext_ns_dining_kitchen_porch_day zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 20722: AMB шелест листвы, голоса пионеров вдали
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 20723
    "После душной кухни на крыльце было хорошо."
    # DOCX 3.0: абзац 20724
    "Я задержался на верхней ступеньке и расправил левую руку."
    # DOCX 3.0: абзац 20724
    "2B встала рядом, пока дверная пружина тянула створку обратно."
    # DOCX 3.0: абзац 20725
    "Рядом со столовой начиналась узкая боковая тропинка, которая огибала длинное здание кухни и тихо уходила дальше, вдоль старого лагерного забора."
    # DOCX 3.0: абзац 20726
    "2B посмотрела в ту сторону, потом повернулась ко мне."
    # DOCX 3.0: абзац 20727
    ns_twob "Семён, у тебя ещё есть свободное время?"
    # DOCX 3.0: абзац 20728
    ns_semyon "До ужина — сколько угодно."
    # DOCX 3.0: абзац 20728
    ns_semyon "А что?"
    # DOCX 3.0: абзац 20729
    ns_twob "Предлагаю пройтись вдоль забора."
    # DOCX 3.0: абзац 20729
    ns_twob "По разрешённому участку."
    # DOCX 3.0: абзац 20729
    ns_twob "Ты не против?"
    jump ns_lit_d4_b2b
