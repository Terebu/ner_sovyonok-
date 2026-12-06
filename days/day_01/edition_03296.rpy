# -*- coding: utf-8 -*-
label ns_ed_1_03296:
    pass
    $ save_name = "Сцена 4. Последняя песня"
    $ ns_d1_scene_name = "Сцена 4. Последняя песня"
    $ ns_v611_scene = "Сцена 4. Последняя песня"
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
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Пока Девола играла, на улице постепенно стемнело."
    "Где-то за деревьями загорелись первые лагерные фонари."
    "Попола закончила петь и посмотрела на небо."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола, кажется, мы немного засиделись."
    "Девола подняла голову."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Уже темнеет?"
    "Она посмотрела на часы."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    $ ns_reveal_name('devola')
    ns_devola "Да уж."
    ns_devola "Незаметно."
    "Я тоже взглянул на время."
    "Неплохо так сходил послушать одну песню."
    "Девола положила ладонь на струны, окончательно заглушив звук."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "На сегодня концерт окончен."
    "Она наклонилась и подняла лежавший возле скамейки чехол."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола придержала его, пока сестра убирала внутрь гитару."
    "Застегнув чехол, Девола перекинула ремень через плечо и поднялась."
    "Я тоже встал со скамейки."
    ns_semyon "Спасибо за вечер."
    ns_semyon "Мне действительно понравилось."
    "Попола посмотрела на меня."
    $ ns_reveal_name('popola')
    ns_popola "Мы рады, что ты пришёл."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Да."
    ns_devola "А то обычно только друг друга и слушаем."
    "Попола повернулась к сестре."
    $ ns_reveal_name('popola')
    ns_popola "Тебе уже надоело меня слушать?"
    $ ns_reveal_name('devola')
    ns_devola "Тебя?"
    ns_devola "Никогда."
    "Она свободной рукой обняла Пополу за плечи."
    $ ns_reveal_name('devola')
    ns_devola "Но дополнительная публика нам не помешает."
    "Попола улыбнулась и слегка подтолкнула сестру в бок."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Пойдём уже, артистка."
    "Мы покинули эстраду и направились к площади."
    hide ns_ed_frame
    $ ns_background('ext_houses_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "По дороге Девола ещё некоторое время негромко напевала мелодию последней песни."
    "Попола присоединилась к ней, и несколько десятков метров мы прошли практически под музыкальное сопровождение."
    "Возле развилки сёстры остановились."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Нам сюда."
    "Она указала на дорожку, ведущую между домиками."
    ns_semyon "Понятно."
    ns_semyon "А мне немного дальше."
    "Девола поправила ремень гитарного чехла."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Если ещё захочешь послушать, приходи."
    ns_devola "У нас репертуар сегодняшним вечером не ограничивается."
    ns_semyon "Тогда обязательно загляну."
    $ ns_reveal_name('popola')
    ns_popola "Спокойной ночи, Семён."
    ns_semyon "И вам спокойной ночи."
    "Девола помахала мне рукой, после чего они вместе направились к своему домику."
    "Я проводил сестёр взглядом и пошёл дальше."
    "Пожалуй, вечер оказался даже приятнее, чем я рассчитывал."
    jump ns_ed_1_03342
