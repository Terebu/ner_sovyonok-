# -*- coding: utf-8 -*-
label ns_ed_1_01619:
    pass
    $ save_name = "Глава 8. До обеда ещё далеко"
    $ ns_d1_scene_name = "Глава 8. До обеда ещё далеко"
    $ ns_v611_scene = "Глава 8. До обеда ещё далеко"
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
    $ ns_play_music('so_good_to_be_careless', fadein=1.5, loop=True)
    # Ремарка сценария: Первый день.
    # Ремарка сценария: Позднее утро.
    # Ремарка сценария: Общая ветка.
    jump ns_ed_1_01621
