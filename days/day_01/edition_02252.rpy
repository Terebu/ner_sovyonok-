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
    "Солнце уже заметно припекало."
    "Я остановился возле перил у столовой и поднял голову."
    "Утром жара почти не ощущалась, но теперь воздух над площадью словно начал густеть."
    "Даже находиться на открытом месте становилось не особенно приятно."
    "2B остановилась неподалёку."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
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
    "2B посмотрела на дорожку, уходившую между деревьями."
    $ ns_reveal_name('twob')
    ns_twob "Я тоже туда собиралась."
    ns_semyon "Правда?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Там обычно прохладнее."
    "Она ненадолго задержала взгляд на дорожке, а затем повернулась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Идём вместе?"
    "Предложение поступило от самой 2B."
    "Интересно."
    ns_semyon "Пойдём."
    "Мы спустились с крыльца и направились к дорожке."
    hide ns_ed_frame
    $ ns_background('ext_path2_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Поначалу шли молча."
    "Я уже успел немного познакомиться с 2B и понял, что она не из тех людей, которые будут разговаривать исключительно ради того, чтобы заполнить тишину."
    "Если ей нечего сказать, она спокойно продолжит идти, не испытывая необходимости придумывать очередную тему."
    "Впрочем, меня такое положение дел вполне устраивало."
    "Просто хотелось воспользоваться случаем и узнать её немного лучше."
    ns_semyon "А ты сама чем обычно занимаешься в свободное время?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "По-разному."
    "Я посмотрел на неё, ожидая продолжения."
    "Однако девушка спокойно продолжала идти."
    "Ну да."
    "Очень содержательный ответ."
    ns_semyon "Например?"
    "2B повернула голову."
    $ ns_reveal_name('twob')
    ns_twob "Читаю."
    ns_twob "Иногда тренируюсь."
    ns_twob "Гуляю."
    ns_semyon "А чем-нибудь исключительно бесполезным занимаешься?"
    "2B немного замедлила шаг."
    $ ns_reveal_name('twob')
    ns_twob "Что ты подразумеваешь под бесполезным?"
    ns_semyon "Ну, допустим, провести половину дня на пляже."
    ns_semyon "Или просто полежать на кровати и ничего не делать."
    "2B задумалась."
    $ ns_reveal_name('twob')
    ns_twob "Если это позволяет восстановить силы, занятие нельзя назвать бесполезным."
    "Я ненадолго замолчал."
    "Вот это я понимаю."
    "Человек умеет находить практическое применение даже безделью."
    ns_semyon "Знаешь, с таким подходом я мог бы оправдать большую часть своей жизни."
    "2B посмотрела на меня, после чего снова повернулась к дорожке."
    $ ns_reveal_name('twob')
    ns_twob "Не думаю, что отдых должен занимать большую часть жизни."
    ns_semyon "Эх."
    ns_semyon "А я уже обрадовался."
    "Она ничего не ответила."
    "Но мне показалось, что уголки её губ едва заметно дрогнули."
    "Мы продолжили путь."
    "Солнце пробивалось сквозь кроны деревьев, оставляя на дорожке чередующиеся пятна света и тени."
    "Здесь уже было заметно прохладнее, чем возле столовой."
    "Время от времени налетал лёгкий ветерок, шевеливший листья."
    "Вскоре между деревьями показалась вода."
    "За поворотом находилась лодочная станция."
    jump ns_ed_1_02302
