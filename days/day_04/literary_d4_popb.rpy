# -*- coding: utf-8 -*-
label ns_lit_d4_popb:
    $ save_name = "D4-POPB · Реванш без скидок"
    $ ns_v611_scene = "D4-POPB"
    $ ns_d1_scene_name = "Реванш без скидок"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 25328
    "Я увёл коня на крайнюю вертикаль."
    # DOCX 3.0: абзац 25329
    ns_popola "Опять?"
    # DOCX 3.0: абзац 25330
    ns_semyon "Что опять?"
    # DOCX 3.0: абзац 25332
    ns_popola "Ты уже второй раз прячешь фигуру на край, как только в центре становится тесно."
    # DOCX 3.0: абзац 25332
    ns_popola "И каждый раз приподнимаешь бровь перед тем, как сделать ход."
    # DOCX 3.0: абзац 25334
    ns_semyon "Даже бровь меня сдаёт?"
    # DOCX 3.0: абзац 25335
    ns_popola "Немного."
    # DOCX 3.0: абзац 25336
    "Её палец завис над чёрной пешкой."
    # DOCX 3.0: абзац 25336
    "От прямой угрозы я ушёл, но на краю конь стал почти бесполезным."
    # DOCX 3.0: абзац 25337
    ns_semyon "А ведь на первый взгляд казалось умным ходом."
    # DOCX 3.0: абзац 25338
    ns_popola "Иногда лучше задержаться на минуту и посмотреть, куда повернёт игра."
    # DOCX 3.0: абзац 25339
    ns_semyon "Ты и книжки так читаешь?"
    # DOCX 3.0: абзац 25340
    ns_popola "Особенно длинные романы."
    # DOCX 3.0: абзац 25340
    ns_popola "В них самое интересное часто начинается ровно там, где уже тянет закрыть обложку."
    # DOCX 3.0: абзац 25341
    ns_semyon "А если автор просто льёт воду?"
    # DOCX 3.0: абзац 25342
    ns_popola "Тогда закрываю."
    # DOCX 3.0: абзац 25346
    "Гитара на веранде стихла."
    # DOCX 3.0: абзац 25346
    "За окном шумели листья, переговаривались пионеры."
    # DOCX 25347: MUSIC тихий фортепианный фон, продолжить
    # DOCX 3.0: абзац 25349
    ns_popola "Ты сегодня какой-то загруженный."
    # DOCX 3.0: абзац 25350
    ns_semyon "Стараюсь не проиграть."
    # DOCX 3.0: абзац 25352
    ns_popola "Сейчас вообще-то мой ход."
    # DOCX 3.0: абзац 25353
    "И правда: коня я уже переставил."
    # DOCX 3.0: абзац 25353
    "Попола сделала ход."
    # DOCX 3.0: абзац 25354
    ns_popola "Я понимаю."
    # DOCX 3.0: абзац 25354
    ns_popola "После вчерашнего непросто взять и переключиться на что-то мирное."
    # DOCX 3.0: абзац 25355
    ns_semyon "А у тебя самой получается?"
    # DOCX 3.0: абзац 25357
    ns_popola "Через раз."
    # DOCX 3.0: абзац 25357
    ns_popola "Сегодня, например, открыла книгу и поймала себя на том, что уже несколько минут смотрю в один и тот же абзац."
    # DOCX 3.0: абзац 25358
    ns_semyon "Знакомое чувство."
    # DOCX 3.0: абзац 25359
    ns_popola "Пришлось начинать главу заново."
    # DOCX 3.0: абзац 25361
    ns_popola "Кстати, если захочешь поговорить про лагерь, необязательно ждать конца партии."
    # DOCX 3.0: абзац 25363
    ns_popola "А если не хочется — просто доиграем."
    # DOCX 3.0: абзац 25363
    ns_popola "Мне и так приятно, что ты зашёл."
    window hide
    menu:
        "Сказать прямо: рядом с тобой мне спокойнее, чем было до этого":
            # DOCX 25365: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 25366
            ns_semyon "Знаешь, рядом с тобой мне спокойнее, чем было весь этот день."
            # DOCX 3.0: абзац 25369
            ns_semyon "Угу."
            # DOCX 3.0: абзац 25369
            ns_semyon "Пока шёл сюда, всё ещё крутил в голове утренний разговор у эстрады."
            # DOCX 3.0: абзац 25369
            ns_semyon "А сейчас куда больше переживаю за собственного коня."
            # DOCX 3.0: абзац 25371
            ns_popola "За него и правда есть повод переживать."
            # DOCX 3.0: абзац 25373
            ns_semyon "Вот видишь — уже гораздо более понятная проблема."
            # DOCX 3.0: абзац 25374
            "Попола рассмеялась."
            # DOCX 3.0: абзац 25375
            ns_popola "Тогда заходи и просто так."
            # DOCX 3.0: абзац 25375
            ns_popola "Необязательно ждать, пока заболит запястье или понадобится помощь."
            # DOCX 3.0: абзац 25376
            ns_semyon "Даже если просто захочется посидеть в тишине?"
            # DOCX 3.0: абзац 25377
            ns_popola "Конечно."
            # DOCX 3.0: абзац 25377
            ns_popola "Только предупреждаю заранее: в шахматах поблажек не будет."
            # DOCX 3.0: абзац 25378
            ns_semyon "А я ведь уже начал надеяться на скидку."
            # DOCX 3.0: абзац 25380
            ns_popola "Твой ход, Семён."
            # DOCX 3.0: абзац 25381
            "Я снова взялся за слона."
        "Пошутить, что в лагере хотя бы теперь нет тайн, и вернуть разговор к партии":
            # DOCX 3.0: абзац 25383
            ns_semyon "Зато теперь у нас в лагере никаких секретов."
            # DOCX 3.0: абзац 25383
            ns_semyon "Разве что твои коварные планы на моего ферзя."
            # DOCX 3.0: абзац 25385
            ns_semyon "Ну, почти никаких."
            # DOCX 3.0: абзац 25385
            ns_semyon "Иначе мы бы утром управились за десять минут."
            # DOCX 3.0: абзац 25388
            ns_popola "А насчёт него никаких тайн нет."
            # DOCX 3.0: абзац 25388
            ns_popola "Пока он спокойно стоит там, где ты его оставил."
            # DOCX 3.0: абзац 25389
            ns_semyon "Страшно обнадёживает это твоё «пока»."
            # DOCX 3.0: абзац 25391
            ns_popola "Значит, играем дальше?"
            # DOCX 3.0: абзац 25392
            ns_semyon "Да."
            # DOCX 3.0: абзац 25392
            ns_semyon "На сегодня мне хватает загадок и за пределами этой доски."
            # DOCX 3.0: абзац 25393
            ns_popola "Хорошо."
            # DOCX 3.0: абзац 25393
            ns_popola "Посмотрим, как ты собираешься вернуть коня обратно в игру."
    window auto
    # DOCX 25395: Пауза
    # DOCX 25395: SFX негромкий стук деревянных шахматных фигур
    # DOCX 3.0: абзац 25396
    "Я вытащил коня ближе к центру, но за это время Попола укрепила свою половину доски."
    # DOCX 3.0: абзац 25397
    ns_semyon "Слушай, ты давно научилась так играть?"
    # DOCX 3.0: абзац 25398
    ns_popola "Довольно давно."
    # DOCX 3.0: абзац 25399
    ns_semyon "И часто выигрываешь?"
    # DOCX 3.0: абзац 25400
    ns_popola "Когда соперник больше интересуется моей биографией, чем безопасностью своего короля, — почти всегда."
    # DOCX 3.0: абзац 25401
    "Я поспешно вернулся к доске."
    # DOCX 25402: Пауза
    # DOCX 3.0: абзац 25403
    "Возле Пополы выстроилась шеренга снятых фигур, среди которых обиднее всего было видеть белую ладью."
    # DOCX 3.0: абзац 25404
    ns_semyon "Всё-таки Девола накаркала."
    # DOCX 3.0: абзац 25406
    ns_popola "Зато продержалась куда дольше восьмого хода."
    # DOCX 3.0: абзац 25407
    ns_semyon "Слабое утешение."
    # DOCX 3.0: абзац 25408
    "Я попытался организовать встречную атаку, но уже оставалась одна глухая оборона."
    # DOCX 3.0: абзац 25409
    ns_popola "Шах."
    # DOCX 3.0: абзац 25410
    "Я увёл короля."
    # DOCX 3.0: абзац 25410
    "Через пару ходов пришлось спасать его снова."
    # DOCX 3.0: абзац 25410
    "Поняв, что оставшимися фигурами партию не вытянуть, я положил короля набок."
    # DOCX 3.0: абзац 25411
    ns_semyon "Всё."
    # DOCX 3.0: абзац 25411
    ns_semyon "Сдаюсь."
    # DOCX 3.0: абзац 25413
    ns_popola "Уверен?"
    # DOCX 3.0: абзац 25414
    ns_semyon "На все сто."
    # DOCX 3.0: абзац 25414
    ns_semyon "Хочется сохранить хотя бы остатки достоинства."
    # DOCX 3.0: абзац 25416
    ns_popola "А ведь дебют был очень неплохой."
    # DOCX 3.0: абзац 25417
    ns_semyon "Да, особенно пока фигуры ещё стояли по местам."
    # DOCX 3.0: абзац 25418
    "Попола начала возвращать фигуры на клетки."
    # DOCX 3.0: абзац 25418
    "Взяв ладью, прищурилась, рассматривая донышко."
    # DOCX 3.0: абзац 25419
    ns_semyon "Вот сейчас ты вылитая Девола."
    # DOCX 3.0: абзац 25420
    ns_popola "Чем это?"
    # DOCX 3.0: абзац 25421
    ns_semyon "Прищурилась ровно так же, как она за миг до очередной подколки."
    # DOCX 3.0: абзац 25423
    ns_popola "Вообще-то я проверяла, не отклеилось ли снизу сукно."
    # DOCX 3.0: абзац 25424
    ns_semyon "А я уже морально приготовился к разбору моих шахматных талантов."
    # DOCX 3.0: абзац 25425
    "Она поправила загнувшийся край сукна и поставила ладью на угол."
    # DOCX 3.0: абзац 25426
    ns_popola "Не волнуйся."
    # DOCX 3.0: абзац 25426
    ns_popola "Девола наверняка возьмёт это на себя."
    # DOCX 3.0: абзац 25428
    ns_semyon "Вы с ней, конечно, удивительная пара."
    # DOCX 3.0: абзац 25428
    ns_semyon "Как два весла в одной лодке."
    # DOCX 3.0: абзац 25430
    ns_popola "Почему именно вёсла?"
    # DOCX 3.0: абзац 25431
    ns_semyon "Вроде совсем разные, а на деле отлично держите курс вместе."
    # DOCX 3.0: абзац 25433
    ns_popola "Деволе нравится, когда вокруг шумно — музыка, люди, компания."
    # DOCX 3.0: абзац 25434
    ns_semyon "А тебе?"
    # DOCX 3.0: абзац 25436
    ns_popola "Мне иногда хватает книжки, открытого окна и спокойной тишины."
    # DOCX 3.0: абзац 25437
    ns_semyon "А Девола не тащит тебя из этой тишины?"
    # DOCX 3.0: абзац 25438
    ns_popola "Случается."
    # DOCX 3.0: абзац 25438
    ns_popola "Зато и я время от времени напоминаю ей, что не каждый свободный вечер обязан превращаться в концерт."
    # DOCX 3.0: абзац 25439
    "Она поставила последнюю чёрную пешку на исходную клетку."
    # DOCX 3.0: абзац 25440
    ns_popola "Наверное, поэтому мы и ладим."
    # DOCX 3.0: абзац 25441
    "Я расставил оставшиеся белые фигуры."
    # DOCX 3.0: абзац 25442
    ns_popola "Кстати, Семён, не хочешь зайти после ужина?"
    # DOCX 3.0: абзац 25444
    ns_semyon "На ещё одну партию?"
    # DOCX 3.0: абзац 25445
    ns_popola "Можно просто на чай."
    # DOCX 3.0: абзац 25445
    ns_popola "У меня припасено немного сушёной мяты."
    # DOCX 3.0: абзац 25446
    ns_semyon "Звучит куда менее опасно, чем шахматный реванш."
    # DOCX 3.0: абзац 25448
    ns_popola "Значит, договорились?"
    # DOCX 3.0: абзац 25449
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 25449
    ns_semyon "После ужина загляну."
    # DOCX 3.0: абзац 25450
    "Я встал."
    # DOCX 3.0: абзац 25450
    "Попола собрала пустые кружки."
    # DOCX 3.0: абзац 25451
    ns_semyon "Спасибо за партию."
    # DOCX 3.0: абзац 25452
    ns_popola "И тебе."
    # DOCX 3.0: абзац 25452
    ns_popola "В следующий раз не загоняй коня так далеко от остальных фигур."
    # DOCX 3.0: абзац 25453
    ns_semyon "Постараюсь."
    # DOCX 3.0: абзац 25453
    ns_semyon "Хотя теперь мне придётся следить ещё и за собственной бровью."
    # DOCX 3.0: абзац 25454
    "Она рассмеялась."
    # DOCX 3.0: абзац 25454
    "Я пошёл к двери."
    # DOCX 25455: HIDE Попола
    hide ns_d1_popola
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
    # DOCX 25455: BG медпункт, вид снаружи, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_day', 'ext_aidpost_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_aidpost_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_aidpost_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 25455: AMB пение птиц, шелест листвы
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 25456
    "До ужина оставалось время."
    # DOCX 3.0: абзац 25456
    "Я направился к площади."
    # DOCX 25457: MUSIC STOP
    stop music fadeout 2.0
    # DOCX 25457: JUMP V6D4_POP_EVE
    jump ns_lit_d4_pope1
