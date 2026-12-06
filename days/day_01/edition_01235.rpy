# -*- coding: utf-8 -*-
label ns_ed_1_01235:
    pass
    $ save_name = "Сцена 2. Спортивная площадка"
    $ ns_d1_scene_name = "Сцена 2. Спортивная площадка"
    $ ns_v611_scene = "Сцена 2. Спортивная площадка"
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
    $ ns_background('ext_playground_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "На площадке было почти пусто."
    "У баскетбольного кольца тренировалась беловолосая девушка."
    show ns_ed_cg ed1_2 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она несколько раз ударила мячом об землю, прицелилась и бросила."
    "Мяч ударился о край кольца и отлетел в сторону."
    "Девушка поймала его, немного отошла назад и повторила бросок."
    "На этот раз получилось."
label ns_ed_1_01243:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 0):
        jump ns_ed_1_01245
    "А, знакомая любительница сладкого чая."
    jump ns_ed_1_01248
label ns_ed_1_01245:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 1):
        jump ns_ed_1_01248
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Длинные белые волосы и пионерская форма."
    "Судя по всему, ещё одна представительница нашего отряда."
label ns_ed_1_01248:
    pass
    "Я остановился возле края площадки, наблюдая за её тренировкой."
    "После очередного броска мяч неудачно отскочил от щита и покатился в мою сторону."
    "Я остановил его подошвой кеда."
    "Девушка направилась ко мне."
label ns_ed_1_01254:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 0):
        jump ns_ed_1_01256
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Мяч подашь?"
    jump ns_ed_1_01258
label ns_ed_1_01256:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 1):
        jump ns_ed_1_01258
    ns_edition_voice_0 "Мяч подашь?"
label ns_ed_1_01258:
    pass
    "Я наклонился, поднял его и бросил ей."
    "Она поймала мяч обеими руками."
label ns_ed_1_01261:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 0):
        jump ns_ed_1_01263
    $ ns_reveal_name('a2')
    ns_a2 "Спасибо."
    jump ns_ed_1_01271
label ns_ed_1_01263:
    pass
    if not (ns_edition_flags.get('day1_sugar_help', -1) == 1):
        jump ns_ed_1_01271
    ns_edition_voice_0 "Спасибо."
    "Девушка уже собиралась вернуться к кольцу, когда я решил представиться."
    ns_semyon "Кстати, меня Семёном зовут."
    ns_semyon "Сегодня приехал."
    "Она остановилась и посмотрела на меня."
    $ ns_reveal_name('a2')
    ns_a2 "A2."
    ns_semyon "Приятно познакомиться."
    "A2 коротко кивнула."
label ns_ed_1_01271:
    pass
    "Она вернулась к линии броска."
    "Я немного постоял у края площадки."
    ns_semyon "Часто здесь тренируешься?"
    "A2 бросила мяч и проследила за его полётом."
    $ ns_reveal_name('a2')
    ns_a2 "Когда есть время."
    "Мяч прошёл через кольцо."
    "Она подобрала его и повернулась ко мне."
    $ ns_reveal_name('a2')
    ns_a2 "Сам играешь?"
    "Я посмотрел на баскетбольное кольцо."
    "Последний раз мне доводилось играть ещё в школе."
    "Да и особенными спортивными достижениями я никогда не отличался."
label ns_ed_1_01282:
    pass
    menu:
        "В школе заставляли":
            jump ns_ed_1_01285
        "Дай вспомнить, как это делается":
            jump ns_ed_1_01315
label ns_ed_1_01285:
    pass
    $ ns_edition_flags['day1_basketball_response'] = 0
    ns_semyon "В школе заставляли."
    ns_semyon "С тех пор особого желания не возникало."
    "A2 усмехнулась."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Знакомо."
    "Она несколько раз ударила мячом об землю."
    ns_semyon "Тебя тоже заставляли?"
    $ ns_reveal_name('a2')
    ns_a2 "Не в баскетбол играть."
    "Она бросила мяч в кольцо."
    "Я посмотрел на неё, ожидая продолжения, но A2 уже направилась подбирать мяч."
    ns_semyon "А сейчас, получается, сама решила?"
    $ ns_reveal_name('a2')
    ns_a2 "Ну да."
    "Она вернулась на прежнее место."
    $ ns_reveal_name('a2')
    ns_a2 "Если бы не хотела, меня бы здесь не было."
    "Я присел на край скамейки возле площадки."
    ns_semyon "Разумный подход."
    $ ns_reveal_name('a2')
    ns_a2 "А ты чем заниматься собираешься?"
    ns_semyon "Пока ничего не решил."
    $ ns_reveal_name('a2')
    ns_a2 "Тогда не торопись."
    "Она снова прицелилась."
    $ ns_reveal_name('a2')
    ns_a2 "А то найдут тебе занятие, которое самому не понравится."
    "Я вспомнил многочисленные поручения Ольги Дмитриевны."
    "Кажется, мы с этой девушкой в чём-то сходимся."
    "Я ещё немного понаблюдал за тренировкой."
    "Из пяти следующих бросков A2 промахнулась лишь однажды."
    "Когда она пошла за мячом, я поднялся со скамейки."
    ns_semyon "Ладно, не буду мешать."
    "A2 поймала отскочивший от земли мяч и посмотрела на меня."
    $ ns_reveal_name('a2')
    ns_a2 "Да ты и не мешал."
    ns_semyon "Тогда до встречи."
    $ ns_reveal_name('a2')
    ns_a2 "Ага."
    "Я направился к выходу с площадки."
    jump ns_ed_1_01352
label ns_ed_1_01315:
    pass
    $ ns_edition_flags['day1_basketball_response'] = 1
    ns_semyon "Дай вспомнить, как это делается."
    "A2 посмотрела на мяч в своих руках и бросила его мне."
    "Я едва успел поймать."
    $ ns_reveal_name('a2')
    ns_a2 "Давай."
    "Я подошёл ближе к кольцу, несколько раз ударил мячом об землю и прицелился."
    "Бросок."
    "Мяч даже не долетел до кольца."
    "A2 проводила его взглядом."
    $ ns_reveal_name('a2')
    ns_a2 "Давно играл?"
    ns_semyon "Судя по результату, в прошлой жизни."
    "Она подобрала мяч и вернула его мне."
    $ ns_reveal_name('a2')
    ns_a2 "Ближе встань."
    "Я сделал два шага вперёд."
    $ ns_reveal_name('a2')
    ns_a2 "И не кидай только руками."
    ns_a2 "Ноги подключай."
    "Я немного согнул колени и снова прицелился."
    "На этот раз мяч ударился о щит и отскочил в сторону."
    ns_semyon "Прогресс."
    ns_semyon "Теперь хотя бы сооружение пострадало."
    "A2 фыркнула и отправилась за мячом."
    $ ns_reveal_name('a2')
    ns_a2 "Ещё раз."
    "Она вернула мне мяч."
    "Я повторил бросок, стараясь учесть её замечания."
    "Мяч ударился о край кольца, немного покружился и наконец провалился внутрь."
    ns_semyon "Опа!"
    "Я довольно посмотрел на A2."
    $ ns_reveal_name('a2')
    ns_a2 "Ну вот."
    ns_a2 "Можешь же."
    "Пожалуй, впервые за утро я увидел у неё подобие улыбки."
    "Я подобрал мяч и вернул его девушке."
    ns_semyon "Всё."
    ns_semyon "Завершаю спортивную карьеру на пике."
    $ ns_reveal_name('a2')
    ns_a2 "Одно попадание?"
    ns_semyon "Тем более."
    ns_semyon "Нужно уходить победителем."
    "Она тихо рассмеялась."
    $ ns_reveal_name('a2')
    ns_a2 "Ладно, спортсмен."
    ns_a2 "Если захочешь ещё покидать — приходи."
    ns_semyon "Договорились."
    "Я помахал ей рукой и направился к выходу."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    jump ns_ed_1_01352
    jump ns_ed_1_01352
