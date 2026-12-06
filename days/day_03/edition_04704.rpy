# -*- coding: utf-8 -*-
label ns_ed_3_04704:
    pass
    $ save_name = "Вариант 2 — Не задерживаться, закрыть сейчас"
    $ ns_d1_scene_name = "Вариант 2 — Не задерживаться, закрыть сейчас"
    $ ns_v611_scene = "Вариант 2 — Не задерживаться, закрыть сейчас"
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
    $ ns_edition_flags['day3_save_record'] = 1
    "Я посмотрел на своё имя, которое по-прежнему оставалось на панели."
    "Как бы сильно мне ни хотелось узнать, почему оно здесь появилось, оставаться в этом месте ещё дольше я не собирался."
    ns_semyon "Нет, Девятка."
    ns_semyon "Давай возвращаться."
    "9S убрал руку от панели."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_semyon "У тебя хоть что-нибудь осталось из того, что ты здесь смотрел?"
    $ ns_reveal_name('nines')
    ns_nines "Только несколько коротких запросов, которые я успел зафиксировать раньше."
    ns_nines "Саму запись о тебе мы не сохранили."
    "Я ещё раз взглянул на светящиеся буквы."
    ns_semyon "Ладно."
    ns_semyon "Переживу."
    "9S убрал прибор в карман и повернулся к внутренней части шкафа."
    $ ns_reveal_name('nines')
    ns_nines "Тогда отключаю."
    jump ns_ed_3_04716
