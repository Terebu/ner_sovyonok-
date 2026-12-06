# -*- coding: utf-8 -*-
label ns_ed_1_03033:
    pass
    $ save_name = "Сцена 7. Перед ужином"
    $ ns_d1_scene_name = "Сцена 7. Перед ужином"
    $ ns_v611_scene = "Сцена 7. Перед ужином"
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
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Когда я добрался до столовой, солнце уже заметно опустилось."
    "Возле крыльца постепенно собирались пионеры, хотя сигнал к ужину ещё не прозвучал."
    "Я поднялся по ступенькам и, прислонившись к перилам, посмотрел на дорожку."
    "Судя по всему, сегодня я пришёл немного раньше большинства остальных."
    "Из открытого окна столовой потянуло запахом свежего хлеба."
    "Желудок тут же напомнил о своём существовании."
    ns_semyon "Ну да."
    ns_semyon "Самое время."
    "Я посмотрел на часы."
    "Посмотрим, в чьей компании сегодня поужинаем."
    jump ns_ed_1_03045
