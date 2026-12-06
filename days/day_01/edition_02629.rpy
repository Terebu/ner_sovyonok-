# -*- coding: utf-8 -*-
label ns_ed_1_02629:
    pass
    $ save_name = "Сцена 3. Полдник"
    $ ns_d1_scene_name = "Сцена 3. Полдник"
    $ ns_v611_scene = "Сцена 3. Полдник"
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
    "Оставив инструменты и вымыв руки у ближайших умывальников, мы добрались до столовой."
    "Большинство пионеров уже находились внутри."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Надеюсь, сегодня булочки!"
    ns_semyon "А вчера что было?"
    $ ns_reveal_name('sixo')
    ns_sixo "Печенье."
    ns_sixo "Тоже вкусное, но булочки мне больше нравятся."
    "Она поднялась по ступенькам и открыла дверь."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "На раздаче действительно выдавали булочки и молоко."
    "Увидев это, 6O довольно повернулась ко мне."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Повезло!"
    ns_semyon "Поздравляю."
    ns_semyon "День окончательно удался."
    "Получив свои порции, мы заняли свободный столик возле окна."
    "6O отломила небольшой кусочек булочки и попробовала."
    $ ns_reveal_name('sixo')
    ns_sixo "М-м!"
    ns_sixo "Ещё тёплая!"
    "Я посмотрел на свою порцию."
    "Булочка как булочка."
    "Хотя, откусив кусочек, вынужден был признать, что свежая выпечка здесь действительно неплохая."
    "Девушка тем временем заглянула в свою булочку."
    $ ns_reveal_name('sixo')
    ns_sixo "А внутри ещё и повидло!"
    ns_semyon "Ты их раньше никогда не ела?"
    $ ns_reveal_name('sixo')
    ns_sixo "Именно такие — нет."
    "Она немного повернула булочку, чтобы начинка не вытекала наружу."
    $ ns_reveal_name('sixo')
    ns_sixo "А у тебя дома часто такое готовят?"
    "Я представил свою кухню и духовку, которой пользовался примерно раз в полгода."
    ns_semyon "Дома у меня подобное преимущественно покупают."
    $ ns_reveal_name('sixo')
    ns_sixo "А сам готовить умеешь?"
    ns_semyon "Если не слишком сложное."
    ns_semyon "Яичницу, макароны."
    ns_semyon "Иногда даже получается что-нибудь съедобное."
    "6O улыбнулась."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "А выпечку пробовал делать?"
    ns_semyon "Нет."
    ns_semyon "С ней у меня отношения исключительно потребительские."
    "Она посмотрела на оставшуюся половину булочки."
    $ ns_reveal_name('sixo')
    ns_sixo "Я бы хотела попробовать."
    ns_sixo "Интересно ведь, как из обычной муки получается что-то настолько вкусное."
    ns_semyon "Если решишься, позови."
    ns_semyon "Дегустатор из меня гораздо лучше, чем повар."
    $ ns_reveal_name('sixo')
    ns_sixo "Договорились!"
    "Я допил молоко и поставил стакан на стол."
    "Вот так ненавязчиво можно обеспечить себе дополнительное питание до конца смены."
    "Закончив полдник, 6O собрала оставшиеся крошки на тарелку."
    $ ns_reveal_name('sixo')
    ns_sixo "Ну что, теперь в библиотеку?"
    ns_semyon "Пойдём, пока ты себе ещё какое-нибудь занятие не нашла."
    "Девушка рассмеялась и поднялась из-за стола."
    "Отнеся посуду, мы вышли из столовой и направились к библиотеке."
    jump ns_ed_1_02672
