# -*- coding: utf-8 -*-
label ns_ed_3_05438:
    pass
    $ save_name = "D3-07E — Нет готового ответа"
    $ ns_d1_scene_name = "D3-07E — Нет готового ответа"
    $ ns_v611_scene = "D3-07E"
    # Музыкальный акцент: Неготовый ответ 21O.
    play music "mods/Nier sovyonok/audio/ost/green_tea.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["green_tea"])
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
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16424: Вариант: 21O
    # DOCX служебная ремарка, абзац 16425: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью
    # DOCX 3.0: абзац 16426
    "Я убрал правую ладонь с перил и повернулся к Девятке, который ждал у двери."
    # DOCX 3.0: абзац 16427
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 16427
    ns_semyon "Только без спешки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16428
    ns_nines "Хорошо."
    # DOCX служебная ремарка, абзац 16429: Переход: dissolve / Фон: ext_clubs_night — ночная площадка у мастерской, под навесом горит свет / Спрайт: 21O (стандартная пионерская форма, складывает карточки в картонную коробку)
    # DOCX 3.0: абзац 16430
    "Мы спустились с крыльца и пошли по основной аллее."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16431
    "Когда проходили мимо мастерской, я заметил свет под навесом: у одного из длинных столов стояла 21O и методично убирала оставшиеся после чтений карточки в картонную коробку."
    # DOCX 3.0: абзац 16432
    ns_semyon "Девятка, тормознём на пару минут."
    # DOCX 3.0: абзац 16433
    "Он проследил за моим взглядом."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16434
    ns_nines "Конечно."
    # DOCX 3.0: абзац 16435
    "Мы свернули с дорожки и подошли под навес."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg04_workshop_awning_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    # DOCX 3.0: абзац 16436
    "Услышав шаги, 21O подняла глаза."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16437
    ns_twentyone "Семён?"
    # DOCX 3.0: абзац 16437
    ns_twentyone "Как запястье?"
    # DOCX 3.0: абзац 16438
    "Я приподнял перевязанную руку."
    # DOCX 3.0: абзац 16439
    ns_semyon "Попола обработала."
    # DOCX 3.0: абзац 16439
    ns_semyon "Уже нормально."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16440
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 16441
    "Она опустила последнюю карточку в коробку, закрыла крышку и сразу заметила, что я смотрю на скамейку у стола."
    # DOCX 3.0: абзац 16442
    "Отодвинула в сторону стоявшую там соседнюю коробку."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16443
    ns_twentyone "Присядешь?"
    # DOCX 3.0: абзац 16444
    ns_semyon "Если можно."
    # DOCX 3.0: абзац 16445
    "Я обернулся к Девятке."
    # DOCX 3.0: абзац 16446
    ns_semyon "Подождёшь немного?"
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16447
    ns_nines "Ага, я у входа постою."
    # DOCX 3.0: абзац 16448
    "Девятка отошёл к деревянному столбу навеса, а я опустился на освободившуюся скамейку."
    # DOCX 3.0: абзац 16449
    "21O села рядом."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16450
    ns_twentyone "Хочешь о чём-нибудь поговорить?"
    # DOCX 3.0: абзац 16451
    "Я посмотрел на свои ладони."
    # DOCX 3.0: абзац 16452
    ns_semyon "Только давай сегодня без вопросов, на которые от меня ждут правильного ответа."
    # DOCX 3.0: абзац 16453
    "Она повернула ко мне голову."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16454
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 16454
    ns_twentyone "Можем вообще помолчать."
    # DOCX 3.0: абзац 16455
    ns_semyon "Давай пока так."
    # DOCX 3.0: абзац 16456
    "Я откинулся на спинку скамейки."
    # DOCX 3.0: абзац 16457
    "Несколько минут мы сидели в полной тишине."
    # DOCX 3.0: абзац 16458
    "Из мастерской доносилось ровное тиканье настенных часов."
    # DOCX 3.0: абзац 16459
    "На столе лежала забытая кем-то бумажная закладка: ночной ветерок пару раз приподнял её край, пока 21O не наклонилась вперёд и не прижала её углом пустой коробки."
    # DOCX 3.0: абзац 16460
    "Потом она снова спокойно устроилась рядом."
    # DOCX 3.0: абзац 16461
    "Я скользнул взглядом по её рукам."
    # DOCX 3.0: абзац 16462
    ns_semyon "Помнишь, как ты остановила меня перед той провалившейся решёткой?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16463
    ns_twentyone "Конечно."
    # DOCX 3.0: абзац 16464
    ns_semyon "Ты ведь могла просто скомандовать «иди за мной»."
    # DOCX 3.0: абзац 16464
    ns_semyon "А вместо этого показала, куда именно ставить ногу."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16465
    ns_twentyone "Мне было важно, чтобы ты сам видел опору."
    # DOCX 3.0: абзац 16466
    "Я опустил глаза на ботинки — по краю подошв всё ещё держалась светлая бетонная пыль."
    # DOCX 3.0: абзац 16467
    ns_semyon "Вот бы завтра с остальным вышло так же."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_reserved_thoughtful',):
        show ns_ed_twentyone pioneer_reserved_thoughtful as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16468
    "21O задумалась."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16469
    ns_twentyone "Утром мы сравним ваши наблюдения со схемой лагеря и проверим, какие участки действительно совпадают."
    # DOCX 3.0: абзац 16470
    ns_semyon "А если всё равно ничего не сойдётся?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16471
    ns_twentyone "Значит, оставим вопрос открытым."
    # DOCX 3.0: абзац 16472
    "Она спокойно посмотрела на меня."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16473
    ns_twentyone "Необязательно придумывать ответ только потому, что невыносимо хочется его получить."
    # DOCX 3.0: абзац 16474
    ns_semyon "Даже если вопрос упирается в меня самого?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16475
    ns_twentyone "Даже тогда."
    # DOCX 3.0: абзац 16476
    "Я промолчал."
    # DOCX 3.0: абзац 16477
    "Вот это, пожалуй, давалось мне тяжелее всего."
    # DOCX 3.0: абзац 16478
    "Хотелось вытрясти из этого лагеря все объяснения прямо сейчас, закрыть тему и наконец не дёргаться от мысли, что завтра выкинет очередная дорожка."
    # DOCX 3.0: абзац 16479
    "Но даже Девятка, который в том оборудовании разбирался на порядок лучше меня, не знал, почему меня вообще туда затянуло."
    # DOCX 3.0: абзац 16480
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 16480
    ns_semyon "Попробуем утром."
    # DOCX 3.0: абзац 16481
    "21O кивнула, и мы снова замолчали."
    # DOCX 3.0: абзац 16482
    "Никто не требовал от меня прямо сейчас решить, как относиться к остальным жителям «Совёнка», и сама 21O не заполняла паузу пустой болтовнёй."
    # DOCX 3.0: абзац 16483
    "Я глянул в сторону Девятки — тот всё так же стоял у опоры навеса и, поймав мой взгляд, коротко махнул рукой."
    # DOCX 3.0: абзац 16484
    "Я поднялся со скамейки."
    # DOCX 3.0: абзац 16485
    ns_semyon "Ладно, пора домой."
    # DOCX 3.0: абзац 16485
    ns_semyon "Спасибо, что дала просто посидеть."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 16486: Спрайт: 21O — мягкая улыбка
    # DOCX 3.0: абзац 16487
    ns_twentyone "Заходи."
    # DOCX 3.0: абзац 16487
    ns_twentyone "Для этого необязательно брать книгу."
    # DOCX 3.0: абзац 16488
    ns_semyon "Запомню."
    # DOCX 3.0: абзац 16489
    "Она осталась под навесом и пододвинула к себе вторую коробку, которую ещё предстояло разобрать."
    # DOCX 3.0: абзац 16490
    "Я на мгновение задержался у стола."
    # DOCX 3.0: абзац 16491
    ns_semyon "Спокойной ночи."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 16492
    ns_twentyone "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16493
    "Подойдя к Девятке, я ещё раз оглянулся: 21O уже открыла коробку и спокойно перебирала карточки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16494
    ns_nines "Отдохнул?"
    # DOCX 3.0: абзац 16495
    ns_semyon "Немного."
    # DOCX 3.0: абзац 16495
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 16496
    "Над головой тихо шумели тёмные кроны сосен, и ночной воздух пах прохладной хвоей."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16497
    "Мы вернулись на основную аллею — до нашего двенадцатого домика оставалось всего несколько десятков метров."
    jump ns_ed_3_05693
    jump ns_ed_3_05508
