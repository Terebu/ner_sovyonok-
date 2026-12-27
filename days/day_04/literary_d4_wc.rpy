# -*- coding: utf-8 -*-
label ns_lit_d4_wc:
    $ save_name = "D4-WC · Чай без отчётов"
    $ ns_v611_scene = "D4-WC"
    $ ns_d1_scene_name = "Чай без отчётов"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    window hide
    menu:
        "Сказать, что она имеет право быть просто человеком, а не щитом для всех":
            # DOCX 24272: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 24273
            "Я глянул на её кружку, которую Белая так и не успела допить."
            # DOCX 3.0: абзац 24274
            ns_semyon "Знаете, мне кажется, вы имеете полное право иногда быть просто человеком."
            # DOCX 3.0: абзац 24274
            ns_semyon "Не вожатой, не командиром и уж точно не живым щитом, за которым должны отсиживаться остальные."
            # DOCX 3.0: абзац 24275
            ns_white "Даже если остальным этот щит нужен?"
            # DOCX 3.0: абзац 24276
            ns_semyon "Думаю, лагерь без потерь переживёт короткий перерыв."
            # DOCX 3.0: абзац 24276
            ns_semyon "Вон мяч уже достали, а вы даже со стула не встали."
            # DOCX 3.0: абзац 24277
            "Она обхватила тёплую кружку обеими ладонями."
            # DOCX 3.0: абзац 24278
            ns_white "Осторожнее, Семён."
            # DOCX 3.0: абзац 24278
            ns_white "Мне ведь может понравиться."
            # DOCX 3.0: абзац 24279
            ns_semyon "На это и расчёт."
            # DOCX 3.0: абзац 24280
            "Она вопросительно приподняла бровь."
            # DOCX 3.0: абзац 24281
            ns_semyon "Тогда не станем тянуть до конца лета, чтобы проверить."
            # DOCX 3.0: абзац 24282
            "Белая скользнула взглядом по окну, потом снова посмотрела на меня."
            # DOCX 3.0: абзац 24283
            ns_white "Убедительный довод."
            # DOCX 3.0: абзац 24284
            "Она негромко рассмеялась и взяла ещё одно печенье."
            # DOCX 3.0: абзац 24285
            ns_white "Пожалуй, продолжим наш эксперимент."
        "Пошутить, что тогда я конфискую все карандаши в домике":
            # DOCX 24286: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 24287
            "Я демонстративно обвёл взглядом пустой стол."
            # DOCX 3.0: абзац 24288
            ns_semyon "В таком случае мне придётся конфисковать все карандаши в этом домике."
            # DOCX 3.0: абзац 24289
            ns_white "Все до единого?"
            # DOCX 3.0: абзац 24290
            ns_semyon "До полного остывания чая."
            # DOCX 3.0: абзац 24290
            ns_semyon "Исключений не предусмотрено."
            # DOCX 3.0: абзац 24291
            "Она покосилась на тумбочку у кровати."
            # DOCX 3.0: абзац 24292
            ns_white "Тогда обязана предупредить: в верхнем ящике лежит запасная авторучка."
            # DOCX 3.0: абзац 24293
            "Я проследил за её взглядом."
            # DOCX 3.0: абзац 24294
            ns_semyon "Явка с повинной?"
            # DOCX 3.0: абзац 24295
            ns_white "Вполне."
            # DOCX 3.0: абзац 24296
            ns_semyon "Тогда на первый раз ограничимся предупреждением."
            # DOCX 3.0: абзац 24296
            ns_semyon "Но доставать её запрещено."
            # DOCX 3.0: абзац 24297
            "Она тихо рассмеялась."
            # DOCX 3.0: абзац 24298
            ns_white "Какой строгий инспектор мне попался."
            # DOCX 3.0: абзац 24299
            ns_semyon "Стараюсь соответствовать новой должности."
            # DOCX 3.0: абзац 24300
            ns_white "Напомни-ка, кто из нас здесь командует лагерем?"
            # DOCX 3.0: абзац 24301
            ns_semyon "До остывания чая предлагаю оставить этот вопрос открытым."
            # DOCX 3.0: абзац 24302
            "Она подняла кружку и сделала небольшой глоток."
            # DOCX 3.0: абзац 24303
            ns_white "Договорились."
            # DOCX 3.0: абзац 24303
            ns_white "Но ровно до остывания."
        "Спросить, как ей удавалось столько времени не выгорать":
            # DOCX 24304: SET v6_closeness = 1
            $ ns_edition_flags['v6_closeness'] = 1
            # DOCX 3.0: абзац 24305
            "Я немного помедлил, подбирая слова."
            # DOCX 3.0: абзац 24306
            ns_semyon "А как вам вообще удавалось столько времени не выгорать?"
            # DOCX 3.0: абзац 24306
            ns_semyon "Постоянно отвечать за других, разруливать чужие промахи…"
            # DOCX 3.0: абзац 24307
            "Белая опустила взгляд на сложенные на коленях руки."
            # DOCX 3.0: абзац 24308
            ns_white "Не уверена, что мне это удавалось настолько хорошо, как кажется со стороны."
            # DOCX 3.0: абзац 24309
            ns_semyon "Просто обычно вы держитесь так, будто и правда всё схвачено."
            # DOCX 3.0: абзац 24310
            ns_white "Потому что привыкла откладывать собственную усталость на потом."
            # DOCX 3.0: абзац 24311
            "Она кивнула на ящики письменного стола."
            # DOCX 3.0: абзац 24312
            ns_white "Представь, что каждый вечер складываешь в один ящик всё, с чем не успел справиться за день."
            # DOCX 3.0: абзац 24312
            ns_white "Задвигаешь его и идёшь работать дальше."
            # DOCX 3.0: абзац 24313
            ns_semyon "А потом?"
            # DOCX 3.0: абзац 24314
            ns_white "А потом в какой-то вечер понимаешь, что ящик больше не закрывается."
            # DOCX 3.0: абзац 24315
            ns_semyon "Тогда хорошо, что сегодня вы решили хотя бы приоткрыть его и заглянуть внутрь."
            # DOCX 3.0: абзац 24316
            "Белая ненадолго задумалась."
            # DOCX 3.0: абзац 24317
            ns_white "Пожалуй, да."
            # DOCX 3.0: абзац 24317
            ns_white "И лучше бы делать это не только тогда, когда прижимает очередная проблема."
            # DOCX 3.0: абзац 24318
            "Она придвинула к себе кружку."
            # DOCX 3.0: абзац 24319
            ns_white "Спасибо, что спросил."
            # DOCX 3.0: абзац 24320
            ns_semyon "Не за что."
    window auto
    # DOCX 24321: Общая ветка
    # DOCX 24321: SFX быстрые шаги возле крыльца
    # DOCX 3.0: абзац 24322
    "Белая повернула голову к приоткрытой двери."
    # DOCX 3.0: абзац 24322
    "Шаги простучали совсем рядом, но никто не остановился — через пару секунд топот стих за соседним домиком."
    # DOCX 3.0: абзац 24322
    "Она спокойно вернулась к чаю."
    # DOCX 3.0: абзац 24323
    ns_semyon "Я уже был уверен, что сейчас кто-нибудь постучится со срочным вопросом."
    # DOCX 3.0: абзац 24324
    ns_white "Я заранее предупредила 21O, что после обеда беру свободный час."
    # DOCX 3.0: абзац 24325
    ns_semyon "И она даже не возразила?"
    # DOCX 3.0: абзац 24326
    ns_white "Даже не переспросила."
    # DOCX 3.0: абзац 24327
    ns_semyon "Чудеса."
    # DOCX 3.0: абзац 24327
    ns_semyon "А если кому-то срочно понадобятся ключи от склада?"
    # DOCX 3.0: абзац 24328
    ns_white "Она знает, где лежат запасные."
    # DOCX 3.0: абзац 24329
    ns_semyon "А если вдруг хлынет ливень?"
    # DOCX 3.0: абзац 24330
    "Белая глянула в окно: небо стояло абсолютно чистым, ни единого облака."
    # DOCX 3.0: абзац 24331
    ns_white "Думаю, пионеры сами догадаются спрятаться под крышу."
    # DOCX 3.0: абзац 24332
    ns_semyon "Опасный уровень самостоятельности для одной смены."
    # DOCX 3.0: абзац 24333
    "Она улыбнулась."
    # DOCX 3.0: абзац 24334
    ns_white "Придётся привыкать."
    # DOCX 3.0: абзац 24335
    "Я допил остывший чай и забрал с блюдца остаток печенья."
    # DOCX 3.0: абзац 24335
    "Некоторое время мы просто сидели в тишине."
    # DOCX 3.0: абзац 24335
    "Солнечное пятно, которое при моём появлении лежало у сахарницы, незаметно переползло к самому краю стола."
    # DOCX 3.0: абзац 24335
    "Белая допила свою кружку и опустила её на блюдце."
    # DOCX 3.0: абзац 24336
    ns_semyon "Ну что, эксперимент признаём удачным?"
    # DOCX 3.0: абзац 24337
    "Она посмотрела на пустые кружки."
    # DOCX 3.0: абзац 24338
    ns_white "Вполне."
    # DOCX 3.0: абзац 24338
    ns_white "Даже не пришлось вызывать подкрепление."
    # DOCX 3.0: абзац 24339
    ns_semyon "Значит, можно повторить."
    # DOCX 3.0: абзац 24340
    "Белая коротко задумалась."
    # DOCX 3.0: абзац 24341
    ns_white "Кстати, если вечером будешь свободен — заходи."
    # DOCX 3.0: абзац 24342
    ns_semyon "Снова на чай?"
    # DOCX 3.0: абзац 24343
    ns_white "Можно и без чая."
    # DOCX 3.0: абзац 24343
    ns_white "Просто посидим на крыльце, когда закончатся дела, пройдёт ужин и ребята разойдутся по домикам."
    # DOCX 3.0: абзац 24344
    "Она бросила взгляд на настенные часы."
    # DOCX 3.0: абзац 24345
    ns_white "До ночной проверки и отбоя ещё останется свободное время."
    # DOCX 3.0: абзац 24346
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 24346
    ns_semyon "Зайду."
    # DOCX 3.0: абзац 24347
    ns_white "Буду рада."
    # DOCX 3.0: абзац 24348
    "Я отодвинул стул правой рукой и поднялся."
    # DOCX 3.0: абзац 24349
    ns_semyon "Спасибо за чай."
    # DOCX 3.0: абзац 24350
    ns_white "И тебе за компанию, Семён."
    # DOCX 3.0: абзац 24351
    "Я двинулся к выходу."
    # DOCX 3.0: абзац 24352
    ns_semyon "Оставить приоткрытой?"
    # DOCX 3.0: абзац 24353
    ns_white "Да, пожалуйста."
    # DOCX 3.0: абзац 24354
    "Я вышел на крыльцо, оставив точно такую же щель."
    # DOCX 24355: HIDE Белая
    hide ns_d1_white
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
    # DOCX 24355: BG домик Белой, вид снаружи, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_house_of_mt_day', 'ext_house_of_mt_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_house_of_mt_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_house_of_mt_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 24355: AMB пение птиц, шелест листвы, отдалённые голоса пионеров
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 24356
    "На улице по-прежнему стояло сухое дневное тепло."
    # DOCX 3.0: абзац 24356
    "Я спустился по ступенькам и пошёл обратно к площади."
    # DOCX 24357: JUMP V6D4_WHITE_EVE
    jump ns_lit_d4_we1
