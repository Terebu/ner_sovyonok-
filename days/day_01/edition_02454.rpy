# -*- coding: utf-8 -*-
label ns_ed_1_02454:
    pass
    $ save_name = "Сцена 5. Обратно в лагерь"
    $ ns_d1_scene_name = "Сцена 5. Обратно в лагерь"
    $ ns_v611_scene = "Сцена 5. Обратно в лагерь"
    # Музыкальный акцент: Возврат с озера завершает подложку прогулки.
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
    # DOCX служебная ремарка, абзац 3712: Спрайт: 2B смотрит на наручные часы — снова становится собранной
    # DOCX 3.0: абзац 3713
    "2B подняла руку и глянула на часы."
    # DOCX 3.0: абзац 3714
    "Мгновенно выпрямилась — спокойное расслабление у воды сразу сменилось привычной собранностью."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3715
    ns_twob "Скоро пора возвращаться."
    # DOCX 3.0: абзац 3716
    ns_semyon "Уже?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3717
    ns_twob "Через несколько минут мне нужно зайти к командующей."
    # DOCX 3.0: абзац 3718
    "Я глянул на солнце."
    # DOCX 3.0: абзац 3720
    "Когда мы выходили из столовой, казалось, что до полдника ещё вечность, а на деле мы простояли у озера почти час."
    # DOCX 3.0: абзац 3721
    ns_semyon "Ладно, пошли."
    # DOCX 3.0: абзац 3721
    ns_semyon "Одному мне тут всё равно делать нечего."
    # DOCX 3.0: абзац 3722
    "2B кивнула, и мы двинулись обратно."
    # DOCX служебная ремарка, абзац 3723: Переход: dissolve
    # DOCX служебная ремарка, абзац 3724: Фон: ext_path_day — дорожка от лодочной станции обратно к площади, день (стандартный фон БЛ)
    # DOCX 3.0: абзац 3725
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3726
    "Хорошее место, надо будет сюда ещё заглянуть."
    # DOCX 3.0: абзац 3727
    # LIT31: redundant observation omitted.
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path2_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 3729
    "На обратном пути у края тропинки мне попался ещё один отличный плоский камень."
    # DOCX 3.0: абзац 3730
    "Я притормозил, наклонился и сунул его в карман."
    # DOCX 3.0: абзац 3733
    ns_semyon "Кстати, если ещё захочешь сюда выбраться — зови."
    # DOCX 3.0: абзац 3734
    "2B повернула голову."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3735
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 3736
    ns_semyon "Только в следующий раз придумаем что-нибудь другое."
    # DOCX 3.0: абзац 3736
    ns_semyon "А то с такими темпами мне скоро придётся записываться к тебе на тренировки."
    # DOCX 3.0: абзац 3737
    "2B посмотрела на меня совершенно серьёзно."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3738
    ns_twob "Тогда тебе стоит больше практиковаться."
    # DOCX 3.0: абзац 3739
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3740
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3741
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3741
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3742
    ns_semyon "Уже и здесь требуют повышать квалификацию."
    # DOCX 3.0: абзац 3743
    # LIT31: redundant observation omitted.
    # DOCX служебная ремарка, абзац 3744: Переход: dissolve
    # DOCX служебная ремарка, абзац 3745: Фон: ext_square_day — центральная площадь у памятника Генде, солнечный день (стандартный фон БЛ)
    # DOCX 3.0: абзац 3746
    "Вскоре деревья расступились, и мы снова вышли на площадь."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 3747
    "Возле памятника 2B остановилась."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3748
    ns_twob "Мне к командующей."
    # DOCX 3.0: абзац 3749
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 3749
    ns_semyon "До встречи."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3750
    ns_twob "До встречи, Семён."
    # DOCX служебная ремарка, абзац 3751: Спрайт: 2B поворачивается и уходит по дорожке к домику Белой
    # DOCX 3.0: абзац 3752
    "Она развернулась и пошла в сторону жилых домиков."
    hide ns_d1_twob
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 3753
    "Я немного постоял на месте, глядя ей вслед."
    # DOCX 3.0: абзац 3754
    "Надо же, я думал, через пять минут попросит меня не мешать."
    # DOCX 3.0: абзац 3758
    "И всё-таки странная она."
    # DOCX 3.0: абзац 3758
    "Стоит посмотреть на часы — сразу будто другой человек."
    # DOCX 3.0: абзац 3759
    "А с камнями повезло."
    # DOCX 3.0: абзац 3759
    "Надо же, как она смеялась."
    # DOCX 3.0: абзац 3759
    "Я бы утром не поверил."
    # DOCX 3.0: абзац 3760
    "Я оглядел площадь и пошёл к ближайшей свободной скамейке в тени."
    # DOCX 3.0: абзац 3761
    "До полдника ещё оставалось время."
    # DOCX 3.0: абзац 3762
    "В кармане звякнул о ключ плоский камешек, поднятый на обратном пути."
    # DOCX 3.0: абзац 3763
    "Я вытащил его, покрутил в пальцах и оставил на краю скамейки — пусть лежит, вдруг ещё пригодится."
    jump ns_ed_1_02492
