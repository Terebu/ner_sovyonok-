# -*- coding: utf-8 -*-
label ns_ed_1_01126:
    pass
    $ save_name = "Сцена 3. Планы на утро"
    $ ns_d1_scene_name = "Сцена 3. Планы на утро"
    $ ns_v611_scene = "Сцена 3. Планы на утро"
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
    "Я допивал чай, когда Попола взглянула на часы."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола, нам пора."
    ns_popola "Хотелось бы закончить со шкафами до того, как кто-нибудь придёт."
    "Девола отодвинула стул и подняла поднос."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Ладно, пошли."
    "Попола собрала свою посуду и повернулась к нам."
    $ ns_reveal_name('popola')
    ns_popola "Всем хорошего дня."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "И вам!"
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Осваивайся, новенький."
    ns_semyon "Постараюсь."
    "Обе сестры отнесли посуду и направились к выходу."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил их взглядом."
    ns_semyon "Они всегда вместе?"
    "6O посмотрела на закрывшуюся за сёстрами дверь."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Почти всегда."
    ns_sixo "Очень редко можно встретить одну без другой."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну, они же сёстры."
    $ ns_reveal_name('sixo')
    ns_sixo "Да не все сёстры настолько дружные!"
    $ ns_reveal_name('nines')
    ns_nines "Тоже верно."
    "6O закончила свой завтрак и принялась собирать посуду."
    $ ns_reveal_name('sixo')
    ns_sixo "Я, наверное, вернусь к цветам."
    ns_sixo "Пока солнце не слишком сильно греет, нужно ещё немного поработать."
    $ ns_reveal_name('nines')
    ns_nines "А мне надо в домик за приёмником."
    ns_nines "Потом в клуб."
    "Он повернулся ко мне."
    $ ns_reveal_name('nines')
    ns_nines "Семён, ты что делать собираешься?"
    "Я посмотрел в окно."
    "За столовой виднелась знакомая дорожка."
    "В прошлых сменах к этому времени Ольга Дмитриевна уже наверняка нашла бы мне какое-нибудь поручение."
    "Сегодня же никто пока не требовал от меня ни обходного листа, ни срочной общественно полезной деятельности."
    "Свободное утро."
    "Даже как-то непривычно."
    "Прежде чем я успел ответить, к нашему столу подошла 2B."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "9S, командующая просила проверить громкоговоритель на площади."
    ns_twob "Во время утреннего объявления пропадал звук."
    "9S перестал собирать посуду и посмотрел на неё."
    $ ns_reveal_name('nines')
    ns_nines "Совсем пропадал или периодически?"
    $ ns_reveal_name('twob')
    ns_twob "Периодически."
    ns_twob "Особенно когда увеличивали громкость."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Возьму инструменты и посмотрю."
    "2B кивнула."
    "Затем она обратилась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Семён, ты разместился?"
    ns_semyon "Да."
    ns_semyon "Вещи разобрал, с соседом познакомился."
    $ ns_reveal_name('twob')
    ns_twob "Проблемы возникли?"
    "9S повернулся ко мне с улыбкой."
    $ ns_reveal_name('nines')
    ns_nines "Ну что, возникли?"
    ns_semyon "Пока терпимо."
    $ ns_reveal_name('nines')
    ns_nines "Вот спасибо!"
    "2B посмотрела на нас обоих."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Если что-нибудь потребуется, сообщи командующей или мне."
    ns_semyon "Договорились."
    "Закончив разговор, она направилась к выходу."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    "9S поднял свой поднос."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну вот."
    ns_nines "Планов на утро прибавилось."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Только не забудь про приёмник!"
    $ ns_reveal_name('nines')
    ns_nines "Не забуду."
    "Я допил чай и поднялся вместе с ними."
    "Мы отнесли посуду и вышли из столовой."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "6O остановилась на верхней ступеньке."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Ладно, ребята, увидимся позже!"
    ns_semyon "До встречи."
    "Она спустилась с крыльца и направилась в сторону площади."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "9S поправил галстук и посмотрел на меня."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну что, идём?"
    "Я задумался."
    "Гулять по знакомому лагерю без какой-либо цели особого смысла не было."
    "Хотя знакомым теперь оставался только сам лагерь."
    "А вот его обитателей мне ещё предстояло узнать."
    jump ns_ed_1_01202
