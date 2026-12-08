# -*- coding: utf-8 -*-
label ns_ed_3_02694:
    pass
    $ save_name = "D3-03G-2 — До вечернего выступления"
    $ ns_d1_scene_name = "D3-03G-2 — До вечернего выступления"
    $ ns_v611_scene = "D3-03G-2"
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
    $ ns_edition_flags['day3_devola_listen'] = 1
    "Я поднялся со скамейки и потянулся."
    ns_semyon "Ну, тогда не буду мешать."
    ns_semyon "Удачной репетиции."
    "Девола подняла голову."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Уже уходишь?"
    ns_semyon "Да."
    ns_semyon "Думаю, ещё по лагерю прогуляться."
    ns_semyon "А вечером послушаю, что у тебя получилось."
    show ns_ed_cg ed3_d3cg_08_devola_rehearsal as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она улыбнулась."
    $ ns_reveal_name('devola')
    ns_devola "Хорошо."
    ns_devola "Спасибо, что помог с тем местом, где Попола обычно вступает."
    ns_semyon "Не за что."
    ns_semyon "Правда, музыкальный критик из меня весьма своеобразный."
    "Девола посмотрела на подчёркнутое слово в тексте."
    $ ns_reveal_name('devola')
    ns_devola "Это я уже заметила."
    "Я рассмеялся."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Девушка переложила лист с карандашом на раскрытый гитарный чехол, расположив их так, чтобы текст оставался перед глазами."
    "Саму гитару она оставила на коленях."
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "Ещё пару раз сыграю и уберу всё в медпункт до вечера."
    ns_semyon "Тогда увидимся на эстраде."
    $ ns_reveal_name('devola')
    ns_devola "Увидимся!"
    "Я спустился с крыльца."
    "Не успел пройти и нескольких шагов, как за спиной снова послышались гитарные аккорды."
    "Обернувшись, я увидел, что Девола уже вернулась к началу песни."
    "Она внимательно смотрела на текст, время от времени переводя взгляд на гриф гитары."
    "Я ненадолго задержался."
    "Прозвучало вступление, следом за ним послышался её голос."
    "На этот раз девушка даже не взглянула в мою сторону."
    "Не став больше её отвлекать, я направился по дорожке."
    "С каждым шагом гитара звучала всё тише, пока её окончательно не заглушили шелест деревьев и голоса проходивших по аллее пионеров."
    "..."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    stop music fadeout 2
    "До вечернего мероприятия ещё оставалось время."
    "Интересно будет услышать, как прозвучит эта песня перед зрителями."
    "Вчера на концерте Девола выступала вместе с сестрой, а сегодня собиралась впервые исполнить самостоятельно то, над чем столько работала."
    "Надеюсь, у неё всё получится."
    "Да и хотелось бы посмотреть, сумеет ли она спеть ту самую строчку с серьёзным лицом."
    "Впрочем, учитывая обстоятельства, мне тоже стоило над этим поработать."
    jump ns_ed_3_03008
    jump ns_ed_3_02723
