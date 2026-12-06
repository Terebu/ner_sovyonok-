# -*- coding: utf-8 -*-
label ns_ed_1_02454:
    pass
    $ save_name = "Сцена 5. Обратно в лагерь"
    $ ns_d1_scene_name = "Сцена 5. Обратно в лагерь"
    $ ns_v611_scene = "Сцена 5. Обратно в лагерь"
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
    "2B посмотрела на наручные часы."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Скоро нужно возвращаться."
    ns_semyon "Уже?"
    $ ns_reveal_name('twob')
    ns_twob "Через некоторое время мне нужно зайти к командующей."
    "Я посмотрел на солнце."
    "Да уж."
    "Незаметно время прошло."
    ns_semyon "Тогда пойдём."
    ns_semyon "Мне здесь одному всё равно делать особо нечего."
    "2B кивнула, и мы направились обратно."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path2_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "На обратном пути я заметил возле дорожки ещё несколько довольно плоских камней."
    "На мгновение захотелось подобрать один из них, но, подумав, решил оставить его на месте."
    "В следующий раз найдём."
    ns_semyon "Кстати, если ещё захочешь сюда сходить, можешь позвать меня."
    "2B повернула голову."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_semyon "Только в следующий раз придумаем что-нибудь другое."
    ns_semyon "А то чувствую, с такими темпами мне скоро придётся у тебя учиться."
    $ ns_reveal_name('twob')
    ns_twob "Тогда тебе стоит больше практиковаться."
    "Я посмотрел на неё."
    "Судя по выражению её лица, это всё-таки была шутка."
    ns_semyon "Вот ведь."
    ns_semyon "Уже и здесь требуют повышения квалификации."
    "Мы вышли на площадь."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возле памятника 2B остановилась."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Мне к командующей."
    ns_semyon "Хорошо."
    ns_semyon "Тогда до встречи."
    $ ns_reveal_name('twob')
    ns_twob "До встречи, Семён."
    "Она направилась в сторону жилых домиков."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил её взглядом."
    "А ведь неплохо погуляли."
    "А ведь утром она напоминала мне сотрудника военного комиссариата."
    "Я улыбнулся и направился в сторону ближайшей свободной скамейки."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "До полдника оставалось ещё достаточно времени."
    jump ns_ed_1_02492
