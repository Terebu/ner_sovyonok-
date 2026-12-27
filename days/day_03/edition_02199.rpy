# -*- coding: utf-8 -*-
label ns_ed_3_02199:
    pass
    $ save_name = "Слияние веток"
    $ ns_d1_scene_name = "Слияние веток"
    $ ns_v611_scene = "Слияние веток"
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
    # DOCX служебная ремарка, абзац 12364: Пауза
    # DOCX 3.0: абзац 12365
    "21O разделила приготовленные сборники на пару небольших стопок."
    # DOCX 3.0: абзац 12366
    "Первый том она бережно уложила сверху на книги для чтения вслух."
    # DOCX 3.0: абзац 12367
    "Второй лёг к изданиям для свободного просмотра."
    # DOCX 3.0: абзац 12368
    ns_semyon "Всё это несём под навес мастерской?"
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12369
    ns_twentyone "Да."
    # DOCX 3.0: абзац 12369
    ns_twentyone "9S ещё утром расчистил там стол."
    # DOCX 3.0: абзац 12370
    "Она отложила четыре книги, включая оба тома."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12371
    ns_twentyone "Донесёшь эти?"
    # DOCX 3.0: абзац 12371
    ns_twentyone "Остальные я заберу сама, заодно прихвачу журнал выдачи."
    # DOCX 3.0: абзац 12372
    "Я переложил стопку так, чтобы подклеенный первый том оказался самым верхним и на него ничего не давило."
    # DOCX 3.0: абзац 12373
    ns_semyon "Куда именно складывать?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12374
    ns_twentyone "На чистый стол у стены под навесом, подальше от инструментов."
    # DOCX 3.0: абзац 12374
    ns_twentyone "Если встретишь 9S, предупреди его."
    # DOCX 3.0: абзац 12375
    ns_semyon "Сделаю."
    # DOCX 3.0: абзац 12376
    "Она положила поверх верхней обложки лист с выписанными названиями."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12377
    ns_twentyone "И этот список оставь рядом, пожалуйста."
    # DOCX 3.0: абзац 12378
    "Я прижал бумагу ладонью."
    # DOCX 3.0: абзац 12379
    ns_semyon "Доставим в лучшем виде."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12380
    "21O улыбнулась и придержала передо мной дверь."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12381
    ns_twentyone "Спасибо за помощь, Семён."
    # DOCX 3.0: абзац 12382
    ns_semyon "Всегда пожалуйста."
    # DOCX 3.0: абзац 12382
    ns_semyon "Увидимся вечером."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12383
    ns_twentyone "До вечера."
    hide ns_ed_frame
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 12384: Переход: библиотека -> дорожка -> навес мастерской — ext_clubs_day
    # DOCX 3.0: абзац 12385
    "Выйдя с крыльца, я перехватил стопку поудобнее и зашагал к мастерской."
    # DOCX 3.0: абзац 12386
    "После прохладной библиотеки уличное солнце ударило в глаза особенно ярко."
    # DOCX 3.0: абзац 12387
    "Ветерок пару раз норовил сдуть верхний лист, так что всю дорогу мне пришлось прижимать его большим пальцем."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg04_workshop_awning_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 12388
    "Под навесом мастерской и правда стоял свободный стол."
    # DOCX 3.0: абзац 12389
    "На дальнем краю лежали инструменты и деревянные заготовки, но часть у стены была аккуратно расчищена."
    # DOCX 3.0: абзац 12390
    "Из открытой двери выглянул Девятка."
    # DOCX служебная ремарка, абзац 12391: Спрайт: 9S — приветливая улыбка
    # DOCX 3.0: абзац 12392
    "Увидев меня с книгами, он сразу подошёл."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 12393
    ns_nines "О, это уже на вечерние чтения?"
    # DOCX 3.0: абзац 12394
    ns_semyon "Ага."
    # DOCX 3.0: абзац 12394
    ns_semyon "21O попросила пристроить под навес."
    # DOCX 3.0: абзац 12395
    "Он показал на свободный участок стола."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 12396
    ns_nines "Ставь прямо сюда, я специально место подготовил."
    # DOCX 3.0: абзац 12397
    "Я осторожно опустил стопку на доски."
    # DOCX 3.0: абзац 12398
    "Сняв сверху лист со списком, разложил оба тома рядом, а остальные сборники сложил аккуратной горкой сбоку."
    # DOCX 3.0: абзац 12399
    "Край списка прижал углом одной из книг, чтобы его не унесло порывом ветра."
    # DOCX 3.0: абзац 12400
    ns_semyon "Вот эти — читать вслух, а второй том — чтобы ребята могли сами полистать."
    # DOCX 3.0: абзац 12400
    ns_semyon "Остальное 21O принесёт сама."
    # DOCX 3.0: абзац 12401
    "Девятка пробежал глазами по списку."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 12402
    ns_nines "Понял."
    # DOCX 3.0: абзац 12402
    ns_nines "Тогда больше ничего на этот край стола класть не буду."
    # DOCX 3.0: абзац 12403
    "Он сразу отодвинул пустую коробку подальше к краю."
    # DOCX 3.0: абзац 12404
    "Я на всякий случай проверил подклеенный том: обложка лежала ровно, сверху на неё ничего не давило."
    # DOCX 3.0: абзац 12405
    ns_semyon "Всё, груз сдан."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 12406
    ns_nines "Спасибо!"
    # DOCX 3.0: абзац 12407
    ns_semyon "Тогда до вечера."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 12408
    ns_nines "Ага!"
    # DOCX 3.0: абзац 12409
    "Он скрылся обратно в мастерской."
    # DOCX служебная ремарка, абзац 12410: Спрайт: 9S уходит
    # DOCX 3.0: абзац 12411
    "Я вышел из-под навеса и глянул на часы."
    # DOCX 3.0: абзац 12412
    "До ужина оставалось ещё немного времени, но возвращаться в библиотеку не требовалось — вторую партию 21O заберёт сама."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 12413
    "Я свернул на главную аллею к площади."
    # DOCX 3.0: абзац 12414
    "Руки наконец были свободны."
    # DOCX 3.0: абзац 12415
    "Интересно всё-таки, какие рассказы ребята выберут для вечерних чтений?"
    # DOCX 3.0: абзац 12416
    "Ещё вчера меня волновало только одно — хватит ли всем зрителям скамеек, а сегодня уже по-настоящему хотелось послушать, что именно прозвучит со сцены."
    # DOCX 3.0: абзац 12417
    "Пожалуй, появился ещё один хороший повод прийти вечером на эстраду."
    jump ns_ed_3_03008
    jump ns_ed_3_02250
