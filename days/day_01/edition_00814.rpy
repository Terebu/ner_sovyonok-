# -*- coding: utf-8 -*-
label ns_ed_1_00814:
    pass
    $ save_name = "Сцена 2. Правила совместного проживания"
    $ ns_d1_scene_name = "Сцена 2. Правила совместного проживания"
    $ ns_v611_scene = "Сцена 2. Правила совместного проживания"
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
    # Ремарка сценария: Объединение веток.
    "Я убрал сумку под кровать и сел на её край."
    "9S закончил собирать инструменты и освободил половину письменного стола."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Кстати, если захочешь что-нибудь почитать или написать, пользуйся столом."
    ns_nines "Он общий."
    ns_semyon "Хорошо."
    ns_semyon "А какие-нибудь особые правила проживания у тебя имеются?"
    "9S задумался."
    $ ns_reveal_name('nines')
    ns_nines "Особые правила?"
    ns_semyon "Ну, во сколько ложиться, когда вставать, куда носки складывать…"
    "Он посмотрел на меня с некоторым удивлением."
    $ ns_reveal_name('nines')
    ns_nines "А зачем мне решать, куда ты будешь складывать свои носки?"
    ns_semyon "Отличный ответ."
    ns_semyon "Мне нравится."
    "9S улыбнулся и прислонился к краю стола."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Главное, чтобы мы друг другу не мешали."
    ns_nines "Остальное, думаю, по ходу решим."
    "Я довольно откинулся назад, опираясь руками на кровать."
    "Никакой Ольги Дмитриевны."
    "Никаких замечаний по поводу незаправленной постели."
    "Может, эта смена окажется не такой уж плохой."
    "9S посмотрел на мой пионерский галстук."
    $ ns_reveal_name('nines')
    ns_nines "А ты уже раньше был в пионерских лагерях?"
    ns_semyon "Был."
    ns_semyon "И не один раз."
    $ ns_reveal_name('nines')
    ns_nines "Правда?"
    ns_nines "А чем вы там занимались?"
    ns_semyon "Да примерно тем же, чем и здесь."
    ns_semyon "Зарядка, кружки, уборка территории."
    ns_semyon "Иногда дискотеки устраивали."
    $ ns_reveal_name('nines')
    ns_nines "Дискотеки?"
    "Он немного оживился."
    $ ns_reveal_name('nines')
    ns_nines "А ты умеешь танцевать?"
    "Я представил себя посреди танцплощадки и покачал головой."
    ns_semyon "Если мои движения можно считать танцем."
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Тогда нас двое."
    "На несколько секунд в домике повисла тишина."
    "С ним оказалось гораздо проще разговаривать, чем с 2B. Да и вопросы он задавал не потому, что ему поручили что-то выяснить."
    "Ему, похоже, действительно было интересно."
    play sound "sound/sfx/click_3.ogg" noloop volume 0.250000
    "Со стороны площади донёсся знакомый сигнал."
    "9S повернул голову к окну."
    $ ns_reveal_name('nines')
    ns_nines "О, уже завтрак!"
    "Он посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Пойдём вместе?"
    ns_nines "Заодно познакомлю тебя с остальными."
    "Я поднялся с кровати и поправил галстук."
    ns_semyon "А почему бы и нет?"
    ns_semyon "Есть уже прилично хочется."
    "9S подошёл к двери, но, взявшись за ручку, остановился."
    $ ns_reveal_name('nines')
    ns_nines "Ключ тебе командующая выдала?"
    "Я достал его из кармана и показал соседу."
    ns_semyon "Вот."
    $ ns_reveal_name('nines')
    ns_nines "Отлично."
    ns_nines "Тогда не придётся искать друг друга по всему лагерю."
    "Он открыл дверь и вышел на крыльцо."
    "Я последовал за ним."
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "9S дождался, пока я выйду, и закрыл дверь на собственный ключ."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну что, готов знакомиться с нашим отрядом?"
    ns_semyon "А много вас?"
    $ ns_reveal_name('nines')
    ns_nines "Не очень."
    ns_nines "Думаю, за завтраком почти всех увидишь."
    "Он убрал ключ в карман, и мы направились в сторону столовой."
    "2B, 9S, командующая Белая…"
    "Интересно, какие ещё имена меня сегодня ожидают?"
    jump ns_ed_1_00871
