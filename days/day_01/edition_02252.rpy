# -*- coding: utf-8 -*-
label ns_ed_1_02252:
    pass
    $ save_name = "Сцена 3. После обеда"
    $ ns_d1_scene_name = "Сцена 3. После обеда"
    $ ns_v611_scene = "Сцена 3. После обеда"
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
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "На улице я остановился возле перил и посмотрел на небо."
    "Солнце припекало уже гораздо сильнее, чем утром."
    "9S спустился с крыльца и повернулся к нам."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ладно, я тогда домой."
    ns_nines "Увидимся!"
    ns_semyon "Давай."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "До встречи, 9S."
    "Он помахал нам рукой и направился к жилым домикам."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил его взглядом и повернулся к 2B."
    show ns_ed_cg ed1_7 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    ns_semyon "Слушай, а к лодочной станции сейчас ходить можно?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Можно."
    ns_twob "Только лодки без разрешения брать нельзя."
    ns_semyon "Да я просто хотел возле воды прогуляться."
    ns_semyon "Здесь уже жарковато."
    "2B посмотрела на дорожку, ведущую в сторону реки."
    $ ns_reveal_name('twob')
    ns_twob "Я тоже туда собиралась."
    ns_semyon "Правда?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Там обычно прохладнее."
    "Спустившись с крыльца, мы остановились у дорожки."
    $ ns_reveal_name('twob')
    ns_twob "Идём вместе?"
    "Предложение поступило от самой 2B."
    "Интересно."
    ns_semyon "Пойдём."
    hide ns_ed_frame
    $ ns_background('ext_path2_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Поначалу мы шли молча."
    "Впрочем, после утреннего знакомства я уже примерно представлял, что 2B не из тех людей, которые будут разговаривать лишь ради того, чтобы заполнить тишину."
    "Мне же хотелось воспользоваться возможностью узнать её немного лучше."
    ns_semyon "А ты сама чем обычно занимаешься в свободное время?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "По-разному."
    "Я подождал продолжения."
    "Его не последовало."
    ns_semyon "Например?"
    "Она посмотрела на меня."
    $ ns_reveal_name('twob')
    ns_twob "Читаю."
    ns_twob "Иногда тренируюсь."
    ns_twob "Гуляю."
    ns_semyon "А чем-нибудь исключительно бесполезным занимаешься?"
    $ ns_reveal_name('twob')
    ns_twob "Что ты подразумеваешь под бесполезным?"
    ns_semyon "Ну, допустим, провести половину дня на пляже."
    ns_semyon "Или просто полежать на кровати и ничего не делать."
    $ ns_reveal_name('twob')
    ns_twob "Если это позволяет восстановить силы, занятие нельзя назвать бесполезным."
    "Я задумался над её словами."
    ns_semyon "Знаешь, с таким подходом я мог бы оправдать большую часть своей жизни."
    "2B посмотрела на меня и снова повернулась к дорожке."
    $ ns_reveal_name('twob')
    ns_twob "Не думаю, что отдых должен занимать большую часть жизни."
    ns_semyon "Эх."
    ns_semyon "А я уже обрадовался."
    "Мы продолжили путь."
    "Вскоре между деревьями показалась река."
    jump ns_ed_1_02302
