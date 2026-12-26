# -*- coding: utf-8 -*-
label ns_ed_3_00622:
    pass
    $ save_name = "D3-02A — В проходе не стоять"
    $ ns_d1_scene_name = "D3-02A — В проходе не стоять"
    $ ns_v611_scene = "D3-02A"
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
    $ ns_play_music('so_good_to_be_careless', fadein=1.5, loop=True)
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 10397: Локация: эстрада, утро — ext_stage_normal_day / Музыка: живая дневная лагерная тема — peaceful_day / Звук: глухой стук передвигаемых скамеек, негромкие голоса пионеров
    # DOCX 3.0: абзац 10398
    "Я уже собирался тихонько ретироваться, когда со стороны первого ряда меня окликнула A2."
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 10399: Спрайт: A2 — пионерская форма, без повязки, деловое собранное выражение
    # DOCX 3.0: абзац 10400
    ns_a2 "Семён, стул у стены — твоя работа?"
    # DOCX 3.0: абзац 10401
    "Я обернулся и кивнул на только что поставленный стул."
    # DOCX 3.0: абзац 10402
    ns_semyon "Мой."
    # DOCX 3.0: абзац 10402
    ns_semyon "Сказали, нужны дополнительные места."
    # DOCX 3.0: абзац 10403
    "Рядом с A2 один из пионеров как раз пристраивал ещё один стул прямо перед скамейками."
    # DOCX 3.0: абзац 10404
    "Девушка тут же показала на узкий промежуток между рядами."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10405
    ns_a2 "Только не сюда."
    # DOCX 3.0: абзац 10405
    ns_a2 "Вчера уже весь проход забили до отказа."
    # DOCX 3.0: абзац 10406
    "Парень приподнял стул и растерянно посмотрел на неё."
    # DOCX 3.0: абзац 10407
    "Пока они соображали, куда его деть, со стороны аллеи подошла 2B."
    # DOCX служебная ремарка, абзац 10408: Спрайт: 2B — пионерская форма, без повязки, спокойный оценивающий взгляд
    # DOCX 3.0: абзац 10409
    "Она остановилась возле первого ряда."
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.28)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10410
    ns_twob "Что здесь происходит?"
    # DOCX 3.0: абзац 10411
    "A2 кивнула на стулья."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10412
    ns_a2 "Решаем, куда пристроить лишние."
    # DOCX 3.0: абзац 10412
    ns_a2 "Забивать проход второй день подряд желания нет."
    # DOCX 3.0: абзац 10413
    "2B неторопливо прошла вдоль первого ряда, на глаз прикидывая расстояние между передними скамейками и краем сцены."
    # DOCX 3.0: абзац 10414
    "Потом повернулась к пионеру, который всё ещё держал стул на весу."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10415
    ns_twob "Пока убирайте их к боковой стенке."
    # DOCX 3.0: абзац 10415
    ns_twob "Сначала определимся, где встанет аппаратура, потом расставим остальное."
    # DOCX 3.0: абзац 10416
    ns_pioneer "Понял, сейчас."
    # DOCX 3.0: абзац 10417
    "Парень понёс стул к боковой части эстрады."
    # DOCX 3.0: абзац 10418
    "Я глянул на соседний, одиноко стоявший у края ряда, и подхватил его за спинку."
    # DOCX 3.0: абзац 10419
    "Один стул, говорил ты себе, Семён?"
    # DOCX 3.0: абзац 10420
    "Ну ладно."
    # DOCX 3.0: абзац 10420
    "Пока хотя бы обходимся без бумажных списков."
    # DOCX 3.0: абзац 10421
    "Поставив стул у стены, я вернулся к зрительским рядам."
    # DOCX 3.0: абзац 10422
    "Солнце уже ощутимо припекало."
    # DOCX 3.0: абзац 10423
    "От деревянных досок сцены тянуло тёплым запахом разогретой краски, а поднятая при перестановке скамеек пыль лениво оседала обратно на утоптанную землю."
    # DOCX 3.0: абзац 10424
    "Я отряхнул ладони друг о друга."
    # DOCX 3.0: абзац 10425
    "Если дело пойдёт такими темпами, к концу смены мне можно будет смело устраиваться грузчиком в ближайший мебельный."
    # DOCX 3.0: абзац 10426
    "Когда пространство перед первым рядом наконец расчистили, со стороны сцены появился Девятка."
    # DOCX служебная ремарка, абзац 10427: Спрайт: 9S — пионерская форма, без повязки, держит бухту провода
    # DOCX 3.0: абзац 10428
    "В руках он нёс свёрнутый моток кабеля, а следом за ним шёл пионер с небольшой колонкой."
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10429
    ns_nines "Ставь прямо сюда, пожалуйста."
    # DOCX 3.0: абзац 10429
    ns_nines "Ближе к краю сцены."
    # DOCX 3.0: абзац 10430
    "Парень аккуратно опустил колонку на доски."
    # DOCX 3.0: абзац 10431
    "Девятка поблагодарил его, положил рядом моток провода и прикинул расстояние до бокового края эстрады."
    # DOCX 3.0: абзац 10432
    "Я подошёл ближе."
    # DOCX 3.0: абзац 10433
    ns_semyon "Звук к вечерним чтениям настраиваете?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10434
    ns_nines "Ага."
    # DOCX 3.0: абзац 10434
    ns_nines "Без колонки с задних рядов половину слов не разберут."
    # DOCX 3.0: абзац 10435
    "Он окинул взглядом длинные зрительские скамейки."
    # DOCX 3.0: абзац 10436
    ns_nines "Особенно если кто-то будет читать тихо."
    # DOCX 3.0: абзац 10436
    ns_nines "Тут на открытом воздухе даже обычный разговор с другого конца площадки теряется."
    # DOCX 3.0: абзац 10437
    ns_semyon "И как, техника живая?"
    # DOCX 3.0: абзац 10438
    ns_nines "Пока не включал."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10438
    ns_nines "Сначала надо грамотно уложить провод."
    # DOCX 3.0: абзац 10438
    ns_nines "После обеда принесу микрофон и всё прогоним."
    # DOCX 3.0: абзац 10439
    "Он размотал часть кабеля, оставил один конец возле колонки, а второй протянул вдоль края сцены."
    # DOCX 3.0: абзац 10440
    "Я шагнул в сторону, чтобы не путаться у него под руками."
    # DOCX 3.0: абзац 10441
    "A2 тем временем помогала ребятам выровнять съехавшую вбок скамейку."
    # DOCX 3.0: абзац 10442
    "Один пионер приподнял ближний край, девушка сдвинула противоположный на пару ладоней, и они ровно опустили её обратно."
    # DOCX 3.0: абзац 10443
    "2B прошла взглядом вдоль ряда и перешла к боковому проходу."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10444
    ns_twob "Семён, пронеси следующий стул здесь."
    # DOCX 3.0: абзац 10444
    ns_twob "Проверим, свободно ли проходить к сцене."
    # DOCX 3.0: абзац 10445
    "Я подхватил стоявший у стены стул и пошёл в просвет между крайним рядом и деревянными ступеньками."
    # DOCX 3.0: абзац 10446
    "Ширины для человека со стулом хватало с запасом — даже боком разворачиваться не пришлось."
    # DOCX 3.0: абзац 10447
    "Но стоило подойти ближе к ступенькам, как прямо поперёк дороги вынырнул чёрный провод."
    # DOCX 3.0: абзац 10448
    "Я уже занёс ногу, собираясь перешагнуть через него."
    $ ns_reveal_name('twob')
    # DOCX служебная ремарка, абзац 10449: Спрайт: 2B — резкий, собранный жест
    # DOCX 3.0: абзац 10450
    ns_twob "Стой."
    # DOCX 3.0: абзац 10451
    "Я послушно замер."
    # DOCX 3.0: абзац 10452
    ns_twob "Со стулом в руках его плохо видно?"
    # DOCX 3.0: абзац 10453
    "Опустив ногу обратно, я отвёл стул в сторону и глянул вниз."
    # DOCX 3.0: абзац 10454
    ns_semyon "Ага."
    # DOCX 3.0: абзац 10454
    ns_semyon "Едва не наступил."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10455
    ns_twob "Вечером здесь пойдут зрители, ещё и в сумерках."
    # DOCX 3.0: абзац 10455
    ns_twob "Провод нужно убрать из прохода."
    # DOCX 3.0: абзац 10456
    "Девятка высунулся из-за края сцены."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10457
    ns_nines "Что там?"
    # DOCX 3.0: абзац 10458
    "2B показала вниз, на кабель."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10459
    ns_twob "Нельзя оставлять его поперёк прохода."
    # DOCX 3.0: абзац 10460
    "Девятка быстро спустился по ступенькам и оценил картину."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10461
    ns_nines "А, понял."
    # DOCX 3.0: абзац 10461
    ns_nines "Я пока просто прикидывал, хватит ли длины."
    # DOCX 3.0: абзац 10462
    "Он проследил взглядом линию вдоль боковой стены, потом перевёл глаза на колонку."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10463
    ns_nines "Можно пустить с обратной стороны."
    # DOCX 3.0: абзац 10463
    ns_nines "Тогда здесь вообще ничего под ногами не останется."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10464
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 10464
    ns_twob "Проверь этот вариант."
    # DOCX 3.0: абзац 10465
    "Я попятился назад и вернул стул к стене."
    # DOCX 3.0: абзац 10466
    ns_semyon "Выходит, мой стул проверку не прошёл."
    # DOCX служебная ремарка, абзац 10467: Спрайт: 9S — лёгкая усмешка
    # DOCX 3.0: абзац 10468
    ns_nines "Стул-то как раз прошёл на отлично."
    # DOCX 3.0: абзац 10468
    ns_nines "Это провод не там лёг."
    # DOCX 3.0: абзац 10469
    ns_semyon "Приятно слышать, что к моей части работы претензий нет."
    # DOCX 3.0: абзац 10470
    "Он улыбнулся и принялся быстро сматывать разложенный кабель."
    # DOCX 3.0: абзац 10471
    "Я посмотрел на ступеньки."
    # DOCX 3.0: абзац 10472
    "Если уж я средь бела дня едва не зацепился за провод, то вечером, когда сюда стечётся половина лагеря, кто-нибудь гарантированно улетел бы носом в траву."
    # DOCX 3.0: абзац 10473
    "Впрочем, после нашей утренней прогулки за спортивную площадку перспектива споткнуться об обычный кабель выглядела самой понятной и безобидной проблемой на свете."
    # DOCX 3.0: абзац 10474
    "Тут хотя бы точно известно, кто его положил и откуда он взялся."
    # DOCX 3.0: абзац 10475
    "Пока Девятка подбирал новый маршрут для провода, A2 с пионерами закончила выравнивать первый ряд."
    # DOCX 3.0: абзац 10476
    "Со стороны аллеи показалась 21O."
    # DOCX служебная ремарка, абзац 10477: Спрайт: 21O — пионерская форма, без повязки, с листком записей в руках
    # DOCX 3.0: абзац 10478
    "Подойдя к площадке, она остановилась рядом с 2B."
    hide ns_d1_a2
    hide ns_d1_twob
    hide ns_d1_nines
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10479
    ns_twentyone "Уже перешли к аппаратуре?"
    # DOCX 3.0: абзац 10480
    "2B кивнула на Девятку, который тянул кабель вдоль боковой стенки."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10481
    ns_twob "Проверяем схему укладки."
    # DOCX 3.0: абзац 10481
    ns_twob "Во сколько планируешь начинать чтения?"
    # DOCX 3.0: абзац 10482
    "21O заглянула в свой лист."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10483
    ns_twentyone "Сразу после ужина."
    # DOCX 3.0: абзац 10483
    ns_twentyone "Сначала блок чтений, потом музыкальная часть."
    # DOCX 3.0: абзац 10483
    ns_twentyone "Между ними заложим небольшой перерыв, чтобы сменить выступающих и убрать книги со сцены."
    # DOCX 3.0: абзац 10484
    "Я подошёл ближе."
    # DOCX 3.0: абзац 10485
    ns_semyon "А что именно будете читать?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10486
    ns_twentyone "Несколько коротких рассказов."
    # DOCX 3.0: абзац 10486
    ns_twentyone "Я ещё собираю заявки — книги, которые предложили сами ребята."
    # DOCX 3.0: абзац 10487
    "Она оглядела зрительские ряды."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10488
    ns_twentyone "Возможно, кто-то захочет прочитать что-нибудь из своего."
    # DOCX 3.0: абзац 10489
    "Стоявшая рядом A2 тут же покосилась на неё."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 10490: Спрайт: A2 — сухое предупреждение
    # DOCX 3.0: абзац 10491
    ns_a2 "Меня в список не вздумайте вписывать."
    # DOCX 3.0: абзац 10492
    "21O спокойно повернулась к ней."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10493
    ns_twentyone "А ты собиралась выступать?"
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10494
    ns_a2 "Нет."
    # DOCX 3.0: абзац 10494
    ns_a2 "Я сюда скамейки двигать пришла."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10495
    ns_twentyone "В таком случае мне тебя и записывать некуда."
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_a2') != ('pioneer_relaxed_smirking',):
        show ns_ed_a2 pioneer_relaxed_smirking as ns_d1_a2 at renpy.get_at_list('ns_d1_a2')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 10496
    "A2 довольно усмехнулась."
    show ns_ed_a2 pioneer_idle_gentle_smile as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10497
    ns_a2 "Вот и славно."
    # DOCX 3.0: абзац 10498
    ns_semyon "А я уже успел представить, как ты с выражением читаешь стихи перед всем лагерем."
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 10499: Спрайт: A2 — колючий взгляд
    # DOCX 3.0: абзац 10500
    ns_a2 "Продолжай представлять."
    # DOCX 3.0: абзац 10500
    ns_a2 "Только молча."
    # DOCX 3.0: абзац 10501
    "Я рассмеялся."
    # DOCX 3.0: абзац 10502
    "Увидеть A2 на эстраде с тоненьким поэтическим сборником в руках и правда казалось чем-то из области фантастики."
    # DOCX 3.0: абзац 10503
    "С другой стороны, ещё позавчера я бы с тем же успехом поспорил на что угодно, что Попола не выйдет на волейбольную площадку."
    # DOCX 3.0: абзац 10504
    "Так что зарекаться в этом лагере — дело неблагодарное."
    show ns_ed_a2 pioneer_idle_gentle_smile as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 10505
    "21O сложила лист вдвое и обратилась к Девятке."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10506
    ns_twentyone "Стол под навесом уже свободен?"
    # DOCX 3.0: абзац 10507
    "Он поднял голову от провода."
    # LIT3: physical entrance/return at source paragraph 10508
    if (not renpy.showing('ns_d1_nines')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.5)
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
    # DOCX 3.0: абзац 10508
    ns_nines "Да, всё расчистил."
    hide ns_d1_twentyone
    hide ns_d1_twob
    hide ns_d1_a2
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10508
    ns_nines "Можешь нести книги."
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.28)
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10509
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 10509
    ns_twentyone "Займусь этим после обеда."
    # DOCX 3.0: абзац 10510
    "Она шагнула ближе к эстраде и осмотрела составленные у стены стулья."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10511
    ns_twentyone "А два стула для самих чтецов наверху будут?"
    # DOCX 3.0: абзац 10512
    "2B показала на задник сцены."
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10513
    ns_twob "Уже стоят."
    # DOCX 3.0: абзац 10513
    ns_twob "Их ещё вчера оставили за сценой."
    # DOCX 3.0: абзац 10513
    ns_twob "Остальные добавим к зрительским рядам, если не хватит мест."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 10514
    ns_twentyone "Тогда больше ничего не требуется."
    # DOCX 3.0: абзац 10514
    ns_twentyone "Спасибо."
    # DOCX 3.0: абзац 10515
    "Она ещё раз сверилась со своими пометками, коротко попрощалась со всеми и зашагала обратно к библиотеке."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 10516: Спрайт: 21O уходит
    # DOCX 3.0: абзац 10517
    "Я проводил её взглядом."
    # DOCX 3.0: абзац 10518
    "Интересно, какие книги принесут остальные?"
    # DOCX 3.0: абзац 10519
    "Одно дело — листать что-нибудь в одиночку в тишине домика, и совсем другое — выбрать короткий отрывок, который не стыдно прочитать вслух перед десятками людей."
    # DOCX 3.0: абзац 10520
    "Будет любопытно послушать."
    # DOCX 3.0: абзац 10521
    "Со стороны сцены раздался скрип ножек по земле."
    # DOCX 3.0: абзац 10522
    "Я обернулся."
    # DOCX 3.0: абзац 10523
    "Один из пионеров переносил оставшиеся стулья к стене, а второй расчищал ему дорогу."
    # DOCX 3.0: абзац 10524
    "Я подошёл и подхватил ещё один."
    # DOCX 3.0: абзац 10525
    "Что ж, продолжаем уверенно строить карьеру в мебельной индустрии."
    # DOCX служебная ремарка, абзац 10526: Пауза
    # DOCX 3.0: абзац 10527
    "К моменту, когда Девятка закончил примерять новый путь для кабеля, я успел перетаскать к боковой стене ещё два стула."
    # DOCX 3.0: абзац 10528
    "A2 помогла ребятам подровнять задние скамейки и теперь стояла у дальнего ряда, отряхивая ладони от пыли."
    # DOCX 3.0: абзац 10529
    "2B прошла между скамейками и остановилась возле ступенек."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10530
    ns_twob "Так."
    # DOCX 3.0: абзац 10530
    ns_twob "Проход чистый, пройти можно свободно."
    # DOCX 3.0: абзац 10531
    "Она повернулась к Девятке."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10532
    ns_twob "Что с проводом?"
    # DOCX 3.0: абзац 10533
    "Он показал на участок вдоль боковой стенки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10534
    ns_nines "Длины хватает впритык, но проходит чисто."
    # DOCX 3.0: абзац 10534
    ns_nines "Надо только окончательно его закрепить и уложить, чтобы нигде петля не торчала."
    # DOCX 3.0: абзац 10535
    "Я подошёл к двум последним стульям."
    # DOCX 3.0: абзац 10536
    "Они стояли сбоку от рядов, прямо рядом с местом, где возился Девятка."
    # DOCX 3.0: абзац 10537
    ns_semyon "Эти тоже убирать?"
    # DOCX 3.0: абзац 10538
    "9S глянул на стулья."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10539
    ns_nines "Оставь пока."
    # DOCX 3.0: абзац 10539
    ns_nines "Дай сначала кабель до конца уложу, а то опять придётся над ним мебель таскать."
    # DOCX 3.0: абзац 10540
    "Я отпустил деревянную спинку."
    # DOCX 3.0: абзац 10541
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 10541
    ns_semyon "Сначала ты."
    # DOCX 3.0: абзац 10542
    "A2 обвела взглядом всю площадку."
    hide ns_d1_nines
    hide ns_d1_twentyone
    hide ns_d1_twob
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10543
    ns_a2 "Со скамейками закончили?"
    # DOCX 3.0: абзац 10544
    "2B проверила линию последнего ряда и кивнула."
    show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(0.28)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10545
    ns_twob "Да."
    # DOCX 3.0: абзац 10545
    ns_twob "Больше ничего двигать не нужно."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10546
    ns_a2 "Отлично."
    # DOCX 3.0: абзац 10546
    ns_a2 "Тогда я свободна."
    # DOCX 3.0: абзац 10547
    "Она одёрнула рукав рубашки и направилась к выходу с площадки."
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 10548: Спрайт: A2 уходит
    # DOCX 3.0: абзац 10549
    ns_a2 "Увидимся на обеде."
    # DOCX 3.0: абзац 10550
    ns_semyon "Давай."
    # DOCX 3.0: абзац 10551
    "Я проводил её глазами и вернулся к боковой стенке эстрады."
    hide ns_d1_a2
    show ns_ed_twob as ns_d1_twob at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 10552
    "Судя по положению солнца, до обеда оставались считаные минуты."
label ns_ed_3_00737:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00755
    # DOCX служебная ремарка, абзац 10553: IF Семён вчера посещал технический клуб после обеда
    # DOCX 3.0: абзац 10554
    "Девятка присел на корточки возле стены и расправил последний отрезок провода."
    # DOCX 3.0: абзац 10555
    "Я посмотрел на два оставшихся стула."
    # DOCX 3.0: абзац 10556
    ns_semyon "Тебе с ним ещё долго возиться?"
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10557
    ns_nines "Сейчас доложу по стене, но проверять звук всё равно лучше после обеда."
    # DOCX 3.0: абзац 10557
    ns_nines "Надо ещё кое-какую мелочёвку из мастерской забрать."
    # DOCX 3.0: абзац 10558
    "Он поднялся и кивнул на пару стульев."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10559
    ns_nines "Их тогда тоже после обеда перенесём."
    # DOCX 3.0: абзац 10559
    ns_nines "Здесь они проходу никак не мешают."
    # DOCX 3.0: абзац 10560
    "К нам подошла 2B, осмотрела оба стула и убедилась, что дорога к ступенькам остаётся открытой."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10561
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 10561
    ns_twob "Пусть стоят здесь, пока не закончишь с кабелем."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10562
    ns_nines "Ага."
    # DOCX 3.0: абзац 10563
    ns_semyon "Ты после обеда сразу сюда?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10564
    ns_nines "Заскочу в мастерскую за микрофоном, потом сразу обратно."
    # DOCX 3.0: абзац 10565
    "Он аккуратно подобрал свободный хвост провода к краю сцены."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10566
    ns_nines "Если будет время, подходи помочь."
    # DOCX 3.0: абзац 10566
    ns_nines "Вдвоём быстрее проверим звук и расстановку."
    # DOCX 3.0: абзац 10567
    ns_semyon "Посмотрим после обеда."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10568
    ns_nines "Хорошо!"
    # DOCX 3.0: абзац 10569
    "Я оставил оба стула на месте."
    # DOCX 3.0: абзац 10570
    "Выходит, окончание моей мебельной карьеры переносится как минимум на вторую половину дня."
    jump ns_ed_3_00772
label ns_ed_3_00755:
    pass
    if not (True):
        jump ns_ed_3_00772
    # DOCX служебная ремарка, абзац 10571: END
    # DOCX служебная ремарка, абзац 10572: IF Семён вчера выбрал другое занятие после обеда
    # DOCX 3.0: абзац 10573
    "Девятка аккуратно проложил кабель вдоль стены и убрал лишний запас под колонку."
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 10574
    "Потом прошёл по краю сцены, проверяя, не вылезает ли провод обратно на дорожку."
    # DOCX 3.0: абзац 10575
    "У ступенек он остановился, ещё раз глянул под ноги и махнул мне."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10576
    ns_nines "Всё, чисто."
    # DOCX 3.0: абзац 10576
    ns_nines "Можно переносить."
    # DOCX 3.0: абзац 10577
    "Я подхватил первый стул."
    # DOCX 3.0: абзац 10578
    "Девятка шагнул в сторону от стены, давая пройти."
    # DOCX 3.0: абзац 10579
    "Обогнув ступеньки, я поставил стул в ряд с остальными и вернулся за вторым."
    # DOCX 3.0: абзац 10580
    "На этот раз под ногами не болталось ничего лишнего."
    # DOCX 3.0: абзац 10581
    "Поставив последний стул на место, я повернулся к 2B."
    # DOCX 3.0: абзац 10582
    ns_semyon "Готово."
    # DOCX 3.0: абзац 10582
    ns_semyon "И провод больше не мешается."
    # DOCX 3.0: абзац 10583
    "2B оценила чистый проход."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10584
    ns_twob "Вижу."
    # DOCX 3.0: абзац 10584
    ns_twob "Спасибо."
    # DOCX 3.0: абзац 10585
    "Девятка выпрямился и отряхнул колени."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10586
    ns_nines "Сам звук уже после обеда прогоню."
    # DOCX 3.0: абзац 10586
    ns_nines "Главное, с раскладкой разобрались."
    # DOCX 3.0: абзац 10587
    ns_semyon "Значит, моя смена здесь официально окончена?"
    # DOCX 3.0: абзац 10588
    "2B оглядела площадку."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10589
    ns_twob "Да."
    # DOCX 3.0: абзац 10589
    ns_twob "Спасибо за помощь."
    # DOCX 3.0: абзац 10590
    "Я с законным удовлетворением посмотрел на ровный ряд стульев."
    # DOCX 3.0: абзац 10591
    "Ни одного лишнего посреди прохода."
label ns_ed_3_00772:
    pass
    if renpy.showing('ns_d1_nines') and renpy.showing('ns_d1_twob'):
        show ns_ed_nines as ns_d1_nines at ns_middle(.28)
        show ns_ed_twob as ns_d1_twob at ns_middle(.72)
        $ renpy.with_statement(Dissolve(.55), always=True)
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.25
    # DOCX служебная ремарка, абзац 10592: END
    # DOCX служебная ремарка, абзац 10593: Звук: звонкий сигнал горна со стороны площади
    # DOCX 3.0: абзац 10594
    "Со стороны центральной площади разнёсся обеденный горн."
    # DOCX 3.0: абзац 10595
    "Я вскинул голову."
    # DOCX 3.0: абзац 10596
    ns_semyon "О, обед!"
    # DOCX 3.0: абзац 10597
    "Девятка бросил взгляд на часы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 10598
    ns_nines "Уже?"
    # DOCX 3.0: абзац 10598
    ns_nines "Быстро время пролетело."
    # DOCX 3.0: абзац 10599
    ns_semyon "Не знаю, какие у тебя планы, а я сегодня твёрдо нацелен не пропустить ни одного приёма пищи."
    # DOCX 3.0: абзац 10600
    "Он рассмеялся."
    # DOCX 3.0: абзац 10601
    ns_nines "Тогда пойдём, не будем портить статистику."
    # DOCX 3.0: абзац 10602
    "Попрощавшись с 2B, мы направились к выходу с площадки."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 10603: Пауза
    # DOCX служебная ремарка, абзац 10604: Локация: столовая, день — int_dining_hall_day -> ext_dining_hall_near_day / Звук: привычный обеденный гул, звон ложек и тарелок
    # DOCX 3.0: абзац 10605
    "За обедом я с искренним облегчением убедился, что никто не собирается нагружать меня новыми переносками, проверками или переписыванием списков."
    # DOCX 3.0: абзац 10606
    "Даже Девятка, к моему удивлению, не завёл разговор про устройство микрофона или схему кабелей."
    # DOCX 3.0: абзац 10607
    "Мы просто спокойно поели, не косясь каждые две минуты на часы и не прикидывая, куда бежать дальше."
    # DOCX 3.0: абзац 10608
    "За соседними столами обсуждали самые обычные лагерные дела."
    # DOCX 3.0: абзац 10609
    "Кто-то строил планы на вечерние чтения, кто-то собирался после обеда побросать мяч на спортплощадке."
    # DOCX 3.0: абзац 10610
    "Пару раз до меня долетели обрывки разговоров о прогулке к озеру."
    # DOCX 3.0: абзац 10611
    "Белая с 21O к этому времени уже наверняка повесили предупреждение, и оставалось надеяться, что народ воспримет новые правила спокойно, без лишней паники."
    # DOCX 3.0: абзац 10612
    "Впрочем, сейчас ничто не мешало просто допить чай и перевести дух."
    # DOCX 3.0: абзац 10613
    "Поставив пустой стакан на поднос, я собрал посуду."
    # DOCX 3.0: абзац 10614
    "Мы с Девяткой сдали подносы и вышли из столовой."
    # DOCX служебная ремарка, абзац 10615: Переход: зал столовой -> крыльцо столовой — ext_dining_hall_near_day
    # DOCX 3.0: абзац 10616
    "На крыльце сосед притормозил."
    # DOCX служебная ремарка, абзац 10617: Спрайт: 9S — деловая улыбка
    # DOCX 3.0: абзац 10618
    ns_nines "Я тогда в мастерскую."
    # DOCX 3.0: абзац 10618
    ns_nines "Заберу всё нужное для проверки звука."
    # DOCX 3.0: абзац 10619
    ns_semyon "Давай."
    # DOCX 3.0: абзац 10619
    ns_semyon "Увидимся позже."
    # DOCX 3.0: абзац 10620
    ns_nines "Ага!"
    # DOCX 3.0: абзац 10621
    "Он сбежал по ступенькам и скрылся за поворотом аллеи."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX служебная ремарка, абзац 10622: Спрайт: 9S уходит
    # DOCX 3.0: абзац 10623
    "Я постоял пару мгновений на крыльце, щурясь на полуденное солнце, а потом неторопливо пошёл обратно в сторону эстрады."
    # DOCX служебная ремарка, абзац 10624: Локация: аллея к эстраде — ext_path_day
    # DOCX 3.0: абзац 10625
    "По дороге было достаточно времени спокойно решить, на что потратить свободные часы до вечера."
label ns_ed_3_00786:
    pass
    if not (ns_edition_route == 0):
        jump ns_ed_3_00789
    # DOCX служебная ремарка, абзац 10626: IF Семён вчера помогал 2B
    # DOCX 3.0: абзац 10627
    "В голове мелькнуло, с какой дотошностью 2B утром выверяла ширину проходов между скамейками."
    # DOCX 3.0: абзац 10628
    "Основную подготовку она уже точно закончила."
    # DOCX 3.0: абзац 10629
    "Интересно, выпало ли у неё наконец хоть немного свободного времени?"
    # DOCX 3.0: абзац 10630
    "Вчера мы на удивление слаженно отработали вдвоём."
    # DOCX 3.0: абзац 10631
    "Может, сегодня получится просто поговорить без всяких поручений?"
    jump ns_ed_3_00813
label ns_ed_3_00789:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00793
    # DOCX служебная ремарка, абзац 10632: END
    # DOCX служебная ремарка, абзац 10633: IF Семён вчера посещал технический клуб вместе с 9S
    # DOCX 3.0: абзац 10634
    "Девятка собирался вернуться к сцене проверять аппаратуру."
    # DOCX 3.0: абзац 10635
    "Да и два стула у боковой стены сами собой никуда не переедут."
    # DOCX 3.0: абзац 10636
    "Пожалуй, стоит заглянуть к нему и посмотреть, нужна ли лишняя пара рук."
    # DOCX 3.0: абзац 10637
    "Вчера в мастерской оказалось куда интереснее, чем я ожидал."
    # DOCX 3.0: абзац 10638
    "Хотелось бы узнать, чем ещё он занимается, когда не ковыряется в нашем старом приёмнике."
    jump ns_ed_3_00813
label ns_ed_3_00793:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_00796
    # DOCX служебная ремарка, абзац 10639: END
    # DOCX служебная ремарка, абзац 10640: IF Семён вчера помогал A2
    # DOCX 3.0: абзац 10641
    "A2 утром сбежала с площадки ровно в ту минуту, когда закончили со скамейками."
    # DOCX 3.0: абзац 10642
    "Интересно, куда её занесло после обеда?"
    # DOCX 3.0: абзац 10643
    "Вчера на спортплощадке время пролетело незаметно."
    # DOCX 3.0: абзац 10644
    "Правда, при встрече с ней никогда заранее не угадаешь, ограничится всё спокойной болтовнёй или внезапно перерастёт в очередную тренировку."
    jump ns_ed_3_00813
label ns_ed_3_00796:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_00800
    # DOCX служебная ремарка, абзац 10645: END
    # DOCX служебная ремарка, абзац 10646: IF Семён вчера помогал 6O
    # DOCX 3.0: абзац 10647
    "Я вспомнил про цветы возле ступенек."
    # DOCX 3.0: абзац 10648
    "6O вчера провозилась с оформлением сцены почти весь вечер, а сегодня наверняка снова возится где-нибудь возле клумб."
    # DOCX 3.0: абзац 10649
    "Интересно, как держится цветок, которому мы ставили подпорку?"
    # DOCX 3.0: абзац 10650
    "Можно заглянуть к ней, проведать."
    # DOCX 3.0: абзац 10651
    "Только очень хотелось бы обойтись без повторной охоты за садовой тележкой."
    jump ns_ed_3_00813
label ns_ed_3_00800:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_00803
    # DOCX служебная ремарка, абзац 10652: END
    # DOCX служебная ремарка, абзац 10653: IF Семён вчера помогал 21O в библиотеке
    # DOCX 3.0: абзац 10654
    "Сегодня 21O разбирает книги для вечерних чтений."
    # DOCX 3.0: абзац 10655
    "Даже любопытно, что именно она отобрала в программу."
    # DOCX 3.0: абзац 10656
    "Заодно можно заглянуть и спросить, не нужно ли чего поднести или разобрать."
    # DOCX 3.0: абзац 10657
    "В библиотеке хотя бы точно не придётся снова двигать деревянные скамейки."
    jump ns_ed_3_00813
label ns_ed_3_00803:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_00806
    # DOCX служебная ремарка, абзац 10658: END
    # DOCX служебная ремарка, абзац 10659: IF Семён вчера посещал Белую
    # DOCX 3.0: абзац 10660
    "После нашей утренней вылазки за спортплощадку у Белой наверняка прибавилось хлопот."
    # DOCX 3.0: абзац 10661
    "Вчера у неё в домике вышел на удивление спокойный разговор."
    # DOCX 3.0: абзац 10662
    "Может, сегодня получится заглянуть к ней снова — в нормальной обстановке, без обсуждения лагерных графиков и подозрительных железок."
    jump ns_ed_3_00813
label ns_ed_3_00806:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_00810
    # DOCX служебная ремарка, абзац 10663: END
    # DOCX служебная ремарка, абзац 10664: IF Семён вчера помогал Деволе с гитарой
    # DOCX 3.0: абзац 10665
    "Сегодня вечером после чтений снова обещали музыку."
    # DOCX 3.0: абзац 10666
    "Вспомнилась исписанная тетрадь Деволы и то, как увлечённо она перебирала аккорды и строчки."
    # DOCX 3.0: абзац 10667
    "Интересно, продвинулась ли она с той новой песней?"
    # DOCX 3.0: абзац 10668
    "Можно прогуляться и найти её, пока не началась вечерняя суета."
    jump ns_ed_3_00813
label ns_ed_3_00810:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_00813
    # DOCX служебная ремарка, абзац 10669: END
    # DOCX служебная ремарка, абзац 10670: IF Семён вчера помогал Пополе с подачами
    # DOCX 3.0: абзац 10671
    "Вчера Попола сама звала меня зайти ещё раз, если окажусь рядом с волейбольной сеткой."
    # DOCX 3.0: абзац 10672
    "Интересно, собирается ли она сегодня снова тренироваться?"
    # DOCX 3.0: абзац 10673
    "Теперь я хотя бы усвоил главное правило: для хорошей подачи партнёра иногда достаточно просто вовремя убрать руки."
label ns_ed_3_00813:
    pass
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 10674: END
    # DOCX служебная ремарка, абзац 10675: Пауза
    # DOCX служебная ремарка, абзац 10676: Локация: эстрада — ext_stage_normal_day
    # DOCX 3.0: абзац 10677
    "Дойдя до эстрады, я остановился у крайнего зрительского ряда."
    # DOCX 3.0: абзац 10678
    "После утренней возни площадка выглядела по-настоящему опрятно."
    # DOCX 3.0: абзац 10679
    "Скамейки стояли по линейке, проход к ступенькам оставался свободным, а вчерашние цветы по-прежнему радовали глаз у края сцены."
    # DOCX 3.0: абзац 10680
    "До вечера оставалось ещё вагон времени."
    # DOCX 3.0: абзац 10681
    "Всё, что требовалось сделать сейчас, уже сделано."
    # DOCX 3.0: абзац 10682
    "Я посмотрел на дорожку, расходящуюся от эстрады к основным лагерным аллеям."
    # DOCX 3.0: абзац 10683
    "Ну что, Семён."
    # DOCX 3.0: абзац 10684
    "Редкий момент: можно заняться чем-нибудь исключительно по собственному выбору."
    if ns_edition_route == 0:
        jump ns_ed_3_00822
    elif ns_edition_route == 1:
        jump ns_ed_3_01075
    elif ns_edition_route == 2:
        jump ns_ed_3_01329
    elif ns_edition_route == 3:
        jump ns_ed_3_01605
    elif ns_edition_route == 4:
        jump ns_ed_3_01959
    elif ns_edition_route == 5:
        jump ns_ed_3_02250
    elif ns_edition_route == 6:
        jump ns_ed_3_02481
    elif ns_edition_route == 7:
        jump ns_ed_3_02723
    jump ns_ed_3_00821
