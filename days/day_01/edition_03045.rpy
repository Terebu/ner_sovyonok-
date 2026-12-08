# -*- coding: utf-8 -*-
label ns_ed_1_03045:
    pass
    $ save_name = "Глава 11. Последние часы первого дня"
    $ ns_d1_scene_name = "Глава 11. Последние часы первого дня"
    $ ns_v611_scene = "Глава 11. Последние часы первого дня"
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
    # Ремарка сценария: Первый день.
    # Ремарка сценария: Вечер.
    # Ремарка сценария: Общая ветка.
    jump ns_ed_1_03047
