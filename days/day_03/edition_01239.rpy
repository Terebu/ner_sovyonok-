# -*- coding: utf-8 -*-
label ns_ed_3_01239:
    pass
    $ save_name = "D3-03B-2 — Последняя страница отрывка"
    $ ns_d1_scene_name = "D3-03B-2 — Последняя страница отрывка"
    $ ns_v611_scene = "D3-03B-2"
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
    $ ns_edition_flags['day3_nines_reading'] = 1
    # DOCX служебная ремарка, абзац 11243: Вариант 2. Последняя страница отрывка
    # DOCX 3.0: абзац 11244
    "Я снова посмотрел на два оставшихся стула."
    # DOCX 3.0: абзац 11245
    ns_semyon "Ты иди, начинай."
    # DOCX 3.0: абзац 11245
    ns_semyon "Я сейчас с ними разберусь и сразу подтянусь."
    # DOCX 3.0: абзац 11246
    "Девятка проследил за моим взглядом."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11247
    ns_nines "Ладно."
    # DOCX 3.0: абзац 11247
    ns_nines "Только я не знаю точно, сколько минут каждому дадут."
    # DOCX 3.0: абзац 11248
    ns_semyon "Не страшно."
    # DOCX 3.0: абзац 11248
    ns_semyon "Постараюсь успеть."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11249
    ns_nines "Тогда до встречи на сцене!"
    # DOCX 3.0: абзац 11250
    "Он пошёл к ступенькам, а я взялся за первый стул."
    # DOCX 3.0: абзац 11251
    "Подхватив его за спинку и край сиденья, я понёс груз к дальнему зрительскому ряду."
    # DOCX 3.0: абзац 11252
    "Возле одной из скамеек пришлось затормозить."
    # DOCX 3.0: абзац 11253
    "Двое пионеров как раз перебирались поближе к сцене и оставили посреди дорожки сумку."
    # DOCX 3.0: абзац 11254
    ns_semyon "Ребят, пропустите?"
    # DOCX 3.0: абзац 11255
    "Один из них оглянулся."
    # DOCX 3.0: абзац 11256
    ns_pioneer "Ой, сейчас."
    # DOCX 3.0: абзац 11257
    "Он подхватил сумку и отступил в сторону."
    # DOCX 3.0: абзац 11258
    "Я кивнул в благодарность и прошёл дальше."
    # DOCX 3.0: абзац 11259
    "Поставив стул на отведённое место, я проверил зазор до соседней скамейки — проход оставался широким."
    # DOCX 3.0: абзац 11260
    "Со стороны сцены раздался ровный голос 21O."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 11261
    ns_twentyone "Следующий отрывок прочитает 9S."
    # DOCX 3.0: абзац 11262
    "Я оглянулся."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_neutral',):
        show ns_ed_nines pioneer_reading_neutral as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11263
    "Девятка уже поднимался по ступенькам с книгой под мышкой."
    # DOCX 3.0: абзац 11264
    "Так."
    # DOCX 3.0: абзац 11264
    "Минус один стул."
    # DOCX 3.0: абзац 11265
    "Я быстрым шагом вернулся за вторым."
    # DOCX 3.0: абзац 11266
    "Пока шёл мимо рядов, из колонки донеслось знакомое название."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11267
    ns_nines "Рассказ называется «Чёрный слон»."
    # DOCX 3.0: абзац 11268
    "Я улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11269
    "Начало-то я уже знал."
    # DOCX 3.0: абзац 11270
    "Главное — поспеть к новой части."
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 11271
    "Девятка начал читать."
    # DOCX 3.0: абзац 11272
    "Голос его чисто разносился по всей площадке, но когда я завернул за боковую стенку эстрады, часть слов заглушили деревянные доски."
    # DOCX 3.0: абзац 11273
    "Подхватив второй стул обеими руками, я потопал обратно."
    # DOCX 3.0: абзац 11274
    "На этот раз дорога оказалась свободной."
    # DOCX 3.0: абзац 11275
    "Со стороны скамеек донёсся дружный смех нескольких человек."
    # DOCX 3.0: абзац 11276
    "Я ускорил шаг."
    # DOCX 3.0: абзац 11277
    "Похоже, слон уже благополучно добрался до платформы."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 11278
    "Опустив стул рядом с первым, я сразу заметил, что одна ножка попала на толстый сосновый корень, вылезший из земли."
    # DOCX 3.0: абзац 11279
    "Стоило слегка надавить на сиденье, как стул неприятно качнулся."
    # DOCX 3.0: абзац 11280
    "Только этого вечером и не хватало."
    # DOCX 3.0: абзац 11281
    "Живо представляю лицо 2B, если какой-нибудь зритель посреди лирического отрывка рухнет вместе со стулом в траву."
    # DOCX 3.0: абзац 11282
    "Я приподнял стул и сдвинул его вбок, на ровный участок земли."
    # DOCX 3.0: абзац 11283
    "Снова нажал на сиденье — стоит как влитой."
    # DOCX 3.0: абзац 11284
    "Проверил заодно первый стул, убедился, что оба не перекрывают проход, и наконец поспешил к слушателям."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 11285
    "Когда я добрался до свободного края скамейки, Девятка уже перелистывал страницу."
    # DOCX 3.0: абзац 11286
    "Я тихо присел."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11287
    ns_nines "«До соседней станции было семь километров. Смотритель посмотрел на табличку, затем на слона и впервые за двадцать лет задумался, не проще ли ему самому отправиться туда пешком»."
    # DOCX 3.0: абзац 11288
    "Я удивлённо нахмурился."
    # DOCX 3.0: абзац 11289
    "Какую ещё табличку?"
    # DOCX служебная ремарка, абзац 11290: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11291
    if (ns_edition_route == 1):
        "Вчера мы остановились на том, что слон просто ждал отменённого четвергового поезда."
    # DOCX служебная ремарка, абзац 11292: ELSE
    # DOCX 3.0: абзац 11293
    if not (ns_edition_route == 1):
        "Пока я тут воевал с мебелью и сосновым корнем, слон уже успел раздобыть где-то станционный указатель."
    # DOCX служебная ремарка, абзац 11294: END
    # DOCX 3.0: абзац 11295
    "Пока я отсутствовал, сюжет явно рванул вперёд на всех парах."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11296
    ns_nines "«Он запер будку, повесил на дверь объявление о временном отсутствии и отправился вслед за слоном. Ведро осталось на платформе»."
    # DOCX 3.0: абзац 11297
    "Девятка поднял взгляд от книги."
    # DOCX служебная ремарка, абзац 11298: Звук: аплодисменты зрителей
    # DOCX 3.0: абзац 11299
    "Несколько человек зааплодировали."
    # DOCX 3.0: абзац 11300
    "Я честно захлопал вместе со всеми, хотя понятия не имел, с чего вдруг смотритель бросил свою станцию и ушёл в закат."
    # DOCX 3.0: абзац 11301
    "Зато оба стула в заднем ряду стояли идеально ровно."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11302
    "Девятка выхватил меня глазами среди слушателей и улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11303
    "К ступенькам подошла 21O."
    show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 11304
    ns_twentyone "Хорошо получилось."
    # DOCX 3.0: абзац 11304
    ns_twentyone "Только в последнем абзаце читай немного медленнее — там несколько действий подряд."
    # DOCX 3.0: абзац 11305
    ns_nines "Хорошо, обязательно учту."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11306
    "Он положил закладку между листами, закрыл книгу и спустился вниз."
    # DOCX 3.0: абзац 11307
    "Я встал ему навстречу."
    # DOCX 3.0: абзац 11308
    ns_semyon "Ну что, с боевым крещением на сцене?"
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11309: Спрайт: 9S — довольная улыбка
    # DOCX 3.0: абзац 11310
    ns_nines "Ага!"
    # DOCX 3.0: абзац 11310
    ns_nines "Даже ни разу не сбился."
    # DOCX 3.0: абзац 11311
    "Он глянул на дальний ряд."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11312
    ns_nines "Со стульями разобрался?"
    # DOCX 3.0: абзац 11313
    ns_semyon "Полностью."
    # DOCX 3.0: абзац 11313
    ns_semyon "Ни один не качается, хоть проверяй."
    # DOCX 3.0: абзац 11314
    "Я ткнул пальцем в книгу."
    # DOCX 3.0: абзац 11315
    ns_semyon "Только объясни мне одну вещь: каким чудом смотритель в итоге сорвался с места и пошёл куда-то за слоном?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11316
    "Девятка рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11317
    ns_nines "Ты на какой строчке успел сесть?"
    # DOCX 3.0: абзац 11318
    ns_semyon "Когда они уже собрались топать семь километров до соседней станции."
    # DOCX 3.0: абзац 11318
    ns_semyon "До этого я за стенкой только обрывки фраз ловил."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11319
    ns_nines "Ха, значит, самый сок ты и пропустил."
    # DOCX 3.0: абзац 11320
    ns_semyon "Я так и понял."
    # DOCX 3.0: абзац 11320
    ns_semyon "Может, перечитаешь мне пропущенное?"
    # DOCX 3.0: абзац 11321
    "Он приоткрыл книгу, но увидел, что по ступенькам уже поднимается следующая участница, и снова захлопнул её."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11322
    ns_nines "Давай не прямо сейчас."
    # DOCX 3.0: абзац 11322
    ns_nines "Я только что весь кусок вслух прогнал, горло просит передышки."
    # DOCX 3.0: абзац 11323
    ns_semyon "Да, конечно, извини."
    # DOCX 3.0: абзац 11324
    ns_nines "Слушай, давай завтра вместе дочитаем?"
    # DOCX 3.0: абзац 11324
    ns_nines "Я закладку трогать не буду."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11325
    ns_semyon "Нечестно — ты теперь уже знаешь, что там в середине."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11326: Спрайт: 9S — весёлая улыбка
    # DOCX 3.0: абзац 11327
    ns_nines "Зато ты не знаешь, так что интрига жива!"
    # DOCX 3.0: абзац 11328
    ns_semyon "Аргумент."
    # DOCX 3.0: абзац 11328
    ns_semyon "Тогда до завтра ни слова спойлеров."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11329
    ns_nines "Договорились!"
    # DOCX 3.0: абзац 11330
    "Следующая девушка уже поправляла микрофон, поэтому мы тихо отошли к дальнему краю площадки."
    # DOCX 3.0: абзац 11331
    ns_semyon "Надо же было так бездарно пропустить самую интересную страницу."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11332
    ns_nines "Так я же вечером этот же отрывок снова буду читать!"
    # DOCX 3.0: абзац 11332
    ns_nines "Услышишь целиком, с первого слова."
    # DOCX 3.0: абзац 11333
    "Я замер на полшаге."
    # DOCX 3.0: абзац 11334
    ns_semyon "Точно!"
    # DOCX 3.0: абзац 11334
    ns_semyon "А я уже успел расстроиться."
    # DOCX 3.0: абзац 11335
    "Он рассмеялся."
    # DOCX 3.0: абзац 11336
    "Я глянул на часы — до ужина ещё оставался приличный кусок дня."
    # DOCX 3.0: абзац 11337
    ns_semyon "Чем теперь займёшься?"
    # DOCX 3.0: абзац 11338
    "Девятка приподнял книгу."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11339
    ns_nines "Посижу где-нибудь в тени, передохну."
    # DOCX 3.0: абзац 11339
    ns_nines "Потом вернусь сюда перед началом."
    # DOCX 3.0: абзац 11340
    "Я кивнул на свободную скамейку под деревьями."
    # DOCX 3.0: абзац 11341
    ns_semyon "Тогда предлагаю хотя бы минут десять вообще ничего не таскать, не чинить и не проверять."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11342
    ns_nines "Обеими руками за!"
    # DOCX 3.0: абзац 11343
    "Мы сели на скамейку."
    # DOCX 3.0: абзац 11344
    "Девятка положил закрытую книгу себе на колени, а я с удовольствием вытянул ноги."
    # DOCX 3.0: абзац 11345
    "Со сцены негромко доносился голос очередной участницы."
    # DOCX 3.0: абзац 11346
    "Ветерок шевелил листья над головой, пропуская редкие солнечные лучи."
    # DOCX 3.0: абзац 11347
    "Вечером я наконец услышу весь отрывок целиком, без пробелов."
    # DOCX 3.0: абзац 11348
    "А пока можно было просто сидеть рядом с Девяткой и спокойно отдыхать перед ужином."
    # DOCX служебная ремарка, абзац 11349: Пауза
    # DOCX 3.0: абзац 11350
    "И всё-таки любопытно: куда вообще может отправиться слон, который не дождался своего поезда?"
    # DOCX 3.0: абзац 11351
    "Ужасно хотелось узнать продолжение."
    # DOCX 3.0: абзац 11352
    "А ведь ещё вчера утром я готов был поклясться, что до конца смены мы с Девяткой будем разговаривать исключительно про радиодетали и провода."
    jump ns_ed_3_03008
    jump ns_ed_3_01329
