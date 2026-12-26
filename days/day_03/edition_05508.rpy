# -*- coding: utf-8 -*-
label ns_ed_3_05508:
    pass
    $ save_name = "D3-07F — Чай остаётся в силе"
    $ ns_d1_scene_name = "D3-07F — Чай остаётся в силе"
    $ ns_v611_scene = "D3-07F"
    # Музыкальный акцент: Белая сохраняет приглашение на чай.
    play music "mods/Nier sovyonok/audio/ost/warm_horizon.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["warm_horizon"])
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
    # DOCX служебная ремарка, абзац 16498: Вариант: Белая
    # DOCX служебная ремарка, абзац 16499: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью / Спрайт: Белая (выходит на крыльцо, придерживая дверь)
    # DOCX 3.0: абзац 16500
    "Я убрал правую руку с перил и уже шагнул к ступенькам, когда за спиной позвала Белая."
    show ns_ed_white pioneer_idle_neutral as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16501
    ns_white "Семён, подожди."
    # DOCX 3.0: абзац 16502
    "Я обернулся: она вышла на крыльцо, придерживая дверь."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16503
    ns_white "На одну минуту."
    # DOCX 3.0: абзац 16504
    ns_semyon "Да, я слушаю."
    # DOCX 3.0: абзац 16505
    "Я развернулся к ней, оставшись у перил."
    # DOCX 3.0: абзац 16506
    "Белая скользнула взглядом по повязке."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16507
    ns_white "Не тянет?"
    # DOCX 3.0: абзац 16508
    "Я осторожно провернул левую кисть."
    # DOCX 3.0: абзац 16509
    ns_semyon "Нет, Попола хорошо перевязала."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16510
    ns_white "Вот и хорошо."
    # DOCX 3.0: абзац 16511
    "Она вроде бы уже собиралась уйти обратно внутрь, но задержалась на пороге."
    # DOCX 3.0: абзац 16512
    "Девятка, стоявший рядом, тактично спустился на нижнюю ступеньку, оставляя нам пару шагов пространства."
    # DOCX 3.0: абзац 16513
    "Я смотрел на Белую."
    # DOCX 3.0: абзац 16514
    "Ещё днём мы спокойно пили чай у неё за столом и смеялись над тем, кто как собирает вещи в дорогу."
    # DOCX 3.0: абзац 16515
    "Тогда мне было плевать, откуда она здесь взялась и почему командует лагерем — просто было легко и приятно посидеть рядом."
    # DOCX 3.0: абзац 16516
    "Теперь даже начать обычный разговор выходило с натяжкой."
    # DOCX 3.0: абзац 16517
    "Я понимал, что свою ошибку она уже признала прямо, без увёрток, и заново пережёвывать ночной разговор в домике совершенно не хотелось."
    # DOCX 3.0: абзац 16518
    "Но одна вещь всё ещё висела в воздухе."
label ns_ed_3_05528:
    pass
    if not (ns_edition_flags.get('day3_white_tea', -1) == 0):
        jump ns_ed_3_05540
    # DOCX служебная ремарка, абзац 16519: IF днём Семён договорился с Белой о завтрашнем чаепитии
    # DOCX 3.0: абзац 16520
    ns_semyon "Слушайте, а насчёт завтра…"
    # DOCX 3.0: абзац 16521
    "Белая повернула ко мне голову."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16522
    ns_white "Чай?"
    # DOCX 3.0: абзац 16523
    ns_semyon "Да."
    # DOCX 3.0: абзац 16523
    ns_semyon "Мы же вроде договаривались около четырёх."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16524
    ns_white "Я помню."
    # DOCX 3.0: абзац 16524
    ns_white "Но спокойно пойму, если ты захочешь отменить."
    # DOCX 3.0: абзац 16525
    "Я перевёл взгляд на освещённое окно её домика."
    # DOCX 3.0: абзац 16526
    "Днём мне казалось, что ничто на свете не помешает нам просто выпить по чашке чая, а теперь такой уверенности уже не было."
    # DOCX 3.0: абзац 16527
    "Вот только отменять встречу сгоряча, просто потому что за один вечер на меня вывалили слишком много правды, тоже не хотелось."
    # DOCX 3.0: абзац 16528
    ns_semyon "Не хочу сейчас ничего отменять."
    # DOCX 3.0: абзац 16528
    ns_semyon "Давайте решим завтра по обстановке."
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('pioneer_idle_slight_smile',):
        show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('white')
    # DOCX служебная ремарка, абзац 16529: Спрайт: Белая — сдержанная тёплая улыбка
    # DOCX 3.0: абзац 16530
    ns_white "Хорошо."
    # DOCX 3.0: абзац 16530
    ns_white "Тогда чай остаётся в силе."
    # DOCX 3.0: абзац 16531
    ns_semyon "Только без бумаг и отчётов, как договаривались."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16532
    ns_white "Без бумаг."
    # DOCX 3.0: абзац 16533
    ns_semyon "А то за сегодня мы и так наговорились на неделю вперёд."
    # DOCX 3.0: абзац 16534
    ns_white "Это точно."
    jump ns_ed_3_05548
label ns_ed_3_05540:
    pass
    if not (ns_edition_flags.get('day3_white_tea', -1) == 1):
        jump ns_ed_3_05548
    # DOCX служебная ремарка, абзац 16535: END
    # DOCX служебная ремарка, абзац 16536: IF днём Семён поблагодарил Белую за чай и ушёл без новой договорённости
    # DOCX 3.0: абзац 16537
    "Я на мгновение замялся, подбирая слова."
    # DOCX 3.0: абзац 16538
    ns_semyon "Знаете, а ведь хорошо мы сегодня за чаем посидели."
    # DOCX 3.0: абзац 16539
    "Белая внимательно посмотрела на меня."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16540
    ns_white "Мне тоже понравилось."
    # DOCX 3.0: абзац 16541
    ns_semyon "Хотелось бы как-нибудь повторить."
    # DOCX 3.0: абзац 16541
    ns_semyon "Когда вся эта каша немного осядет."
    $ ns_reveal_name('white')
    # DOCX служебная ремарка, абзац 16542: Спрайт: Белая — сдержанная тёплая улыбка
    # DOCX 3.0: абзац 16543
    ns_white "Приходи, когда захочешь."
    # DOCX 3.0: абзац 16544
    "Я поправил галстук."
    # DOCX 3.0: абзац 16545
    ns_semyon "Посмотрим."
    # DOCX 3.0: абзац 16545
    ns_semyon "Сейчас даже не загадываю, что завтра принесёт."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16546
    ns_white "Сегодня ничего решать не нужно."
    # DOCX 3.0: абзац 16547
    ns_semyon "Наверное, вы правы."
    # DOCX 3.0: абзац 16548
    "Я глянул на дверь её домика: в конце концов, никто не запрещал мне зайти сюда снова, когда просто захочется спокойно поговорить."
label ns_ed_3_05548:
    pass
    # DOCX служебная ремарка, абзац 16549: END
    # DOCX 3.0: абзац 16550
    "Я повернулся к Девятке, который ждал у ступенек."
    # DOCX 3.0: абзац 16551
    ns_semyon "Ладно, пойду я домой."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16552
    ns_white "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16553
    ns_semyon "И вам."
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 16554: Спрайт: Белая уходит в домик
    # DOCX 3.0: абзац 16555
    "Она скрылась за дверью и тихо прикрыла её — за окном всё так же ровно горела настольная лампа."
    # DOCX 3.0: абзац 16556
    "Я спустился по ступенькам и поравнялся с Девяткой."
    # DOCX 3.0: абзац 16557
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 16557
    ns_semyon "И помнишь про свет?"
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.72)
    show ns_ed_nines as ns_d1_nines at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16558
    ns_nines "Помню."
    # DOCX 3.0: абзац 16558
    ns_nines "Оставим гореть."
    # DOCX 3.0: абзац 16559
    "Я осторожно поправил правой рукой край бинта на левом запястье, и мы двинулись по освещённой аллее к нашему домику."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16560
    "Что будет завтра, я не знал: может, после утреннего разбора вопросов станет ещё больше, а может, к четырём часам мне вообще никого не захочется видеть."
    # DOCX 3.0: абзац 16561
    "Но сегодняшний чай всё равно остался одним из самых тёплых моментов этого длинного дня."
    jump ns_ed_3_05693
    jump ns_ed_3_05564
