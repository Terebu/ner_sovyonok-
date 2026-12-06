# -*- coding: utf-8 -*-
label ns_ed_1_02178:
    pass
    $ save_name = "Сцена 2. Старые привычки"
    $ ns_d1_scene_name = "Сцена 2. Старые привычки"
    $ ns_v611_scene = "Сцена 2. Старые привычки"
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
    "Продолжая обедать, я поглядывал на соседние столики."
    "Неподалёку сидели Девола с Пополой, а чуть дальше я заметил 6O, которая что-то оживлённо рассказывала 21O."
    "2B обратила внимание на то, что я рассматриваю зал."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Ищешь кого-то?"
    "Я повернулся к ней."
    ns_semyon "Нет."
    ns_semyon "Просто пока непривычно."
    $ ns_reveal_name('twob')
    ns_twob "Что именно?"
    ns_semyon "Лагерь тот же, столовая та же, даже меню практически не изменилось."
    ns_semyon "А люди совсем другие."
    "2B положила вилку."
    $ ns_reveal_name('twob')
    ns_twob "Ты уже бывал здесь?"
    "Я кивнул."
    ns_semyon "Да."
    ns_semyon "Поэтому по привычке всё время ищу знакомые лица."
    $ ns_reveal_name('twob')
    ns_twob "Тебе их не хватает?"
    "Я не сразу нашёл, что ответить."
    "Всё-таки за столько смен я успел достаточно хорошо узнать прежних обитателей лагеря."
    "Даже несмотря на то, что ни с кем из них у меня ничего особенного не получилось."
label ns_ed_1_02195:
    pass
    menu:
        "Скорее, дело в привычке":
            jump ns_ed_1_02198
        "Иногда хочется встретить знакомого":
            jump ns_ed_1_02216
label ns_ed_1_02198:
    pass
    $ ns_edition_flags['day1_old_habits'] = 0
    ns_semyon "Скорее, дело в привычке."
    ns_semyon "Когда долго находишься в одном месте, начинаешь примерно знать, чего ожидать."
    "2B посмотрела на меня."
    $ ns_reveal_name('twob')
    ns_twob "Предсказуемость упрощает жизнь."
    ns_semyon "Вот именно."
    ns_semyon "Хотя иногда настолько упрощает, что становится скучно."
    "Она ненадолго задумалась."
    $ ns_reveal_name('twob')
    ns_twob "В таком случае изменения не обязательно являются чем-то плохим."
    "Я посмотрел на сидящего рядом 9S."
    "Тот пытался выловить ложкой кусочек яблока из стакана."
    ns_semyon "Ну, пока жаловаться не на что."
    "Заметив мой взгляд, 9S поднял голову."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Что?"
    ns_semyon "Ничего."
    ns_semyon "Продолжай исследование компота."
    "9S вернулся к своему компоту."
    "На этот раз я совершенно отчётливо увидел улыбку 2B."
    "Правда, продолжалось это недолго."
    "Она снова взяла вилку и вернулась к обеду."
    jump ns_ed_1_02238
label ns_ed_1_02216:
    pass
    $ ns_edition_flags['day1_old_habits'] = 1
    ns_semyon "Иногда хочется встретить знакомого."
    ns_semyon "Всё-таки проще разговаривать с человеком, которого уже знаешь."
    "2B кивнула."
    $ ns_reveal_name('twob')
    ns_twob "Понимаю."
    "Я удивился её ответу."
    ns_semyon "У тебя тоже так бывает?"
    "Она посмотрела на 9S, который в этот момент допивал компот."
    $ ns_reveal_name('twob')
    ns_twob "Когда работаешь с человеком достаточно долго, знаешь, чего от него ожидать."
    ns_semyon "А если не работаешь, а просто общаешься?"
    "2B снова посмотрела на меня."
    $ ns_reveal_name('twob')
    ns_twob "Полагаю, принцип тот же."
    "9S поставил стакан на стол."
    $ ns_reveal_name('nines')
    ns_nines "Но ведь с новыми людьми тоже интересно знакомиться!"
    $ ns_reveal_name('twob')
    ns_twob "Я этого не отрицала."
    $ ns_reveal_name('nines')
    ns_nines "Ну вот."
    ns_nines "Если бы Семёна к кому-нибудь другому поселили, мы бы сегодня приёмник вместе не слушали."
    ns_semyon "А ты бы тогда не делился со мной своим компотом."
    "9S удивлённо взглянул на стакан."
    $ ns_reveal_name('nines')
    ns_nines "Я с тобой не делился."
    ns_semyon "Вот видишь."
    ns_semyon "Ещё есть над чем работать."
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "2B покачала головой и продолжила есть."
    "Пожалуй, с ними обоими довольно интересно разговаривать."
    "Особенно когда один дополняет другого."
    jump ns_ed_1_02238
label ns_ed_1_02238:
    pass
    "Закончив обед, я отодвинул пустую тарелку и допил компот."
    "9S тем временем посмотрел на часы."
    $ ns_reveal_name('nines')
    ns_nines "Семён, ты после обеда в домик?"
    ns_semyon "Пока не знаю."
    ns_semyon "Хотелось бы ещё немного прогуляться."
    $ ns_reveal_name('nines')
    ns_nines "А я, наверное, вернусь."
    ns_nines "Хочу немного почитать записи, которые делал в клубе."
    "Он посмотрел на мой поднос."
    $ ns_reveal_name('nines')
    ns_nines "Ты закончил?"
    ns_semyon "Да."
    "Мы поднялись из-за стола и забрали посуду."
    "2B, заметив, что мы собираемся уходить, допила свой компот и тоже встала."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Отнеся подносы, мы втроём направились к выходу."
    jump ns_ed_1_02252
