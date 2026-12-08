# -*- coding: utf-8 -*-
label ns_ed_1_00814:
    pass
    $ save_name = "Сцена 2. Правила совместного проживания"
    $ ns_d1_scene_name = "Сцена 2. Правила совместного проживания"
    $ ns_v611_scene = "Сцена 2. Правила совместного проживания"
    # Музыкальный акцент: Практический разговор о совместном проживании — без непрерывной подложки.
    stop music fadeout 2.0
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
    "Разобранный радиоприёмник он отодвинул к стене, а коробку с отвёртками поставил под стол."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Кстати, если захочешь что-нибудь почитать или написать, пользуйся столом."
    ns_nines "Он общий."
    ns_semyon "Хорошо."
    ns_semyon "А какие-нибудь особые правила проживания у тебя имеются?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S задумался."
    $ ns_reveal_name('nines')
    ns_nines "Особые правила?"
    ns_semyon "Ну, во сколько ложиться, когда вставать, куда носки складывать…"
    "Он посмотрел на меня с некоторым удивлением."
    $ ns_reveal_name('nines')
    ns_nines "А зачем мне решать, куда ты будешь складывать свои носки?"
    ns_semyon "Отличный ответ."
    ns_semyon "Мне нравится."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S улыбнулся и прислонился к краю стола."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Главное, чтобы мы друг другу не мешали."
    ns_nines "Остальное, думаю, по ходу решим."
    "Я довольно откинулся назад, опираясь руками на кровать."
    "Никакой Ольги Дмитриевны."
    "Никаких замечаний по поводу незаправленной постели."
    "Никаких проверок порядка в тумбочке и вопросов о том, почему я вернулся в домик на пять минут позже положенного."
    "Может, эта смена окажется не такой уж плохой."
    "Хотя, конечно, делать выводы после знакомства с одним человеком было бы преждевременно."
    "9S посмотрел на мой пионерский галстук."
    $ ns_reveal_name('nines')
    ns_nines "А ты уже раньше был в пионерских лагерях?"
    ns_semyon "Был."
    ns_semyon "И не один раз."
    $ ns_reveal_name('nines')
    ns_nines "Правда?"
    ns_nines "А чем вы там занимались?"
    "В его голосе не было ничего похожего на формальный интерес."
    "Он просто хотел узнать, как проходило моё пребывание в других лагерях."
    ns_semyon "Да примерно тем же, чем и здесь."
    ns_semyon "Зарядка, кружки, уборка территории."
    ns_semyon "Иногда дискотеки устраивали."
    $ ns_reveal_name('nines')
    ns_nines "Дискотеки?"
    "Он немного оживился."
    $ ns_reveal_name('nines')
    ns_nines "А ты умеешь танцевать?"
    "Я представил себя посреди танцплощадки, окружённого пионерами, и невольно покачал головой."
    ns_semyon "Если мои движения можно считать танцем."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Тогда нас двое."
    ns_semyon "Значит, хотя бы в этом мы уже нашли общий язык."
    ns_nines "Получается, так!"
    "Он снова улыбнулся."
    "На несколько секунд в домике повисла тишина."
    "Я посмотрел на своего нового соседа."
    "С ним оказалось гораздо проще разговаривать, чем с 2B. Та, казалось, воспринимала каждую встречу как небольшое служебное задание."
    "9S же просто общался со мной."
    "Не пытался выяснить что-нибудь по поручению командующей, не проверял, насколько хорошо я усвоил правила."
    "Ему действительно было интересно."
    "И это располагало."
    "Я провёл ладонью по краю кровати, устраиваясь поудобнее."
    "Вроде бы обычный разговор, ничего особенного."
    "Но после всех сегодняшних знакомств именно такой простой разговор оказался приятнее всего."
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.02
    "Внезапно со стороны площади донёсся протяжный звук горна."
    "Я невольно повернул голову к окну."
    "Знакомая мелодия, возвещавшая о начале очередного лагерного мероприятия."
    "На этот раз, к счастью, не зарядки."
    "9S тоже посмотрел в сторону окна."
    $ ns_reveal_name('nines')
    ns_nines "О, уже завтрак!"
    "Он оттолкнулся от стола и повернулся ко мне."
    $ ns_reveal_name('nines')
    ns_nines "Пойдём вместе?"
    ns_nines "Заодно познакомлю тебя с остальными."
    "Я поднялся с кровати и поправил галстук."
    ns_semyon "А почему бы и нет?"
    ns_semyon "Есть уже прилично хочется."
    ns_nines "Тогда пошли."
    "Он направился к двери, но, взявшись за ручку, вдруг остановился."
    $ ns_reveal_name('nines')
    ns_nines "Ключ тебе командующая выдала?"
    "Я полез в карман и достал ключ с биркой."
    ns_semyon "Вот."
    $ ns_reveal_name('nines')
    ns_nines "Отлично."
    ns_nines "Тогда не придётся искать друг друга по всему лагерю."
    "Он открыл дверь и вышел на крыльцо."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я последовал за ним, придерживая створку, чтобы она не захлопнулась раньше времени."
    "Снаружи солнце уже успело прогреть дорожку между домиками."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "9S дождался, пока я выйду, после чего достал собственный ключ и запер дверь."
    "Проверил замок, убрал ключ обратно в карман и повернулся ко мне."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну что, готов знакомиться с нашим отрядом?"
    ns_semyon "А много вас?"
    $ ns_reveal_name('nines')
    ns_nines "Не очень."
    ns_nines "Думаю, за завтраком почти всех увидишь."
    "Он направился по дорожке, и я пошёл следом."
    "2B, 9S, командующая Белая…"
    "Интересно, какие ещё имена меня сегодня ожидают?"
    jump ns_ed_1_00871
