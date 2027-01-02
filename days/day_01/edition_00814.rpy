# -*- coding: utf-8 -*-
label ns_ed_1_00814:
    pass
    $ save_name = "Сцена 2. Правила совместного проживания"
    $ ns_d1_scene_name = "Сцена 2. Правила совместного проживания"
    $ ns_v611_scene = "Сцена 2. Правила совместного проживания"
    # Музыкальный акцент: Практический разговор о совместном проживании — без непрерывной подложки.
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
    # Ремарка сценария: Объединение веток.
    # DOCX служебная ремарка, абзац 1344: Фон: интерьер пионерского домика Семёна и 9S, утро (новая сцена — описана в Сцене 3)
    # DOCX служебная ремарка, абзац 1345: Спрайт: 9S у письменного стола (спокойный, дружелюбный)
    # DOCX 3.0: абзац 1346
    "Я сел на край матраса."
    # DOCX 3.0: абзац 1348
    "Радиоприёмник остался у края стола, коробку с отвёртками сосед убрал под стол."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1349
    ns_nines "Кстати, если захочешь что-нибудь почитать или написать, пользуйся столом."
    # DOCX 3.0: абзац 1350
    ns_nines "Он общий."
    # DOCX 3.0: абзац 1351
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 1351
    ns_semyon "А какие-нибудь особые правила проживания у тебя есть?"
    # DOCX 3.0: абзац 1352
    "9S на секунду завис, явно не ожидая такого вопроса."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1353
    ns_nines "Особые правила?"
    # DOCX 3.0: абзац 1354
    ns_semyon "Ну, во сколько ложиться, когда вставать, куда носки складывать…"
    # DOCX 3.0: абзац 1355
    "Он посмотрел на меня так, будто я спросил про расписание электричек на Марс."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1356
    ns_nines "А зачем мне решать, куда ты будешь складывать свои носки?"
    # DOCX 3.0: абзац 1357
    ns_semyon "Отличный ответ."
    # DOCX 3.0: абзац 1357
    ns_semyon "Мне нравится."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 1358: Спрайт: 9S улыбается, прислоняется к краю стола
    # DOCX 3.0: абзац 1359
    "9S усмехнулся и прислонился к краю стола."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1360
    ns_nines "Главное, чтобы мы друг другу не мешали."
    # DOCX 3.0: абзац 1361
    ns_nines "Остальное, думаю, по ходу решим."
    # DOCX 3.0: абзац 1362
    "Я откинулся назад, опираясь руками на кровать."
    # DOCX 3.0: абзац 1365
    "Никаких проверок порядка в тумбочке и допросов, почему я вернулся в домик на пять минут позже отбоя."
    # DOCX 3.0: абзац 1366
    "Жить в комнате с нормальным человеком, а не с ходячим уставом — уже само по себе неплохой поворот."
    # DOCX 3.0: абзац 1367
    "Может, эта смена и правда окажется не такой уж паршивой."
    # DOCX 3.0: абзац 1368
    "Хотя делать выводы после знакомства с одним соседом рановато."
    # DOCX 3.0: абзац 1369
    "Я уже достаточно раз наступал в этом лагере на грабли, чтобы не радоваться раньше обеда."
    # DOCX 3.0: абзац 1370
    "9S глянул на мой пионерский галстук."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1371
    ns_nines "А ты уже раньше бывал в пионерских лагерях?"
    # DOCX 3.0: абзац 1372
    ns_semyon "Бывал."
    # DOCX 3.0: абзац 1372
    ns_semyon "И не один раз."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1373
    ns_nines "Правда?"
    # DOCX 3.0: абзац 1373
    ns_nines "А чем вы там занимались?"
    # DOCX 3.0: абзац 1374
    "Он спрашивал не из вежливости — по глазам было видно, что ему правда интересно, как всё устроено в других местах."
    # DOCX 3.0: абзац 1375
    ns_semyon "Да примерно тем же, чем и здесь."
    # DOCX 3.0: абзац 1375
    ns_semyon "Зарядка, кружки, уборка территории."
    # DOCX 3.0: абзац 1376
    ns_semyon "Иногда дискотеки устраивали."
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 1377: Спрайт: 9S оживляется
    # DOCX 3.0: абзац 1378
    ns_nines "Дискотеки?"
    # DOCX 3.0: абзац 1379
    "Он сразу подобрался."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1380
    ns_nines "А ты умеешь танцевать?"
    # DOCX 3.0: абзац 1381
    "Я представил себя посреди танцплощадки, где вокруг прыгает пол-лагеря, и покачал головой."
    # DOCX 3.0: абзац 1382
    ns_semyon "Если мои движения вообще можно считать танцем."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 1383: Спрайт: 9S смеётся
    # DOCX 3.0: абзац 1384
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1385
    ns_nines "Тогда нас двое."
    # DOCX 3.0: абзац 1386
    ns_semyon "Значит, хотя бы в этом мы уже нашли общий язык."
    # DOCX 3.0: абзац 1387
    ns_nines "Получается, так!"
    # DOCX 3.0: абзац 1388
    "В домике повисла короткая, нормальная тишина."
    # DOCX 3.0: абзац 1392
    "9S просто болтал."
    # DOCX 3.0: абзац 1394
    "Ему просто было интересно."
    # DOCX 3.0: абзац 1395
    "После всего, что свалилось на меня с самого утра, такой простой разговор оказался лучшим началом дня."
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.02
    # DOCX служебная ремарка, абзац 1396: Звук: протяжный сигнал пионерского горна со стороны центральной площади
    # DOCX 3.0: абзац 1397
    "Со стороны площади донёсся протяжный звук горна."
    # DOCX 3.0: абзац 1398
    "Я повернул голову к окну."
    # DOCX 3.0: абзац 1399
    "Знакомая мелодия, от которой у любого, кто провёл в «Совёнке» больше пары дней, уже вырабатывается рефлекс."
    # DOCX 3.0: абзац 1400
    "На этот раз, к счастью, звали не на зарядку."
    # DOCX 3.0: абзац 1401
    "9S тоже глянул в окно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1402
    ns_nines "О, уже завтрак!"
    # DOCX 3.0: абзац 1403
    "Он оттолкнулся от стола и повернулся ко мне."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1404
    ns_nines "Пойдём вместе?"
    # DOCX 3.0: абзац 1404
    ns_nines "Заодно познакомлю тебя с остальными."
    # DOCX 3.0: абзац 1405
    "Я встал с кровати и одёрнул рубашку."
    # DOCX 3.0: абзац 1406
    ns_semyon "А почему бы и нет?"
    # DOCX 3.0: абзац 1406
    ns_semyon "Есть уже прилично хочется."
    # DOCX 3.0: абзац 1407
    ns_nines "Тогда пошли."
    # DOCX 3.0: абзац 1408
    "Он шагнул к двери, взялся за ручку и вдруг остановился."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1409
    ns_nines "Ключ тебе командующая выдала?"
    # DOCX 3.0: абзац 1410
    "Я полез в карман и показал ему ключ с биркой."
    # DOCX 3.0: абзац 1411
    ns_semyon "Вот."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1412
    ns_nines "Отлично."
    # DOCX 3.0: абзац 1412
    ns_nines "Тогда не придётся искать друг друга по всему лагерю."
    # DOCX служебная ремарка, абзац 1413: Звук: скрип открывающейся двери, шаги по деревянному крыльцу
    # DOCX служебная ремарка, абзац 1414: Переход: dissolve
    # DOCX служебная ремарка, абзац 1415: Фон: ext_houses_day — крыльцо и дорожка между жилыми домиками, солнечное утро (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 1416: Музыка: лёгкая утренняя тема лагеря
    # DOCX 3.0: абзац 1417
    "9S открыл дверь и вышел на крыльцо."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1418
    "Я вышел следом, придерживая створку, чтобы не хлопнула по спине."
    # DOCX 3.0: абзац 1419
    "Снаружи солнце уже хорошо прогрело дорожку между домиками."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 1420
    "9S дождался меня, достал свой ключ и запер дверь."
    # DOCX 3.0: абзац 1421
    "Дёрнул ручку, проверяя замок, убрал ключ в карман и повернулся ко мне."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1422
    ns_nines "Ну что, готов знакомиться с нашим отрядом?"
    # DOCX 3.0: абзац 1423
    ns_semyon "А много вас?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1424
    ns_nines "Не очень."
    # DOCX 3.0: абзац 1424
    ns_nines "Думаю, за завтраком почти всех увидишь."
    # DOCX 3.0: абзац 1425
    "Он пошёл по дорожке, и я двинулся рядом."
    # DOCX 3.0: абзац 1426
    "2B, 9S, командующая Белая…"
    # DOCX 3.0: абзац 1427
    "Интересно, какие ещё имена меня сегодня ждут?"
    jump ns_ed_1_00871
