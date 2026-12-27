# -*- coding: utf-8 -*-
label ns_lit_d4_a2b:
    $ save_name = "D4-A2B · Карточная коробка и яблоки"
    $ ns_v611_scene = "D4-A2B"
    $ ns_d1_scene_name = "Карточная коробка и яблоки"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    window hide
    menu:
        "— Брось. Если бы ты хотела караулить одна, ты бы не принесла второе яблоко":
            # DOCX 22411: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 22412
            "Я кивнул на два огрызка, лежавших рядышком на крышке карточной коробки."
            # DOCX 3.0: абзац 22413
            ns_semyon "Брось."
            # DOCX 3.0: абзац 22413
            ns_semyon "Если бы ты хотела караулить одна, ты бы не принесла второе яблоко."
            # DOCX 3.0: абзац 22414
            "A2 искоса глянула на меня."
            # DOCX 3.0: абзац 22415
            ns_a2 "Оно мелкое было."
            # DOCX 3.0: абзац 22415
            ns_a2 "Одним всё равно не наелась бы."
            # DOCX 3.0: абзац 22416
            ns_semyon "Конечно."
            # DOCX 3.0: абзац 22416
            ns_semyon "А карты захватила, чтобы пасьянс раскладывать?"
            # DOCX 3.0: абзац 22417
            ns_a2 "Допустим."
            # DOCX 3.0: абзац 22418
            ns_semyon "Я пока играл, так и не встретил шестёрку пик."
            # DOCX 3.0: абзац 22418
            ns_semyon "Не завидую твоему пасьянсу."
            # DOCX 3.0: абзац 22419
            "Она посмотрела на колоду под своей ладонью, потом толкнула её ко мне."
            # DOCX 3.0: абзац 22420
            ns_a2 "Раздавай уже, умник."
            # DOCX 3.0: абзац 22421
            ns_semyon "Значит, всё-таки реванш?"
            # DOCX 3.0: абзац 22422
            ns_a2 "Пока не передумала."
            # DOCX 3.0: абзац 22423
            "Я забрал карты и улыбнулся."
        "— Я пришёл не на пикник. Просто с тобой не приходится делать вид, что всё в порядке":
            # DOCX 22424: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 22425
            "Я положил правую ладонь на край деревянного ящика."
            # DOCX 3.0: абзац 22426
            ns_semyon "Я пришёл не на пикник."
            # DOCX 3.0: абзац 22426
            ns_semyon "Просто с тобой не приходится делать вид, что всё в порядке."
            # DOCX 3.0: абзац 22427
            "A2 перестала постукивать пальцами по колоде."
            # DOCX 3.0: абзац 22428
            ns_a2 "Это я, выходит, у тебя вместо злого зеркала?"
            # DOCX 3.0: абзац 22429
            ns_semyon "Скорее честного."
            # DOCX 3.0: абзац 22430
            ns_a2 "Большая разница?"
            # DOCX 3.0: абзац 22431
            ns_semyon "Есть немного."
            # DOCX 3.0: абзац 22431
            ns_semyon "Если тебе что-то не нравится, ты говоришь прямо."
            # DOCX 3.0: абзац 22431
            ns_semyon "И мне не приходится угадывать, что ты там на самом деле имела в виду."
            # DOCX 3.0: абзац 22432
            "Она повернула голову и несколько секунд смотрела мне прямо в глаза."
            # DOCX 3.0: абзац 22433
            "Я спокойно выдержал её взгляд."
            # DOCX 3.0: абзац 22434
            ns_a2 "Смотри, ещё пожалеешь, что тебе такая честность нравится."
            # DOCX 3.0: абзац 22435
            ns_semyon "Уже жалею."
            # DOCX 3.0: абзац 22435
            ns_semyon "Особенно после первого кона."
            # DOCX 3.0: абзац 22436
            "Она фыркнула и убрала руку с колоды."
            # DOCX 3.0: абзац 22437
            ns_a2 "На."
            # DOCX 3.0: абзац 22437
            ns_a2 "Попробуй отыграться."
            # DOCX 3.0: абзац 22438
            "Я подтянул карты к себе."
        "— Реванш. Без разговоров про засады, пока не доиграем второй кон":
            # DOCX 3.0: абзац 22440
            "Я указал на колоду."
            # DOCX 3.0: абзац 22441
            ns_semyon "Реванш."
            # DOCX 3.0: абзац 22441
            ns_semyon "Без разговоров про засады, пока не доиграем второй кон."
            # DOCX 3.0: абзац 22442
            ns_a2 "Не можешь смириться с поражением?"
            # DOCX 3.0: абзац 22443
            ns_semyon "Не могу уйти, пока не выясню, правда ли настолько плохо играю."
            # DOCX 3.0: абзац 22444
            ns_a2 "Шесть карт в руках, а по лицу уже диагноз ставить можно."
            # DOCX 3.0: абзац 22445
            ns_semyon "Вот сейчас и проверим, какой из тебя диагност."
            # DOCX 3.0: абзац 22446
            "Она усмехнулась и сдвинула колоду в мою сторону."
            # DOCX 3.0: абзац 22447
            ns_a2 "Раздавай."
            # DOCX 3.0: абзац 22448
            "Я забрал карты, заранее решив, что в этот раз по мастям ничего раскладывать не стану."
            # DOCX 3.0: абзац 22449
            "Посмотрим, что она теперь прочтёт по моему взгляду."
    window auto
    # DOCX 22451: Общая ветка
    # DOCX 3.0: абзац 22452
    "Я поделил колоду на две стопки и перемешал их прямо на ящике, придерживая правой ладонью."
    # DOCX 3.0: абзац 22453
    "Вышло не слишком изящно, зато ни одна карта не улетела на землю."
    # DOCX 3.0: абзац 22454
    "A2 терпеливо дождалась, пока я управлюсь."
    # DOCX 22455: SFX шелест игральных карт
    # DOCX 3.0: абзац 22456
    "Раздав нам по шесть, я перевернул следующую карту."
    # DOCX 3.0: абзац 22457
    "На этот раз открылась червовая восьмёрка."
    # DOCX 3.0: абзац 22458
    ns_semyon "Опять черви."
    # DOCX 3.0: абзац 22459
    ns_a2 "Чем тебе черви не угодили?"
    # DOCX 3.0: абзац 22460
    ns_semyon "Ничем."
    # DOCX 3.0: абзац 22460
    ns_semyon "Просто надеюсь, в этот раз они встанут на мою сторону."
    # DOCX 3.0: абзац 22461
    "Я подобрал свои карты, нарочно оставляя козыри вперемешку с остальной мелочью."
    # DOCX 3.0: абзац 22462
    "A2 бросила взгляд на мой веер."
    # DOCX 3.0: абзац 22463
    ns_a2 "Уже перетасовал?"
    # DOCX 3.0: абзац 22464
    ns_semyon "Ничего не знаю."
    # DOCX 3.0: абзац 22464
    ns_semyon "Все сведения о расположении карт засекречены."
    # DOCX 3.0: абзац 22465
    "Она усмехнулась."
    # DOCX 22466: Пауза
    # DOCX 3.0: абзац 22467
    "В этот раз игра пошла куда бодрее."
    # DOCX 3.0: абзац 22468
    "Я старался смотреть на карты на ящике, а не на те, которыми собирался крыть."
    # DOCX 3.0: абзац 22468
    "Иногда даже специально задерживал взгляд на противоположном краю веера."
    # DOCX 3.0: абзац 22469
    "После очередного удачного отбоя A2 прищурилась."
    # DOCX 3.0: абзац 22470
    ns_a2 "Хитришь?"
    # DOCX 3.0: абзац 22471
    ns_semyon "Учусь у лучших."
    # DOCX 3.0: абзац 22472
    "Она собрала очередную стопку отбитых карт и отложила рядом с коробкой."
    # DOCX 3.0: абзац 22473
    "К тому моменту, как колода кончилась, карт у нас на руках было примерно поровну."
    # DOCX 3.0: абзац 22474
    "Червового туза A2 уже сбросила в одном из прошлых розыгрышей — я это отлично запомнил, потому что им она накрыла мою червовую даму."
    # DOCX 3.0: абзац 22475
    "Теперь у меня оставался король червей."
    # DOCX 3.0: абзац 22476
    "Дождавшись своей очереди, я неожиданно выложил его на ящик."
    # DOCX 3.0: абзац 22477
    "A2 посмотрела на карту."
    # DOCX 3.0: абзац 22478
    "Потом перебрала оставшиеся у себя в руке."
    # DOCX 3.0: абзац 22479
    ns_semyon "Ну?"
    # DOCX 3.0: абзац 22480
    ns_a2 "Не торопись."
    # DOCX 3.0: абзац 22481
    "Я откинулся назад на ступеньке."
    # DOCX 3.0: абзац 22482
    ns_semyon "Знакомая фраза."
    # DOCX 3.0: абзац 22483
    "Она ещё раз проверила свои карты и наконец потянулась к червовому королю."
    # DOCX 3.0: абзац 22484
    ns_a2 "Беру."
    # DOCX 3.0: абзац 22485
    "Я еле сдержал довольную ухмылку."
    # DOCX 3.0: абзац 22486
    ns_semyon "Вот оно!"
    # DOCX 3.0: абзац 22486
    ns_semyon "Наконец-то!"
    # DOCX 3.0: абзац 22487
    ns_a2 "Чего радуешься?"
    # DOCX 3.0: абзац 22487
    ns_a2 "Ещё не выиграл."
    # DOCX 3.0: абзац 22488
    "Она забрала короля, и ход снова остался за мной."
    # DOCX 3.0: абзац 22489
    "Я выложил трефовую семёрку."
    # DOCX 3.0: абзац 22490
    "A2 без труда накрыла её десяткой."
    # DOCX 3.0: абзац 22491
    "Подкидывать было нечего."
    # DOCX 3.0: абзац 22492
    "Она смахнула карты в отбой и перехватила ход."
    # DOCX 22493: Пауза
    # DOCX 3.0: абзац 22494
    "В какой-то миг мне всерьёз показалось, что я и правда отыграюсь."
    # DOCX 3.0: абзац 22495
    "На руках оставалась одна-единственная карта — пиковая девятка."
    # DOCX 3.0: абзац 22496
    "У A2 тоже оставалась последняя."
    # DOCX 3.0: абзац 22497
    "Я по привычке старался не смотреть на свою девятку, хоть прятать её теперь не имело никакого смысла."
    # DOCX 3.0: абзац 22498
    "A2 положила на ящик короля червей — ровно того, которого я сам заставил её забрать пару минут назад."
    # DOCX 3.0: абзац 22499
    "Я несколько секунд молча смотрел на неё."
    # DOCX 3.0: абзац 22500
    ns_semyon "Да вы издеваетесь."
    # DOCX 3.0: абзац 22501
    ns_a2 "Крой."
    # DOCX 3.0: абзац 22502
    "Я развернул свою девятку рубашкой к себе."
    # DOCX 3.0: абзац 22503
    ns_semyon "Вот этим?"
    # DOCX 3.0: абзац 22504
    "Она рассмеялась."
    # DOCX 3.0: абзац 22505
    ns_a2 "Нечем — забирай."
    # DOCX 3.0: абзац 22506
    "Я забрал короля, а A2 показала мне пустые ладони."
    # DOCX 3.0: абзац 22507
    ns_a2 "Всё."
    # DOCX 3.0: абзац 22508
    ns_semyon "Обидно."
    # DOCX 3.0: абзац 22508
    ns_semyon "Почти вышло."
    # DOCX 3.0: абзац 22509
    ns_a2 "Почти."
    # DOCX 3.0: абзац 22510
    "Я бросил оставшиеся карты на ящик."
    # DOCX 3.0: абзац 22511
    ns_semyon "Зато в этот раз ты не смогла прочитать мою тактику по глазам."
    # DOCX 3.0: абзац 22512
    ns_a2 "Зато по твоему лицу сейчас прекрасно виден итоговый счёт."
    # DOCX 3.0: абзац 22513
    "Я рассмеялся."
    # DOCX 3.0: абзац 22514
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 22514
    ns_semyon "Заслуженная победа."
    # DOCX 3.0: абзац 22515
    "Она собрала карты, сложила их с отбоем и пару раз стукнула колодой о ящик, выравнивая стопку."
    # DOCX 3.0: абзац 22516
    "Я подобрал с крышки коробки оба огрызка."
    # DOCX 3.0: абзац 22517
    ns_semyon "Куда это выкинуть?"
    # DOCX 3.0: абзац 22518
    "A2 кивнула на дорожку у соседнего домика."
    # DOCX 3.0: абзац 22519
    ns_a2 "Там урна стоит."
    # DOCX 3.0: абзац 22520
    "Пока я сбегал к урне, она убрала колоду обратно в коробку."
    # DOCX 3.0: абзац 22521
    "Когда я вернулся, A2 уже стояла у крыльца и отряхивала юбку."
    # DOCX 3.0: абзац 22522
    "Я остановился рядом."
    # DOCX 3.0: абзац 22523
    ns_semyon "Ну что, на сегодня карточный клуб закрыт?"
    # DOCX 3.0: абзац 22524
    "A2 сунула коробку в карман."
    # DOCX 3.0: абзац 22525
    ns_a2 "Пока да."
    # DOCX 3.0: абзац 22525
    ns_a2 "Перед закатом ещё загляну к старой скамейке у опушки."
    # DOCX 3.0: абзац 22526
    ns_semyon "А Белая разве не просила туда не ходить?"
    # DOCX 3.0: абзац 22527
    ns_a2 "Скамейка на разрешённом участке."
    # DOCX 3.0: абзац 22527
    ns_a2 "За границу я не полезу."
    # DOCX 3.0: абзац 22528
    "Она придвинула перевёрнутый ящик ближе к стене домика, чтобы не мешал проходу."
    if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "distance":
        # DOCX 3.0: абзац 22530
        ns_semyon "Понятно."
        # DOCX 3.0: абзац 22531
        "Она уже повернулась к дорожке."
        # DOCX 3.0: абзац 22532
        ns_semyon "Если подойду туда перед закатом, прогонишь?"
        # DOCX 3.0: абзац 22533
        "A2 притормозила."
        # DOCX 3.0: абзац 22534
        ns_a2 "Если придёшь молча и без глупых речей — не прогоню."
        # DOCX 3.0: абзац 22535
        ns_semyon "Учту."
        # DOCX 3.0: абзац 22536
        "Она кивнула и пошла к дорожке."
        # DOCX 3.0: абзац 22537
        "Я не стал увязываться следом."
        # DOCX 3.0: абзац 22537
        "До заката времени ещё хватало, да и приглашением эти слова назвать было трудно."
        # DOCX 3.0: абзац 22538
        "Хотя и отказом они тоже не были."
    else:
        # DOCX 3.0: абзац 22540
        ns_semyon "Компания тебе там не помешает?"
        # DOCX 3.0: абзац 22541
        "A2 остановилась у самого угла домика."
        # DOCX 3.0: абзац 22542
        ns_a2 "Если не потащишь за собой очередное собрание — нет."
        # DOCX 3.0: абзац 22543
        ns_semyon "Могу вообще ничего не обсуждать."
        # DOCX 3.0: абзац 22544
        ns_a2 "Вот и проверим."
        # DOCX 3.0: абзац 22545
        "Она поправила карман с карточной коробкой."
        # DOCX 3.0: абзац 22546
        ns_a2 "Приходи перед закатом."
        # DOCX 3.0: абзац 22546
        ns_a2 "Только ждать до темноты не стану."
        # DOCX 3.0: абзац 22547
        ns_semyon "Постараюсь не опоздать."
        # DOCX 3.0: абзац 22548
        ns_a2 "Постарайся."
        # DOCX 3.0: абзац 22549
        "Она усмехнулась и скрылась за углом домика."
    # DOCX 22551: HIDE A2
    hide ns_d1_a2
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
    # DOCX 3.0: абзац 22552
    "Я остался у заднего крыльца."
    # DOCX 3.0: абзац 22553
    "На перевёрнутом ящике темнели два небольших влажных пятна от яблок."
    # DOCX 3.0: абзац 22554
    "Я стёр их с досок краем старой газеты."
    # DOCX 3.0: абзац 22554
    "На скамейке у опушки мне ещё предстояло узнать, сколько места она оставит рядом с собой."
    # DOCX 22555: BG дорожка между жилыми домиками, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 22556
    "Я вышел на аллею и направился в сторону площади."
    # DOCX 22557: JUMP V6D4_A2_EVE
    jump ns_lit_d4_a2e1
