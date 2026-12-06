# -*- coding: utf-8 -*-
label ns_ed_1_00873:
    pass
    $ save_name = "Сцена 1. По дороге в столовую"
    $ ns_d1_scene_name = "Сцена 1. По дороге в столовую"
    $ ns_v611_scene = "Сцена 1. По дороге в столовую"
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
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Мы с 9S неспешно шли между домиками."
    "Сосед рассказывал мне о техническом клубе, который, судя по всему, занимал значительную часть его свободного времени."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Вообще у нас оборудования достаточно."
    ns_nines "Только далеко не всё в рабочем состоянии."
    ns_semyon "А новое привозят?"
    $ ns_reveal_name('nines')
    ns_nines "Иногда."
    ns_nines "Но мне гораздо интереснее разобраться с тем, что уже есть."
    ns_semyon "Даже если оно окончательно сломалось?"
    $ ns_reveal_name('nines')
    ns_nines "Особенно если оно окончательно сломалось."
    "Он посмотрел на меня и улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Иначе какой смысл?"
    "Определённо поладил бы с Шуриком."
    "Мы вышли на главную аллею."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возле одной из клумб я заметил девушку, склонившуюся над цветами."
    "Рядом с ней на дорожке стояла металлическая лейка."
    "9S тоже обратил на неё внимание и помахал рукой."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Доброе утро, 6O!"
    "Девушка подняла голову."
    ns_edition_voice_0 "Девять-Эс!"
    ns_edition_voice_0 "Доброе утро!"
    "Она поднялась, отряхнула колени и только тогда заметила меня."
    ns_edition_voice_0 "Ой!"
    ns_edition_voice_0 "А это кто с тобой?"
    $ ns_reveal_name('nines')
    ns_nines "Семён."
    ns_nines "Сегодня приехал."
    ns_nines "Теперь мы вместе живём."
    "Девушка с любопытством посмотрела на меня."
    "Длинные светлые волосы, собранные в косы, голубые глаза и широкая улыбка."
    "Пожалуй, из всех встреченных сегодня людей именно она больше всего напоминала мне Славю."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Приятно познакомиться!"
    ns_sixo "Я 6O!"
    ns_semyon "Взаимно."
    "Шесть-О. Ладно."
    "Уже даже не удивляет."
    "6O повернулась к 9S."
    $ ns_reveal_name('sixo')
    ns_sixo "Представляешь, сегодня ещё два распустились!"
    "Она указала на клумбу."
    "9S подошёл ближе и наклонился, рассматривая цветы."
    $ ns_reveal_name('nines')
    ns_nines "Те самые, которые ты пересадила несколько дней назад?"
    $ ns_reveal_name('sixo')
    ns_sixo "Да!"
    ns_sixo "Я думала, они вообще не приживутся."
    ns_sixo "А теперь посмотри!"
    "Я подошёл к ним."
    "Среди зелёных листьев действительно виднелись несколько раскрывшихся цветков."
    "6O присела возле клумбы и осторожно приподняла один из листьев, под которым скрывался ещё не раскрывшийся бутон."
    $ ns_reveal_name('sixo')
    ns_sixo "Вот этот, думаю, завтра распустится."
    ns_sixo "Хотя вчера я так же думала про соседний."
    "Она подняла на меня глаза."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, а у тебя дома цветы есть?"
    "В моей квартире, насколько я помнил, из живых организмов присутствовал преимущественно я сам."
label ns_ed_1_00918:
    pass
    menu:
        "У меня даже кактус не выжил":
            jump ns_ed_1_00921
        "Дома нет, но здесь красивые":
            jump ns_ed_1_00938
label ns_ed_1_00921:
    pass
    $ ns_edition_flags['day1_flowers_response'] = 0
    ns_semyon "У меня даже кактус не выжил."
    "6O удивлённо посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Кактус?"
    ns_semyon "Угу."
    ns_semyon "Решил, что раз уж он растёт в пустыне, то поливать его вообще необязательно."
    $ ns_reveal_name('nines')
    ns_nines "И сколько он продержался?"
    ns_semyon "Не знаю."
    ns_semyon "Я довольно поздно заметил, что с ним что-то не так."
    "6O прикрыла рот ладонью, но сдержать смех у неё не получилось."
    $ ns_reveal_name('sixo')
    ns_sixo "Бедный кактус!"
    ns_semyon "Зато теперь у меня нет никаких проблем с комнатными растениями."
    $ ns_reveal_name('sixo')
    ns_sixo "Конечно, если у тебя их совсем нет!"
    $ ns_reveal_name('sixo')
    ns_sixo "Слушай, а хочешь, я покажу тебе, как за ними ухаживать?"
    ns_sixo "Это совсем не сложно."
    ns_semyon "После истории с кактусом ты всё ещё готова доверить мне растения?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ну, сразу самые любимые я тебе, пожалуй, не доверю."
    "Она улыбнулась."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Но научиться же никогда не поздно!"
    "Кажется, я только что записался на курсы реабилитации цветоводов."
    jump ns_ed_1_00953
label ns_ed_1_00938:
    pass
    $ ns_edition_flags['day1_flowers_response'] = 1
    ns_semyon "Дома нет, но здесь красивые."
    "6O посмотрела на цветы, возле которых стояла."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда?"
    ns_sixo "Спасибо!"
    "Она осторожно расправила несколько листьев."
    $ ns_reveal_name('sixo')
    ns_sixo "Я сначала хотела посадить их немного дальше друг от друга."
    ns_sixo "Но тогда здесь осталось бы слишком много пустого места."
    ns_semyon "Ты сама всю клумбу сделала?"
    $ ns_reveal_name('sixo')
    ns_sixo "Не совсем."
    ns_sixo "Землю мне помогли подготовить."
    ns_sixo "А вот цветы я уже сама выбирала и высаживала."
    "Она указала на дальнюю часть клумбы."
    $ ns_reveal_name('sixo')
    ns_sixo "Там ещё ничего не зацвело."
    ns_sixo "Но когда зацветёт, должно получиться очень красиво."
    ns_semyon "Тогда посмотрю через несколько дней."
    "6O повернулась ко мне."
    $ ns_reveal_name('sixo')
    ns_sixo "Обязательно!"
    ns_sixo "Мне интересно, что ты скажешь, когда всё будет готово."
    "Она снова посмотрела на клумбу."
    $ ns_reveal_name('sixo')
    ns_sixo "Хотя самой уже не терпится."
    jump ns_ed_1_00953
label ns_ed_1_00953:
    pass
    "9S взглянул на наручные часы."
    $ ns_reveal_name('nines')
    ns_nines "6O, ты завтракать собираешься?"
    "Девушка посмотрела на оставленную возле дорожки лейку."
    $ ns_reveal_name('sixo')
    ns_sixo "Ой, точно!"
    ns_sixo "Сейчас, только закончу."
    "Она взяла лейку и вернулась к краю клумбы, который ещё не успела полить."
    "Мы с 9S немного отошли, чтобы не мешать ей."
    "6O распределила оставшуюся воду между растениями, после чего приподняла лейку и заглянула внутрь."
    $ ns_reveal_name('sixo')
    ns_sixo "Всё!"
    "Она отнесла пустую лейку к краю клумбы и поставила её на землю."
    $ ns_reveal_name('sixo')
    ns_sixo "После завтрака заберу."
    ns_sixo "Мне всё равно ещё сюда возвращаться."
    "Присоединившись к нам, она направилась в сторону столовой."
    $ ns_reveal_name('sixo')
    ns_sixo "Кстати, Семён, ты уже с кем-нибудь познакомился?"
    ns_semyon "С 2B, командующей и вот с вами."
    $ ns_reveal_name('sixo')
    ns_sixo "С 2B?"
    "Она посмотрела на 9S."
    $ ns_reveal_name('sixo')
    ns_sixo "Её сегодня к воротам отправляли?"
    $ ns_reveal_name('nines')
    ns_nines "Видимо."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, она тебя не напугала?"
    ns_semyon "Да нет."
    ns_semyon "Просто у меня возникло ощущение, что я прибыл не в пионерский лагерь, а в воинскую часть."
    $ ns_reveal_name('nines')
    ns_nines "Это на неё похоже."
    $ ns_reveal_name('sixo')
    ns_sixo "Ты только не подумай ничего плохого!"
    ns_sixo "Она на самом деле хорошая."
    ns_sixo "Просто иногда слишком серьёзная."
    ns_semyon "Уже заметил."
    "За разговором мы добрались до столовой."
    jump ns_ed_1_00977
