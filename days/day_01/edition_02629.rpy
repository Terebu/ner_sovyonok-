# -*- coding: utf-8 -*-
label ns_ed_1_02629:
    pass
    $ save_name = "Сцена 3. Полдник"
    $ ns_d1_scene_name = "Сцена 3. Полдник"
    $ ns_v611_scene = "Сцена 3. Полдник"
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
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 3943: Переход: мягкое затемнение
    # DOCX служебная ремарка, абзац 3945: Фон: ext_washstand_day — лагерные умывальники, солнечный день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 3946: Звук: шум воды из крана
    # DOCX 3.0: абзац 3947
    "После пересадки первым делом пришлось отмываться."
    # DOCX 3.0: абзац 3948
    "Земля въелась под ногти так основательно, будто я не четыре горшка пересадил, а вскопал пол-огорода голыми руками."
    # DOCX 3.0: абзац 3949
    "Хорошо, что умывальники оказались в двух шагах."
    # DOCX 3.0: абзац 3950
    "Я с мылом оттёр ладони, поскрёб под ногтями, потом сполоснул лицо прохладной водой из крана — сразу стало полегче дышать."
    # DOCX 3.0: абзац 3951
    "Рядом 6O так же сосредоточенно отмывала запястья, проверяя, не осталось ли тёмных полосок на манжетах пионерской рубашки."
    # DOCX служебная ремарка, абзац 3952: Спрайт: 6O — встряхивает руки, улыбается
    # DOCX 3.0: абзац 3953
    "Она вытерла пальцы о полотенце и бодро глянула на меня."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 3954
    ns_sixo "Ну что, теперь можно и подкрепиться!"
    # DOCX 3.0: абзац 3955
    ns_semyon "Полностью поддерживаю."
    # DOCX 3.0: абзац 3955
    ns_semyon "После трудового подвига даже обычный полдник звучит как банкет."
    # DOCX служебная ремарка, абзац 3956: Фон: ext_road_day — дорожка к столовой, жаркий день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 3957: Музыка: лёгкая дневная тема БЛ
    # DOCX 3.0: абзац 3958
    "Мы пошли в сторону столовой."
    # DOCX 3.0: абзац 3959
    "К этому часу жара окончательно прогрела дорожки — воздух над песком стоял плотный и неподвижный, и только под соснами дышалось легче."
    # DOCX 3.0: абзац 3960
    "Правда, чем ближе мы подходили к столовой, тем быстрее жара отходила на второй план."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3961
    ns_sixo "Хоть бы сегодня были булочки!"
    # DOCX 3.0: абзац 3962
    ns_semyon "А вчера чем кормили?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3963
    ns_sixo "Печеньем."
    # DOCX 3.0: абзац 3963
    ns_sixo "Тоже вкусно, но булочки в сто раз лучше."
    # DOCX 3.0: абзац 3964
    "Она сказала это так серьёзно, будто от ассортимента на раздаче зависел исход всей смены."
    # DOCX 3.0: абзац 3965
    ns_semyon "Тогда держим кулаки, чтобы повара не подвели."
    # DOCX служебная ремарка, абзац 3966: Фон: int_dining_hall_day — столовая днём (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 3967: Звук: скрип двери, гул голосов, звон посуды
    # DOCX 3.0: абзац 3968
    "6O первой взбежала по ступенькам и толкнула дверь."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 3969
    "Внутри оказалось заметно прохладнее, чем на улице."
    # DOCX 3.0: абзац 3970
    "Столовая шумела голосами пионеров, звоном стаканов и стуком стульев, и после пары часов на солнцепёке это место казалось настоящим спасением."
    # DOCX 3.0: абзац 3971
    "На раздаче действительно лежали румяные булочки, а рядом выстроились стаканы с компотом."
    # DOCX 3.0: абзац 3972
    "От свежей выпечки тянуло тёплым сладковатым запахом ванили."
    # DOCX служебная ремарка, абзац 3973: Спрайт: 6O — радостная, оборачивается с подносом
    # LIT3: physical entrance/return at source paragraph 3974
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
    # DOCX 3.0: абзац 3974
    ns_sixo "Есть!"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3974
    ns_sixo "Повезло!"
    # DOCX 3.0: абзац 3975
    ns_semyon "Поздравляю."
    # DOCX 3.0: абзац 3975
    ns_semyon "День официально спасён."
    # DOCX 3.0: абзац 3976
    "Мы забрали свои порции и сели за свободный столик у окна."
    # DOCX 3.0: абзац 3977
    "Я поставил компот рядом с тарелкой и взял булочку — она ещё была тёплой."
    # DOCX 3.0: абзац 3978
    "Стоило отломить кусок, как внутри показалось густое яблочное повидло."
    # DOCX 3.0: абзац 3979
    "6O к этому моменту уже успела откусить свою."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3980
    ns_sixo "М-м!"
    # DOCX 3.0: абзац 3980
    ns_sixo "Они ещё горячие!"
    # DOCX 3.0: абзац 3981
    "Я тоже откусил."
    # DOCX 3.0: абзац 3982
    "Вообще я не из тех, кто готов расписывать в красках вкус обычной столовской булки, но тут пришлось признать — тесто вышло мягким и на удивление удачным."
    # DOCX 3.0: абзац 3983
    ns_semyon "Ладно, беру слова назад."
    # DOCX 3.0: абзац 3983
    ns_semyon "Выпечка здесь и правда на уровне."
    # DOCX 3.0: абзац 3984
    "6O заглянула внутрь своей булочки."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3985
    ns_sixo "Ой, там ещё и повидло!"
    # DOCX 3.0: абзац 3986
    ns_semyon "Ты их раньше не пробовала, что ли?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3987
    ns_sixo "Именно с такой начинкой — нет."
    # DOCX 3.0: абзац 3988
    "Она аккуратно повернула булочку, чтобы повидло не капнуло на скатерть, и посмотрела на меня."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3989
    ns_sixo "А у тебя дома часто пекут?"
    # DOCX 3.0: абзац 3990
    "Я задумался."
    # DOCX 3.0: абзац 3991
    "Если честно, домашние пироги в моей прошлой жизни случались примерно так же часто, как солнечные затмения."
    # DOCX 3.0: абзац 3992
    "Обычно всё упиралось в то, что после работы проще зайти в ближайшую булочную или супермаркет, чем возиться с мукой и духовкой."
    # DOCX 3.0: абзац 3993
    ns_semyon "У меня дома выпечка в основном водится в магазине через дорогу."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 3994
    ns_sixo "А сам готовить умеешь?"
    # DOCX 3.0: абзац 3995
    ns_semyon "В пределах выживания."
    # DOCX 3.0: абзац 3995
    ns_semyon "Яичница, пельмени, макароны."
    # DOCX 3.0: абзац 3995
    ns_semyon "Иногда даже получается не сжечь сковородку."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    # DOCX служебная ремарка, абзац 3996: Спрайт: 6O — смеётся
    # DOCX 3.0: абзац 3997
    ns_sixo "А печь когда-нибудь пробовал?"
    # DOCX 3.0: абзац 3998
    ns_semyon "Нет."
    # DOCX 3.0: абзац 3998
    ns_semyon "С тестом у меня отношения строго потребительские: оно печётся без меня, я его ем."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3999
    "6O рассмеялась и посмотрела на оставшуюся половину булочки с таким сосредоточенным видом, будто пыталась прикинуть рецепт на глаз."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4000
    ns_sixo "А я бы попробовала."
    # DOCX 3.0: абзац 4000
    ns_sixo "Удивительно же — обычная мука, вода, сахар, а выходит такая вкуснятина."
    # DOCX 3.0: абзац 4001
    ns_semyon "Если когда-нибудь решишься на эксперимент, зови."
    # DOCX 3.0: абзац 4001
    ns_semyon "Повар из меня никакой, зато дегустатор первоклассный."
    # DOCX 3.0: абзац 4002
    ns_sixo "Замётано!"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4003
    "Я сделал глоток компота."
    # DOCX 3.0: абзац 4004
    "Вот так без лишних усилий можно обеспечить себе дополнительный паёк до конца смены."
    # DOCX 3.0: абзац 4005
    "Главное — вовремя предложить свою кандидатуру."
    # DOCX 3.0: абзац 4006
    "6O тем временем доела булочку и аккуратно смахнула крошки на тарелку."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4007
    ns_sixo "Ну что, двинули в библиотеку?"
    # DOCX 3.0: абзац 4008
    ns_semyon "Пошли, пока ты по дороге ещё три неотложных дела не придумала."
    # DOCX 3.0: абзац 4009
    "Она засмеялась и встала из-за стола."
    # DOCX 3.0: абзац 4010
    "Мы отнесли посуду на стойку и вышли обратно на солнце."
    jump ns_ed_1_02672
