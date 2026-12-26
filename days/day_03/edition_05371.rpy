# -*- coding: utf-8 -*-
label ns_ed_3_05371:
    pass
    $ save_name = "D3-07D — Снова косички"
    $ ns_d1_scene_name = "D3-07D — Снова косички"
    $ ns_v611_scene = "D3-07D"
    # Музыкальный акцент: Возвращение к привычному облику 6O.
    play music "mods/Nier sovyonok/audio/ost/bloom.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["bloom"])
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
    # DOCX служебная ремарка, абзац 16343: Вариант: 6O
    # DOCX служебная ремарка, абзац 16344: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью
    # DOCX 3.0: абзац 16345
    "Я отпустил перила и глянул на Девятку, который уже ждал у двери."
    # DOCX 3.0: абзац 16346
    ns_semyon "Пошли?"
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16347
    ns_nines "Ага."
    # DOCX служебная ремарка, абзац 16348: Переход: dissolve / Фон: ext_square_night — ночная площадь лагеря, освещённая скамейка под фонарём
    # DOCX 3.0: абзац 16349
    "Мы спустились по ступенькам и двинулись к жилым домикам."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16350
    "Проходя мимо площади, я заметил на скамейке под фонарём одинокую фигуру — две светлые косички на плечах узнавались издалека."
    # DOCX 3.0: абзац 16351
    ns_semyon "Девятка, тормозни."
    # DOCX 3.0: абзац 16351
    ns_semyon "Это же 6O?"
    # DOCX 3.0: абзац 16352
    "Он пригляделся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16353
    ns_nines "Ага, похожа."
    # DOCX 3.0: абзац 16354
    ns_semyon "Подойдём на минуту."
    # DOCX 3.0: абзац 16355
    "Мы свернули на площадь."
    hide ns_ed_frame
    $ ns_background('ext_square_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16356: Спрайт: 6O (стандартная пионерская форма, без повязки, две привычные светлые косички, встревоженно-радостное лицо)
    # DOCX 3.0: абзац 16357
    "Услышав шаги, 6O вскинула голову."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16358
    ns_sixo "Семён!"
    # DOCX 3.0: абзац 16359
    "Она сразу вскочила и шагнула навстречу, но, увидев белую повязку на моём запястье, притормозила."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16360
    ns_sixo "Как рука?"
    # DOCX 3.0: абзац 16361
    "Я приподнял запястье."
    # DOCX 3.0: абзац 16362
    ns_semyon "Уже нормально."
    # DOCX 3.0: абзац 16362
    ns_semyon "Попола всё обработала."
    # DOCX 3.0: абзац 16363
    "У неё заметно опустились плечи."
    # DOCX 3.0: абзац 16364
    ns_sixo "Слава богу…"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16365
    "Я оглядел её: на ней снова была привычная лагерная форма."
    # DOCX 3.0: абзац 16366
    ns_semyon "Косички вернулись."
    # DOCX 3.0: абзац 16367
    "Она удивлённо тронула одну из них."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16368
    ns_sixo "А… Да."
    # DOCX 3.0: абзац 16368
    ns_sixo "Успела привести себя в порядок."
    # DOCX 3.0: абзац 16369
    ns_semyon "Тебе так привычнее."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16370
    "6O улыбнулась и кивнула на свободный край скамейки."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16371
    ns_sixo "Посидим немного?"
    # DOCX 3.0: абзац 16372
    "Я обернулся к Девятке."
    # DOCX 3.0: абзац 16373
    ns_semyon "Не против, если задержимся на пять минут?"
    show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16374
    ns_nines "Нисколько."
    # DOCX 3.0: абзац 16374
    ns_nines "Я вон там подожду."
    # DOCX 3.0: абзац 16375
    "Он отошёл и сел на соседнюю скамейку, а я устроился рядом с 6O."
    # DOCX 3.0: абзац 16376
    "Она принялась нервно перебирать пальцами кончик косички, и пару минут мы просто молчали."
    # DOCX 3.0: абзац 16377
    "Я смотрел на жёлтый фонарь над головой: свет ровно ложился на асфальт и наши ботинки — никаких серых руин, обломков и покосившихся решёток, просто тихая площадь."
    # DOCX 3.0: абзац 16378
    ns_semyon "Хотел сказать тебе спасибо ещё раз, уже спокойно."
    # DOCX 3.0: абзац 16379
    "6O повернулась ко мне."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16380
    ns_sixo "За что?"
    # DOCX 3.0: абзац 16381
    ns_semyon "За то, что вывела."
    # DOCX 3.0: абзац 16381
    ns_semyon "Не покажи ты тот столбик у забора, я бы сдуру полез прямо по обломкам."
    # DOCX 3.0: абзац 16382
    "Она опустила глаза."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16383
    ns_sixo "Я так боялась, что ты меня не услышишь…"
    # DOCX 3.0: абзац 16384
    ns_semyon "Услышал."
    # DOCX 3.0: абзац 16384
    ns_semyon "Ты всё разложила как по нотам: сначала к столбику, потом налево."
    # DOCX 3.0: абзац 16385
    "Она подняла голову и улыбнулась."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16386
    ns_sixo "Почти как днём с карточками."
    # DOCX 3.0: абзац 16387
    ns_semyon "Только загадок в следующий раз поменьше, ладно?"
    # DOCX 3.0: абзац 16388
    "Она тихо рассмеялась."
    # DOCX 3.0: абзац 16389
    ns_semyon "И желательно, чтобы сзади никто не топал и не повторял одно слово по кругу."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_shy_upset',):
        show ns_ed_sixo pioneer_shy_upset as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16390
    "Улыбка с её лица сразу пропала, и пальцы снова потянулись к косичке."
    # DOCX 3.0: абзац 16391
    "Я понял, что ляпнул лишнее."
    # DOCX 3.0: абзац 16392
    ns_semyon "Ты сама-то как?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16393
    ns_sixo "Всё ещё потряхивает."
    # DOCX 3.0: абзац 16394
    "Она посмотрела на меня."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16395
    ns_sixo "А тебя?"
    # DOCX 3.0: абзац 16396
    ns_semyon "Тоже."
    # DOCX 3.0: абзац 16397
    "Она на мгновение замялась."
    # DOCX 3.0: абзац 16398
    ns_sixo "Даже сейчас?"
    # DOCX 3.0: абзац 16399
    ns_semyon "Ага."
    # DOCX 3.0: абзац 16399
    ns_semyon "Вроде уже здесь, а внутри всё равно не отпускает."
    # DOCX 3.0: абзац 16400
    "Она кивнула."
    # DOCX 3.0: абзац 16401
    ns_sixo "У меня точно так же."
    # DOCX 3.0: абзац 16402
    "Мы ещё немного посидели в тишине."
    # DOCX 3.0: абзац 16403
    "С площади хорошо просматривались освещённые дорожки, по которым изредка проходили запоздалые пионеры."
    # DOCX 3.0: абзац 16404
    "Я прислушивался к их шагам — обычные, живые шаги по асфальту, без железного стука."
    # DOCX 3.0: абзац 16405
    "Наконец 6O отпустила волосы и спокойно сложила руки на коленях."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16406
    ns_sixo "Семён, завтра ещё поговорим?"
    # DOCX 3.0: абзац 16407
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 16407
    ns_semyon "Сегодня у меня голова уже не варит."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16408
    ns_sixo "У меня тоже."
    # DOCX 3.0: абзац 16409
    "Она улыбнулась."
    # DOCX 3.0: абзац 16410
    "Я глянул на Девятку, который терпеливо ждал на соседней скамейке."
    # DOCX 3.0: абзац 16411
    ns_semyon "Пора нам, наверное, расходиться."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16412
    "Я встал, стараясь не опираться на левую руку, и 6O поднялась следом."
    # DOCX 3.0: абзац 16413
    "Девятка подошёл к нам."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16414
    ns_nines "Ну что, теперь к себе?"
    # DOCX 3.0: абзац 16415
    ns_semyon "Да, пошли."
    # DOCX 3.0: абзац 16416
    "До развилки мы дошли втроём: 6O держалась рядом со мной и то и дело поглядывала на тёплые окна домиков."
    # DOCX 3.0: абзац 16417
    "У поворота она остановилась."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 16418
    ns_sixo "Мне сюда."
    # DOCX 3.0: абзац 16418
    ns_sixo "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16419
    ns_semyon "Спокойной."
    # DOCX 3.0: абзац 16420
    "Она помахала нам и свернула к своему домику."
    # DOCX 3.0: абзац 16421
    "Я проводил её глазами: в темноте чётко белели две знакомые косички, и от этого на душе стало заметно спокойнее."
    # DOCX 3.0: абзац 16422
    "Мы с Девяткой пошли дальше по освещённой аллее."
    jump ns_ed_3_05693
    jump ns_ed_3_05438
