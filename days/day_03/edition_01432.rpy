# -*- coding: utf-8 -*-
label ns_ed_3_01432:
    pass
    $ save_name = "D3-03C-1 — Лишние слова"
    $ ns_d1_scene_name = "D3-03C-1 — Лишние слова"
    $ ns_v611_scene = "D3-03C-1"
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
    $ ns_edition_flags['day3_a2_response'] = 0
    ns_semyon "Да ладно тебе."
    ns_semyon "Неужели настолько страшно признаться, что тебе иногда хочется человеческой компании?"
    "A2 посмотрела на меня."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Я вроде сказала, чтобы ты прекратил."
    ns_semyon "Да я же шучу."
    "Она отвернулась."
    $ ns_reveal_name('a2')
    ns_a2 "А мне не смешно."
    "Я уже приготовил очередной ответ, но, посмотрев на неё, решил всё-таки промолчать."
    "A2 доела яблоко и поднялась со скамейки."
    "Посидев ещё несколько секунд, я тоже поднялся."
    ns_semyon "Слушай, извини."
    ns_semyon "Действительно лишнее сказал."
    "Она подобрала сумку."
    $ ns_reveal_name('a2')
    ns_a2 "Ладно."
    show ns_ed_cg ed3_d3cg_04_a2_sour_apple as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я ожидал, что сейчас она снова пошутит или хотя бы улыбнётся."
    "Однако девушка лишь поправила ремень сумки."
    ns_semyon "Ты куда сейчас?"
    $ ns_reveal_name('a2')
    ns_a2 "Пройдусь."
    ns_semyon "Вместе?"
    "Она посмотрела в сторону аллеи."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Нет."
    ns_a2 "Сейчас одна хочу."
    "Я помолчал."
    ns_semyon "Хорошо."
    "A2 направилась к урне возле мастерской и выбросила огрызок."
    "Я последовал за ней, поскольку своё яблоко тоже уже доел."
    "Когда подошёл, девушка отступила, освобождая мне место."
    $ ns_reveal_name('a2')
    ns_a2 "Увидимся вечером."
    ns_semyon "До вечера."
    "Она направилась по дорожке в сторону спортивной площадки."
    "Я выбросил огрызок и остался возле мастерской."
    "Ну и кто меня за язык тянул?"
    "Она же прямо попросила остановиться."
    "Я проводил A2 взглядом, но догонять не стал."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "От мастерской я направился по основной аллее."
    "Добравшись до развилки, остановился и посмотрел в сторону эстрады."
    "Надеюсь, вечером мы ещё сможем нормально поговорить."
    "Но специально искать A2 и снова начинать этот разговор я не собирался."
    jump ns_ed_3_03008
    jump ns_ed_3_01470
