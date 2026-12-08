# -*- coding: utf-8 -*-
label ns_ed_1_02096:
    pass
    $ save_name = "Глава 9. Время вне расписания"
    $ ns_d1_scene_name = "Глава 9. Время вне расписания"
    $ ns_v611_scene = "Глава 9. Время вне расписания"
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
    $ ns_play_music('reflection_on_water', fadein=1.5, loop=True)
    # Ремарка сценария: Первый день.
    # Ремарка сценария: Обед.
    # Ремарка сценария: Общая ветка.
    jump ns_ed_1_02098
