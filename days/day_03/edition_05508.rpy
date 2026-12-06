# -*- coding: utf-8 -*-
label ns_ed_3_05508:
    pass
    $ save_name = "D3-07F — Чай остаётся в силе"
    $ ns_d1_scene_name = "D3-07F — Чай остаётся в силе"
    $ ns_v611_scene = "D3-07F"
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
    "Я убрал левую руку с перил и уже собирался спуститься с крыльца, когда за спиной послышался голос Белой."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Семён, подожди."
    "Я обернулся."
    "Она вышла на крыльцо и придержала за собой дверь."
    $ ns_reveal_name('white')
    ns_white "Ещё на минуту."
    ns_semyon "Да, я слушаю."
    "Я повернулся к ней, оставшись возле перил."
    "Белая посмотрела на повязку."
    $ ns_reveal_name('white')
    ns_white "Не мешает?"
    "Я осторожно повернул кисть."
    ns_semyon "Нет."
    ns_semyon "Попола хорошо сделала."
    $ ns_reveal_name('white')
    ns_white "Вот и хорошо."
    "Она уже собиралась вернуться в домик, однако задержалась у порога."
    "Девятка, стоявший возле двери, спустился на нижнюю ступеньку, оставив нас поговорить."
    "Ещё несколько часов назад мы сидели у неё за столом и смеялись над собственными привычками собирать вещи перед поездкой."
    "Теперь даже начать обыкновенный разговор с ней оказалось непросто."
label ns_ed_3_05528:
    pass
    if not (ns_edition_flags.get('day3_white_tea', -1) == 0):
        jump ns_ed_3_05540
    ns_semyon "Слушайте, а насчёт завтра…"
    "Белая повернулась ко мне."
    $ ns_reveal_name('white')
    ns_white "Чай?"
    ns_semyon "Да."
    ns_semyon "Мы ведь договорились около четырёх."
    $ ns_reveal_name('white')
    ns_white "Помню."
    ns_white "Но пойму, если тебе захочется отменить встречу."
    "Я посмотрел на освещённое окно её домика."
    ns_semyon "Не хочу пока ничего отменять."
    ns_semyon "Давайте завтра решим."
    "Белая чуть улыбнулась."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Тогда чай остаётся в силе."
    ns_semyon "Только без документов, как договаривались."
    $ ns_reveal_name('white')
    ns_white "Без документов."
    jump ns_ed_3_05548
label ns_ed_3_05540:
    pass
    if not (ns_edition_flags.get('day3_white_tea', -1) == 1):
        jump ns_ed_3_05548
    ns_semyon "Знаете, а ведь хорошо сегодня за чаем посидели."
    $ ns_reveal_name('white')
    ns_white "Мне тоже понравилось."
    ns_semyon "Хотелось бы как-нибудь повторить."
    ns_semyon "Когда всё это немного уляжется."
    $ ns_reveal_name('white')
    ns_white "Приходи, когда захочешь."
    "Я поправил галстук."
    ns_semyon "Посмотрим."
    ns_semyon "Сейчас даже не знаю, каким будет завтрашний день."
    $ ns_reveal_name('white')
    ns_white "Необязательно решать сегодня."
label ns_ed_3_05548:
    pass
    "Я посмотрел на Девятку, ожидавшего меня возле ступенек."
    ns_semyon "Ладно."
    ns_semyon "Пойду домой."
    $ ns_reveal_name('white')
    ns_white "Спокойной ночи, Семён."
    ns_semyon "И вам."
    "Она вернулась в домик и прикрыла за собой дверь."
    "За окном по-прежнему горела настольная лампа."
    "Я спустился по ступенькам и поравнялся с Девяткой."
    ns_semyon "Пойдём."
    ns_semyon "И помнишь насчёт света?"
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Помню."
    ns_nines "Не будем выключать."
    "Я осторожно поправил край повязки на правом запястье."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы направились по освещённой аллее к своему домику."
    "Что будет завтра, я пока не знал."
    "Но сегодняшний чай всё равно оставался одним из приятных воспоминаний об этом дне."
    jump ns_ed_3_05693
    jump ns_ed_3_05564
