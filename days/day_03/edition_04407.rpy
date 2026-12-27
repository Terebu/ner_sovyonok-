# -*- coding: utf-8 -*-
label ns_ed_3_04407:
    pass
    $ save_name = "D3-06A — Кому нужен человек"
    $ ns_d1_scene_name = "D3-06A — Кому нужен человек"
    $ ns_v611_scene = "D3-06A"
    # Музыкальный акцент: Укрытие после спасения: напряжённый разговор и осмотр выхода без подложки боя.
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
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg07_arch_cabinet_closed', transition=Dissolve(.75))
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('STOP')
    if ns_edition_route == 0:
        show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.5)
    elif ns_edition_route == 1:
        show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    elif ns_edition_route == 2:
        show ns_ed_a2 automata_idle_skeptical as ns_d1_a2 at ns_middle(0.84)
    elif ns_edition_route == 3:
        show ns_ed_sixo automata_shy_upset as ns_d1_sixo at ns_middle(0.84)
    elif ns_edition_route == 4:
        show ns_ed_twentyone automata_reserved_strict as ns_d1_twentyone at ns_middle(0.84)
    elif ns_edition_route == 5:
        show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.84)
    elif ns_edition_route == 6:
        show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
    elif ns_edition_route == 7:
        show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.84)
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_a2 as ns_d1_a2 at ns_middle(.5)
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_devola as ns_d1_devola at ns_middle(.5)
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_popola as ns_d1_popola at ns_middle(.5)
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_sixo as ns_d1_sixo at ns_middle(.5)
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob'):
        show ns_ed_white as ns_d1_white at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 15230: Фон: полутёмное пространство под бетонной аркой разрушенного здания / SFX: приглушённые неровные металлические шаги снаружи
    # DOCX 3.0: абзац 15231
    "Я стоял у внутренней стены, пытаясь окончательно выровнять дыхание."
    # DOCX 3.0: абзац 15232
    "Левое запястье по-прежнему саднило: стоило провернуть кисть, как царапина тут же напоминала о себе."
label ns_ed_3_04413:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04416
    # DOCX служебная ремарка, абзац 15233: IF Семёна привела под арку Попола
    # DOCX 3.0: абзац 15234
    "Правой рукой я придерживал платок, которым Попола прикрыла ссадину."
    # DOCX 3.0: абзац 15235
    "Ткань держалась ровно."
    # DOCX 3.0: абзац 15236
    "Я на миг ослабил пальцы, проверил, не сползает ли край, и снова прижал платок к запястью."
label ns_ed_3_04416:
    pass
    # DOCX служебная ремарка, абзац 15237: END
    # DOCX 3.0: абзац 15238
    "С улицы всё ещё долетали тяжёлые металлические шаги."
    # DOCX 3.0: абзац 15239
    "Вот только теперь ритм сбился: иногда между ударами тянулось несколько секунд, а иногда они ложились почти внахлёст."
    # DOCX 3.0: абзац 15240
    "Я прислушался."
    # DOCX 3.0: абзац 15241
    "Один удар."
    # DOCX 3.0: абзац 15242
    "Следом ещё два, почти одновременно."
    # DOCX 3.0: абзац 15243
    "Похоже, та машина снаружи уже не одна."
    # DOCX 3.0: абзац 15244
    "Проверять эту догадку лично не тянуло вообще."
label ns_ed_3_04421:
    pass
    if not (ns_edition_route == 0):
        jump ns_ed_3_04432
    # DOCX служебная ремарка, абзац 15245: IF Семёна привела под арку 2B
    # DOCX 3.0: абзац 15246
    "Из бокового прохода донёсся быстрый топот."
    # DOCX 3.0: абзац 15247
    "2B мгновенно развернулась на звук, а я сам вжался спиной в стену."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15248
    ns_nines "2B!"
    # DOCX 3.0: абзац 15248
    ns_nines "Это я!"
    # DOCX служебная ремарка, абзац 15249: Новый спрайт (нет в оригинальном БЛ): 9S в чёрной куртке с высоким воротником и серебристой вышивкой, чёрные перчатки, БЕЗ повязки
    # DOCX 3.0: абзац 15250
    "Из-за выступа появился беловолосый парень и, увидев меня, резко остановился."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15251
    ns_nines "Семён!"
    # DOCX 3.0: абзац 15251
    ns_nines "Нашли всё-таки!"
    # DOCX 3.0: абзац 15252
    ns_semyon "Девятка?!"
    # DOCX 3.0: абзац 15253
    "Я уже шагнул к нему, но 2B коротко указала на улицу."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.28)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.72)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15254
    ns_twob "Тише."
    # DOCX 3.0: абзац 15254
    ns_twob "Они ещё рядом."
    # DOCX 3.0: абзац 15255
    "Девятка сразу сбавил голос."
    # DOCX 3.0: абзац 15256
    ns_nines "Извини."
    # DOCX 3.0: абзац 15257
    "Он подошёл ко мне, а 2B вернулась на пост у края арки."
    # DOCX 3.0: абзац 15258
    "Я смотрел на соседа, не веря глазам: ещё одного знакомого человека посреди этих руин я точно не ждал."
    jump ns_ed_3_04457
label ns_ed_3_04432:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_04444
    # DOCX служебная ремарка, абзац 15259: END
    # DOCX служебная ремарка, абзац 15260: IF Семёна привёл под арку 9S
    # DOCX 3.0: абзац 15261
    "Из бокового прохода послышались быстрые шаги, и Девятка сразу обернулся на звук."
    $ ns_reveal_name('twob')
    # Оклик 2B из бокового прохода; её видимый вход описан ниже.
    # DOCX 3.0: абзац 15262
    ns_twob "9S?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15263
    ns_nines "Здесь!"
    # DOCX 3.0: абзац 15263
    ns_nines "Семён со мной!"
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.72)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 15264: Новый спрайт (нет в оригинальном БЛ): 2B в чёрном платье с длинными рукавами и ободком, БЕЗ повязки
    # DOCX 3.0: абзац 15265
    "Из прохода вышла 2B и, заметив меня у стены, остановилась."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15266
    ns_twob "Цел?"
    # DOCX 3.0: абзац 15267
    ns_semyon "Почти."
    # DOCX 3.0: абзац 15267
    ns_semyon "Запястье ободрал."
    # DOCX 3.0: абзац 15268
    "Я приподнял левую руку."
    # DOCX 3.0: абзац 15269
    "Она коротко глянула на царапину и перевела взгляд на выход."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15270
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 15270
    ns_twob "Оставайтесь пока внутри."
    # DOCX 3.0: абзац 15271
    "Она пошла к краю арки, а я проводил её глазами."
    # DOCX 3.0: абзац 15272
    ns_semyon "Девятка…"
    # DOCX 3.0: абзац 15273
    "Сосед повернулся ко мне, но вопрос так и застрял в горле."
    jump ns_ed_3_04457
label ns_ed_3_04444:
    pass
    if not (ns_edition_route not in (0, 1)):
        jump ns_ed_3_04457
    # DOCX служебная ремарка, абзац 15274: END
    # DOCX служебная ремарка, абзац 15275: IF Семёна привёл под арку другой персонаж
    # DOCX 3.0: абзац 15276
    "Из бокового прохода донеслись быстрые шаги."
    $ ns_reveal_name('twob')
    # Голос за углом; спрайты приходят вместе в следующем видимом действии.
    # DOCX 3.0: абзац 15277
    ns_twob "9S, сюда."
    # DOCX 3.0: абзац 15278
    "Я обернулся на знакомый голос."
    # DOCX служебная ремарка, абзац 15279: Новые спрайты (нет в оригинальном БЛ): 2B в чёрном платье с длинными рукавами и ободком и 9S в чёрной куртке с серебристой вышивкой и чёрных перчатках, оба БЕЗ повязок
    # DOCX 3.0: абзац 15280
    "Из-за угла вышла 2B, а сразу за ней — Девятка."
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 15281
    "Увидев меня у стены, оба остановились."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15282
    ns_nines "Семён!"
    # DOCX 3.0: абзац 15283
    "Он быстро подошёл ко мне."
    # DOCX 3.0: абзац 15284
    ns_semyon "Вы тоже здесь?!"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15285
    ns_twob "Да."
    # DOCX 3.0: абзац 15285
    ns_twob "Разговоры потом."
    # DOCX 3.0: абзац 15286
    "Она кивнула на боковой проход, откуда они только что выбрались."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15287
    ns_twob "Мы обошли перекрёсток через соседний корпус."
    # DOCX 3.0: абзац 15287
    ns_twob "Там пока чисто."
    # DOCX 3.0: абзац 15288
    "После этого 2B направилась к краю арки, а Девятка остался рядом со мной."
label ns_ed_3_04457:
    pass
    if ns_edition_route == 2:
        show ns_ed_a2 as ns_d1_a2 at ns_middle(.84)
    elif ns_edition_route == 3:
        show ns_ed_sixo as ns_d1_sixo at ns_middle(.84)
    elif ns_edition_route == 4:
        show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.84)
    elif ns_edition_route == 5:
        show ns_ed_white as ns_d1_white at ns_middle(.84)
    elif ns_edition_route == 6:
        show ns_ed_devola as ns_d1_devola at ns_middle(.84)
    elif ns_edition_route == 7:
        show ns_ed_popola as ns_d1_popola at ns_middle(.84)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 15289: END
    # DOCX 3.0: абзац 15290
    "Я перевёл взгляд с одного на другую."
    # DOCX 3.0: абзац 15291
    "На Девятке чёрная куртка с высоким воротником, на 2B вместо пионерской формы — чёрное платье."
    # DOCX 3.0: абзац 15292
    "Да что вообще творится с их одеждой сегодня?"
    # DOCX 3.0: абзац 15293
    ns_semyon "Вы…"
    # DOCX 3.0: абзац 15294
    "2B вскинула руку, требуя тишины."
    # DOCX 3.0: абзац 15295
    "Я замолчал."
    # DOCX 3.0: абзац 15296
    "Снаружи снова тяжело стукнули металлические ноги."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    # DOCX 3.0: абзац 15297
    "2B осторожно выглянула из-за бетонного края и несколько мгновений наблюдала за улицей."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15298
    ns_twob "Остановились."
    # DOCX 3.0: абзац 15299
    "Я осторожно подался ближе, оставаясь у неё за спиной, и сквозь край арки разглядел кусок перекрёстка."
    # DOCX 3.0: абзац 15300
    "Там теперь стояли три машины."
    # DOCX 3.0: абзац 15301
    "Одна — точная копия моей первой знакомой, две другие отличались и ростом, и формой корпуса."
    # DOCX 3.0: абзац 15302
    "Понять издалека, какая именно гналась за мной до самой арки, я не мог: на расстоянии они казались слишком похожими."
    # DOCX 3.0: абзац 15303
    "Ни одна не двигалась, но и уходить они явно не собирались."
    # DOCX 3.0: абзац 15304
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15305
    "Я вздрогнул."
    # DOCX 3.0: абзац 15306
    "Через пару секунд вторая отозвалась тем же словом."
    # DOCX 3.0: абзац 15307
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15308
    "Я отступил обратно в тень."
    # DOCX 3.0: абзац 15309
    ns_semyon "Чего им от меня вообще надо?"
    # DOCX 3.0: абзац 15310
    "2B не отрывала глаз от перекрёстка."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15311
    ns_twob "Пока не знаю."
    # DOCX 3.0: абзац 15311
    ns_twob "Не высовывайся."
    # DOCX 3.0: абзац 15312
    "Спокойнее от этого ответа, мягко говоря, не стало — хотя выходить и лично спрашивать у железных банок про их планы я всё равно не собирался."
    # DOCX служебная ремарка, абзац 15313: SFX: сухой металлический щелчок за спиной
    # DOCX 3.0: абзац 15314
    "Позади что-то сухо щёлкнуло."
    # DOCX 3.0: абзац 15315
    "Я резко развернулся."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 15316
    "Слава богу, это не ещё одна машина: Девятка стоял возле встроенного в стену металлического шкафа, который я раньше в полумраке даже не заметил."
    show ns_d1_bg v611_ext_ns_d3_bg07_arch_cabinet_open
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 15317
    "Дверца была приоткрыта, а внутри горел крошечный жёлтый огонёк."
    # DOCX 3.0: абзац 15318
    "Среди облупленных, пыльных бетонных стен этот живой индикатор выглядел дико и неуместно."
    # DOCX 3.0: абзац 15319
    "Всё вокруг казалось заброшенным целую вечность — от самого шкафа тянуло старым железом и машинным маслом, но внутри, выходит, до сих пор теплилось питание."
    # DOCX 3.0: абзац 15320
    ns_semyon "Что там?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15321
    ns_nines "Погоди секунду."
    # DOCX 3.0: абзац 15322
    "Он осторожно отвёл дверцу шире."
    # DOCX 3.0: абзац 15323
    "Внутри виднелись тёмные панели с узлами, уходящими прямо в бетон."
    # DOCX 3.0: абзац 15324
    "Девятка наклонился ближе, я шагнул к нему."
    # DOCX 3.0: абзац 15325
    "Рядом с одной из панелей поблёскивала тонкая металлическая пластинка со светлой полоской по краю."
    # DOCX 3.0: абзац 15326
    "Я подался вперёд, приглядываясь."
    # DOCX 3.0: абзац 15327
    ns_semyon "Слушай, это не похоже на ту штуку, которую мы вчера нашли?"
    # DOCX 3.0: абзац 15328
    "Девятка скользнул взглядом по детали."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15329
    ns_nines "Похоже."
    # DOCX 3.0: абзац 15329
    ns_nines "Но это другая."
    # DOCX 3.0: абзац 15330
    ns_semyon "Наша ведь у Белой осталась?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15331
    ns_nines "Да."
    # DOCX 3.0: абзац 15331
    ns_nines "А эта — часть самого шкафа."
    # DOCX 3.0: абзац 15332
    "Я присмотрелся внимательнее: пластинка сидела в пазу жёстко, и часть её краёв пряталась за соседними блоками."
    # DOCX 3.0: абзац 15333
    "Выковыривать её, как вчера из-под сосны, явно не стоило."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    # DOCX служебная ремарка, абзац 15334: SFX: короткий релейный щелчок внутри шкафа
    # DOCX 3.0: абзац 15335
    "Внутри снова щёлкнуло — жёлтый огонёк на миг погас и вспыхнул обратно."
    # DOCX 3.0: абзац 15336
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15337
    "Голос долетел с улицы."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 15338
    "Я дёрнул головой к выходу: за краем арки одна из машин приподняла круглую голову, пока остальные стояли столбом."
    # DOCX 3.0: абзац 15339
    ns_semyon "Девятка, погоди."
    # DOCX 3.0: абзац 15340
    "Он оторвался от панелей."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15341
    ns_nines "Что?"
    # DOCX 3.0: абзац 15342
    "Я показал на жёлтый индикатор."
    # DOCX 3.0: абзац 15343
    ns_semyon "Сейчас ещё раз посмотри."
    # DOCX 3.0: абзац 15344
    "Мы оба затихли."
    # DOCX 3.0: абзац 15345
    "Прошло несколько секунд."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    # DOCX 3.0: абзац 15346
    "Щелчок — огонёк снова мигнул."
    # DOCX 3.0: абзац 15347
    "И почти в ту же долю мгновения с улицы долетело знакомое:"
    # DOCX 3.0: абзац 15348
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15349
    "Я перевёл взгляд на Девятку."
    # DOCX 3.0: абзац 15350
    ns_semyon "Вот."
    # DOCX 3.0: абзац 15350
    ns_semyon "Опять."
    # DOCX 3.0: абзац 15351
    "Он обернулся к 2B."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15352
    ns_nines "Они каждый раз дёргаются?"
    # DOCX 3.0: абзац 15353
    "2B осторожно выглянула наружу."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15354
    ns_twob "Одна поднимает голову."
    # DOCX 3.0: абзац 15354
    ns_twob "Остальные не двигаются."
    # DOCX 3.0: абзац 15355
    "Девятка снова уставился на шкаф."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15356
    ns_nines "Любопытно…"
    # DOCX 3.0: абзац 15357
    ns_semyon "Мне уже вообще не любопытно."
    # DOCX 3.0: абзац 15358
    "Он придвинулся ближе к открытой дверце, а я остался стоять за его плечом."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 15359
    "Девятка вытащил из внутреннего кармана куртки компактный прибор с экраном и ремешком."
    # DOCX 3.0: абзац 15360
    "Я приподнял бровь."
    # DOCX 3.0: абзац 15361
    ns_semyon "А это ещё откуда?"
    # DOCX 3.0: абзац 15362
    ns_nines "Сейчас, Семён."
    # DOCX 3.0: абзац 15363
    "Он поднёс прибор к панели — на экране побежали две короткие строчки."
    # DOCX 3.0: абзац 15364
    "Девятка нажал кнопку сбоку, дождался тихого сигнала и снова всмотрелся внутрь шкафа."
    # DOCX 3.0: абзац 15365
    ns_semyon "Нарыл уже что-то?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15366
    ns_nines "Записал короткие сигналы и ответы на запросы."
    # DOCX 3.0: абзац 15366
    ns_nines "Дома разберём."
    # DOCX 3.0: абзац 15366
    ns_nines "Сейчас ищу, как нас отсюда вытащить."
    # DOCX 3.0: абзац 15367
    "«Дома»."
    # DOCX 3.0: абзац 15368
    "Мне ужасно понравилось, что он сказал именно это слово — очень хотелось верить, что под домом имеется в виду двенадцатый домик в «Совёнке», а не ближайший бетонный скелет."
    # DOCX 3.0: абзац 15369
    "Пока мы ждали следующего щелчка, в памяти всплыла утренняя прогулка за спортплощадкой."
    # DOCX 3.0: абзац 15370
    "Там тоже раздавался короткий повторяющийся звук, источник которого мы так и не нашли."
    # DOCX 3.0: абзац 15371
    "Только теперь он щёлкал буквально у меня под носом — и каждый раз после него железка на улице отзывалась одним и тем же словом."
    # DOCX 3.0: абзац 15372
    "«Человек»."
    # DOCX 3.0: абзац 15373
    "Почему именно это слово?"
    # DOCX 3.0: абзац 15374
    "Я покосился на Девятку: тот был полностью погружён в панель, отвлекать его сейчас вопросами было бессмысленно."
    # DOCX 3.0: абзац 15375
    "Он провёл пальцем по внутреннему краю рамы и остановился у небольшой панели, на которой проступили тусклые светящиеся линии."
    # DOCX 3.0: абзац 15376
    "Я наклонился посмотреть."
    # DOCX 3.0: абзац 15377
    "Половина символов выглядела полной тарабарщиной, но среди них угадывалась схема двух отрезков дороги: один внутри светлого прямоугольника, другой снаружи, и между ними тянулась тонкая нить."
    # DOCX служебная ремарка, абзац 15378: SFX: щелчок в шкафу; вспышка тёплого фонарного света в глубине арки
    # DOCX 3.0: абзац 15379
    "Снова щёлкнуло."
    # DOCX 3.0: абзац 15380
    "Вместе с жёлтым огоньком мигнула линия на схеме — и в тот же миг за дальним выступом стены на разбитый асфальт упала полоска тёплого жёлтого света."
    # DOCX 3.0: абзац 15381
    "На самом её краю мелькнула живая тень веток."
    # DOCX 3.0: абзац 15382
    "Я резко крутнул головой туда."
    # DOCX 3.0: абзац 15383
    "Свет пропал: снова серый, мёртвый проход."
    # DOCX 3.0: абзац 15384
    "Несколько мгновений я таращился в пустоту, проверяя, не поплыло ли у меня в глазах."
    # DOCX 3.0: абзац 15385
    ns_semyon "Видел?!"
    # DOCX 3.0: абзац 15385
    ns_semyon "Там свет был!"
    # DOCX 3.0: абзац 15385
    ns_semyon "Точно как от нашего фонаря!"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15386
    ns_nines "Видел."
    # DOCX 3.0: абзац 15386
    ns_nines "И линия на схеме переключается в тот же момент."
    # DOCX 3.0: абзац 15387
    "Я снова уставился на панель."
    # DOCX 3.0: абзац 15388
    "Девятка провёл пальцем от прямоугольника к мерцающей линии."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15389
    ns_nines "Кажется, доходит."
    # DOCX 3.0: абзац 15390
    ns_semyon "Что именно?"
    # DOCX 3.0: абзац 15391
    "Он указал на прямоугольник."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15392
    ns_nines "Похоже, этот узел держит здесь конкретный кусок дороги."
    # DOCX 3.0: абзац 15392
    ns_nines "Не весь город, а именно небольшой участок."
    # DOCX 3.0: абзац 15393
    "Я нахмурился."
    # DOCX 3.0: абзац 15394
    ns_semyon "Держит — это как?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 15395
    "Девятка на миг задумался, подбирая простые слова."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15396
    ns_nines "Наверное, поэтому обычная лагерная аллея и вывела тебя сюда."
    # DOCX 3.0: абзац 15396
    ns_nines "Но утверждать наверняка я пока не берусь."
    # DOCX 3.0: абзац 15397
    "Я перевёл взгляд со схемы на дальний выступ стены."
    # DOCX 3.0: абзац 15398
    ns_semyon "А обратно она вывести может?"
    # DOCX 3.0: абзац 15399
    "Девятка переключился на другую часть панели."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15400
    ns_nines "По схеме связь возвращается ко второму участку, когда питание снято."
    # DOCX 3.0: абзац 15400
    ns_nines "Скорее всего, проход откроется ненадолго — надо будет успеть выйти."
    # DOCX 3.0: абзац 15401
    ns_semyon "Значит, шанс вернуться есть?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15402
    ns_nines "Надеюсь."
    # DOCX 3.0: абзац 15402
    ns_nines "Судя по схеме, да."
    # DOCX 3.0: абзац 15403
    "Уверенности в его голосе хотелось бы побольше, но впервые с того момента, как меня швырнуло в эти руины, речь шла не просто о том, чтобы спрятаться за очередной стеной."
    # DOCX 3.0: абзац 15404
    "У нас появился реальный выход."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15405
    ns_twob "Где именно должен открыться проход?"
    # DOCX 3.0: абзац 15406
    "Девятка показал в глубину арки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15407
    ns_nines "За дальним выступом."
    # DOCX 3.0: абзац 15407
    ns_nines "Линия ведёт ровно туда, где только что мелькнул свет."
    # DOCX 3.0: абзац 15408
    "Я посмотрел туда: сейчас там снова лежал только потрескавшийся асфальт — ни деревьев, ни фонаря."
    # DOCX 3.0: абзац 15409
    "Очень хотелось верить, что Девятка прочитал эту схему без ошибок."
    # DOCX 3.0: абзац 15410
    ns_semyon "И мы просто шагнём туда?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15411
    ns_nines "Если сработает — да."
    # DOCX 3.0: абзац 15412
    "2B отошла от входа ровно настолько, чтобы оценить дальний участок."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15413
    ns_twob "Тогда сначала расчистим дорогу."
    # DOCX 3.0: абзац 15413
    ns_twob "У выхода никто не должен споткнуться или застрять."
label ns_ed_3_04570:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_04574
    # DOCX служебная ремарка, абзац 15414: IF Семёна привела под арку A2
    # DOCX 3.0: абзац 15415
    "A2 вернулась к краю стены, откуда просматривался проход с оградой."
    show ns_ed_a2 automata_idle_skeptical as ns_d1_a2 at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 15416
    ns_a2 "С той стороны я прикрою."
    # DOCX 3.0: абзац 15416
    ns_a2 "Если пролезет — предупрежу."
    # DOCX 3.0: абзац 15417
    "2B коротко кивнула ей и осталась держать перекрёсток."
    # DOCX 3.0: абзац 15418
    "Я глянул на дальний выступ: теперь хотя бы не придётся крутить головой на два направления сразу."
    jump ns_ed_3_04590
label ns_ed_3_04574:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_04578
    # DOCX служебная ремарка, абзац 15419: END
    # DOCX служебная ремарка, абзац 15420: IF Семёна привела под арку 6O
    # DOCX 3.0: абзац 15421
    "6O подошла к дальнему выступу и носком ботинка откатила к стене небольшой кусок бетона."
    show ns_ed_sixo automata_shy_upset as ns_d1_sixo at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 15422
    ns_sixo "Тут ещё под ногами мешает."
    # DOCX 3.0: абзац 15422
    ns_sixo "Семён, давай разгребём, пока Девятка занят!"
    # DOCX 3.0: абзац 15423
    "Я кивнул и пошёл к ней."
    # DOCX 3.0: абзац 15424
    "Она наклонилась, убрала ещё пару камней и осмотрела чистый кусок асфальта."
    # DOCX 3.0: абзац 15425
    ns_sixo "Вот тут ещё один."
    # DOCX 3.0: абзац 15426
    "Я помог сдвинуть и его."
    jump ns_ed_3_04590
label ns_ed_3_04578:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_04582
    # DOCX служебная ремарка, абзац 15427: END
    # DOCX служебная ремарка, абзац 15428: IF Семёна привела под арку 21O
    # DOCX 3.0: абзац 15429
    "21O встала у края намеченного прохода, не выходя из тени."
    show ns_ed_twentyone automata_reserved_strict as ns_d1_twentyone at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 15430
    ns_twentyone "Если свет мелькнёт снова, отсюда я увижу первой."
    # DOCX 3.0: абзац 15430
    ns_twentyone "Останусь здесь и подам сигнал."
    # DOCX 3.0: абзац 15431
    ns_nines "Спасибо!"
    # DOCX 3.0: абзац 15432
    "Он снова наклонился к панели, а 21O сместилась на полшага, чтобы держать под контролем пространство за выступом."
    jump ns_ed_3_04590
label ns_ed_3_04582:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04586
    $ ns_reveal_name('white')
    # DOCX служебная ремарка, абзац 15433: END
    # DOCX служебная ремарка, абзац 15434: IF Семёна привела под арку Белая
    # DOCX 3.0: абзац 15435
    "Белая перевела взгляд со шкафа на дальний проход."
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 15436
    ns_white "2B, держи улицу."
    # DOCX 3.0: абзац 15436
    ns_white "Девятка, сначала открываем выход."
    # DOCX 3.0: абзац 15436
    ns_white "Шкаф дальше не трогаем."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15437
    ns_twob "Вас поняла."
    # DOCX 3.0: абзац 15438
    "Белая отошла от края арки и встала так, чтобы видеть нас с Девяткой."
    jump ns_ed_3_04590
label ns_ed_3_04586:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_04590
    # DOCX служебная ремарка, абзац 15439: END
    # DOCX служебная ремарка, абзац 15440: IF Семёна привела под арку Девола
    # DOCX 3.0: абзац 15441
    "Девола наклонилась, смахнула с края дороги мелкие обломки и выпрямилась у стены."
    show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 15442
    ns_devola "И снова мы расчищаем проход."
    # DOCX 3.0: абзац 15442
    ns_devola "Ладно, теперь хотя бы понятно ради чего."
    # DOCX 3.0: абзац 15443
    "Я криво усмехнулся и сдвинул носком оставшуюся бетонную крошку."
label ns_ed_3_04590:
    pass
    # DOCX служебная ремарка, абзац 15444: END
    # DOCX 3.0: абзац 15445
    "Я глянул себе под ноги: по пути к дальнему выступу валялось ещё несколько мелких кусков бетона."
    # DOCX 3.0: абзац 15446
    "Я растолкал их ботинком к стене, освобождая середину — наклоняться и собирать каждый руками было некогда, да и не с руки."
    # DOCX 3.0: абзац 15447
    "2B прошла по расчищенной полосе, проверила дорогу и вернулась на свой пост у входа."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15448
    ns_twob "Пройти можно."
    # DOCX 3.0: абзац 15449
    "Я вернулся к шкафу."
    # DOCX 3.0: абзац 15450
    "Девятка тем временем возился с внутренней створкой: стоило ему отвести руку, как она пружинила и захлопывалась обратно."
    # DOCX 3.0: абзац 15451
    "Он еле успел перехватить её локтем."
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 6:
        show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
        $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15452
    ns_nines "Неудобно…"
    # DOCX 3.0: абзац 15453
    ns_semyon "Подержать?"
    # DOCX 3.0: абзац 15454
    "Девятка скользнул взглядом по моему запястью."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15455
    ns_nines "Только правой."
    # DOCX 3.0: абзац 15455
    ns_nines "Левую не нагружай."
    # DOCX 3.0: абзац 15456
    "Я шагнул ближе."
label ns_ed_3_04604:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04608
    # DOCX служебная ремарка, абзац 15457: IF Семёна привела под арку Попола
    # DOCX 3.0: абзац 15458
    "Попола осторожно придержала моё предплечье и поправила ткань."
    hide ns_d1_twob
    hide ns_d1_devola
    hide ns_d1_nines
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15459
    ns_popola "Сейчас свяжу концы, чтобы не съезжал."
    # DOCX 3.0: абзац 15459
    ns_popola "Правая рука освободится."
    # DOCX 3.0: абзац 15460
    "Я кивнул."
    # DOCX 3.0: абзац 15461
    "Она аккуратно завязала платок свободным узлом и отпустила руку."
    # DOCX 3.0: абзац 15462
    "Я убрал правую ладонь — ткань держалась крепко."
    # DOCX 3.0: абзац 15463
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 15464
    ns_popola "Пожалуйста."
    # DOCX 3.0: абзац 15464
    ns_popola "Только запястьем никуда не прикладывайся."
label ns_ed_3_04608:
    pass
    # DOCX служебная ремарка, абзац 15465: END
    # DOCX 3.0: абзац 15466
    "Девятка показал на широкий металлический край внутренней створки."
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.28)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.72)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15467
    ns_nines "Вот сюда дави."
    # DOCX 3.0: абзац 15467
    ns_nines "Пальцы внутрь не суй."
    # DOCX 3.0: абзац 15468
    "Я прижал правую ладонь к холодному металлу."
    # DOCX 3.0: абзац 15469
    "Как только сосед убрал локоть, створка ощутимо надавила обратно, и мне пришлось упереться ногами поустойчивее."
    # DOCX 3.0: абзац 15470
    ns_semyon "Пружинит, зараза."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15471
    ns_nines "Удержишь?"
    # DOCX 3.0: абзац 15472
    "Я переложил ладонь плотнее к самому краю, и упор сразу стал заметно надёжнее."
    # DOCX 3.0: абзац 15473
    ns_semyon "Да."
    # DOCX 3.0: абзац 15473
    ns_semyon "Только не на полчаса."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15474
    ns_nines "Хватит и меньше."
    # DOCX 3.0: абзац 15475
    "Он наклонился к открывшемуся отсеку, а я держал створку, следя, чтобы не дёрнуться левой рукой."
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.16)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15476
    ns_twob "Семён, как только 9S скажет отпустить — сразу уходи к проходу."
    # DOCX 3.0: абзац 15477
    ns_semyon "Понял."
    # DOCX 3.0: абзац 15478
    "Снаружи снова прозвучало знакомое слово."
    # DOCX 3.0: абзац 15479
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15480
    "На этот раз оно легло заметно ближе."
    # DOCX 3.0: абзац 15481
    "2B осторожно выглянула из-за угла."
    # DOCX 3.0: абзац 15482
    "Я перевёл взгляд на Девятку — он торопливо метался глазами между своим прибором и светящейся панелью."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15483
    ns_nines "Погоди…"
    # DOCX 3.0: абзац 15484
    ns_semyon "Что там ещё?"
    # DOCX 3.0: абзац 15485
    "Девятка придвинулся почти вплотную к экрану."
    # DOCX 3.0: абзац 15486
    "На панели всплыла короткая строчка, которую я успел разобрать даже со своего места."
    show ns_ed_cg ed3_d3cg_12_cabinet_name as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 15487
    "«Совёнок»."
    # DOCX 3.0: абзац 15488
    "Я моргнул."
    # DOCX 3.0: абзац 15489
    "Под ней тянулось ещё несколько обозначений, и среди них чётко читалось моё имя."
    # DOCX 3.0: абзац 15490
    "Семён."
    # DOCX 3.0: абзац 15491
    "От неожиданности рука сама ослабила нажим, и створка тут же поехала назад."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15492
    ns_nines "Держи!"
    # DOCX 3.0: абзац 15493
    "Я снова навалился ладонью на металл."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 15494
    ns_semyon "Девятка… Там моё имя."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15495
    ns_nines "Вижу."
    # DOCX 3.0: абзац 15496
    "Он несколько долгих мгновений вглядывался в экран."
    # DOCX 3.0: абзац 15497
    ns_semyon "Откуда оно здесь вообще взялось?!"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15498
    ns_nines "Не знаю."
    # DOCX 3.0: абзац 15499
    "Я ещё раз уставился на строчки, но они никуда не исчезли и не расплылись."
    # DOCX 3.0: абзац 15500
    "Название пионерлагеря и моё имя."
    # DOCX 3.0: абзац 15501
    "Здесь, в ржавом металлическом шкафу посреди разваленного города."
    # DOCX 3.0: абзац 15502
    "Девятка попробовал раскрыть следующую строку, но изображение на панели на миг дрогнуло и поблекло."
    # DOCX 3.0: абзац 15503
    "Он замер."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15504
    ns_nines "Здесь лежит какая-то старая запись."
    # DOCX 3.0: абзац 15504
    ns_nines "Про лагерь и про тебя."
    # DOCX 3.0: абзац 15505
    ns_semyon "Старая?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15506
    ns_nines "Так промаркирована."
    # DOCX 3.0: абзац 15506
    ns_nines "Больше пока ничего сказать не могу."
    # DOCX 3.0: абзац 15507
    "Я не отводил глаз от панели."
    # DOCX 3.0: абзац 15508
    "Сколько раз за последние дни я мечтал наткнуться хоть на какую-нибудь зацепку, хоть на один документ, который объяснит весь этот бардак?"
    # DOCX 3.0: абзац 15509
    "И вот она — буквально на расстоянии вытянутой руки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15510
    ns_nines "Возможно, успею скопировать её до отключения узла."
    # DOCX 3.0: абзац 15511
    ns_semyon "Чтобы потом прочитать?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15512
    ns_nines "Да."
    # DOCX 3.0: абзац 15512
    ns_nines "Уже в лагере, в тишине."
    # DOCX 3.0: абзац 15512
    ns_nines "Если отдаст."
    # DOCX 3.0: абзац 15513
    "С улицы донёсся ещё один тяжёлый удар металла."
    # DOCX 3.0: абзац 15514
    "2B обернулась к нам."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15515
    ns_twob "Сколько времени тебе нужно?"
    # DOCX 3.0: абзац 15516
    "Девятка глянул на панель."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15517
    ns_nines "Точно не скажу."
    # DOCX 3.0: абзац 15517
    ns_nines "Могу попробовать один раз."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15518
    ns_twob "Без повторов."
    # DOCX 3.0: абзац 15518
    ns_twob "Одна короткая попытка — и сразу уходим."
label ns_ed_3_04662:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04665
    hide ns_d1_popola
    hide ns_d1_nines
    hide ns_d1_twob
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX служебная ремарка, абзац 15519: IF Семёна привела под арку Белая
    # DOCX 3.0: абзац 15520
    "Белая бросила взгляд в сторону входа."
    # DOCX 3.0: абзац 15521
    ns_white "Согласна."
    # DOCX 3.0: абзац 15521
    ns_white "Не выйдет сразу — уходим."
    # DOCX 3.0: абзац 15521
    ns_white "Семён, ты слышал?"
    # DOCX 3.0: абзац 15522
    "Я кивнул."
    # DOCX 3.0: абзац 15523
    ns_semyon "Да."
label ns_ed_3_04665:
    pass
    # DOCX служебная ремарка, абзац 15524: END
    # DOCX 3.0: абзац 15525
    "Девятка повернулся ко мне."
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.28)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.72)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15526
    ns_nines "Семён, решай сам."
    # DOCX 3.0: абзац 15526
    ns_nines "Можем рискнуть и снять запись, а можем рубить всё прямо сейчас."
    # DOCX 3.0: абзац 15527
    "Я глянул на свою правую ладонь, которой всё ещё держал тугую створку: пальцы уже начинали ныть."
    # DOCX 3.0: абзац 15528
    "Потом снова посмотрел на панель — моё имя никуда не исчезло."
    # DOCX 3.0: абзац 15529
    "За спиной, с улицы, долетел новый сухой щелчок металлических суставов."
    # DOCX 3.0: абзац 15530
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15531
    "Я вздрогнул."
    # DOCX 3.0: абзац 15532
    "Девятка ждал ответа."
    # DOCX 3.0: абзац 15533
    "До дрожи хотелось узнать, откуда в этом мёртвом городе взялся файл обо мне, почему рядом стоит название лагеря и что прячется за этими строками."
    # DOCX 3.0: абзац 15534
    "Но ещё сильнее хотелось наконец вернуться домой."
label ns_ed_3_04675:
    pass
    menu:
        "Дать Девятке одну попытку":
            jump ns_ed_3_04682
        "Не задерживаться, закрыть сейчас":
            jump ns_ed_3_04704
    jump ns_ed_3_04678
