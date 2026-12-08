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
    "Я убрал правую руку с перил и уже собирался спуститься с крыльца, когда за спиной послышался голос Белой."
    show ns_ed_white pioneer_idle_neutral as ns_d1_white at ns_middle(0.5)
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
    "Я осторожно повернул левую кисть."
    ns_semyon "Нет."
    ns_semyon "Попола хорошо сделала."
    $ ns_reveal_name('white')
    ns_white "Вот и хорошо."
    "Она уже собиралась вернуться в домик, однако задержалась у порога."
    "Девятка, стоявший возле двери, спустился на нижнюю ступеньку, оставив нас поговорить."
    "Я посмотрел на Белую."
    "Ещё несколько часов назад мы сидели у неё за столом и смеялись над собственными привычками собирать вещи перед поездкой."
    "Тогда меня совершенно не интересовало, откуда она приехала в этот лагерь и почему занимает должность командующей."
    "Мне просто было приятно провести с ней немного времени."
    "Теперь даже начать обыкновенный разговор оказалось непросто."
    "Я понимал, что Белая уже признала свою ошибку."
    "Да и возвращаться к тому, о чём мы несколько минут назад говорили в домике, совершенно не хотелось."
    "Однако оставалось ещё кое-что."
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
    "Честно говоря, ещё днём мне казалось, что никакие обстоятельства не смогут помешать нам спокойно выпить по чашке чая."
    "Теперь я уже не был в этом настолько уверен."
    "Однако отменять встречу только потому, что узнал о Белой нечто неожиданное, тоже не хотелось."
    ns_semyon "Не хочу пока ничего отменять."
    ns_semyon "Давайте завтра решим."
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('pioneer_idle_slight_smile',):
        show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Белая чуть улыбнулась."
    show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Тогда чай остаётся в силе."
    ns_semyon "Только без документов, как договаривались."
    $ ns_reveal_name('white')
    ns_white "Без документов."
    "Я невольно улыбнулся."
    ns_semyon "А то сегодня мы с вами уже достаточно всего обсудили."
    ns_white "Это верно."
    jump ns_ed_3_05548
label ns_ed_3_05540:
    pass
    if not (ns_edition_flags.get('day3_white_tea', -1) == 1):
        jump ns_ed_3_05548
    "Я немного помедлил, прежде чем заговорить."
    ns_semyon "Знаете, а ведь хорошо сегодня за чаем посидели."
    "Белая посмотрела на меня."
    $ ns_reveal_name('white')
    ns_white "Мне тоже понравилось."
    ns_semyon "Хотелось бы как-нибудь повторить."
    ns_semyon "Когда всё это немного уляжется."
    "Она чуть улыбнулась."
    $ ns_reveal_name('white')
    ns_white "Приходи, когда захочешь."
    "Я поправил галстук."
    ns_semyon "Посмотрим."
    ns_semyon "Сейчас даже не знаю, каким будет завтрашний день."
    $ ns_reveal_name('white')
    ns_white "Необязательно решать сегодня."
    ns_semyon "Наверное, вы правы."
    "Я посмотрел на дверь её домика."
    "В конце концов, никто не мешал мне зайти сюда снова, когда захочется просто поговорить."
label ns_ed_3_05548:
    pass
    "Я повернулся к Девятке, ожидавшему меня возле ступенек."
    ns_semyon "Ладно."
    ns_semyon "Пойду домой."
    $ ns_reveal_name('white')
    ns_white "Спокойной ночи, Семён."
    ns_semyon "И вам."
    "Она вернулась в домик и прикрыла за собой дверь."
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    "За окном по-прежнему горела настольная лампа."
    "Я спустился по ступенькам и поравнялся с Девяткой."
    ns_semyon "Пойдём."
    ns_semyon "И помнишь насчёт света?"
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.72)
    show ns_ed_nines as ns_d1_nines at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Помню."
    ns_nines "Не будем выключать."
    "Я осторожно поправил правой рукой край повязки на левом запястье."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы направились по освещённой аллее к своему домику."
    "Что будет завтра, я пока не знал."
    "Возможно, после утреннего разговора у меня появится ещё больше вопросов."
    "Возможно, даже к четырём часам мне совершенно расхочется кого-либо видеть."
    "Но сегодняшний чай всё равно оставался одним из приятных воспоминаний об этом дне."
    jump ns_ed_3_05693
    jump ns_ed_3_05564
