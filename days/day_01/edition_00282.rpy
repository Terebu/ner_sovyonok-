# -*- coding: utf-8 -*-
label ns_ed_1_00282:
    pass
    $ save_name = "Глава 3. Снова первый день"
    $ ns_d1_scene_name = "Глава 3. Снова первый день"
    $ ns_v611_scene = "Глава 3. Снова первый день"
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
    call ns_day_intro(1, "Снова первый день")
    window auto
    $ ns_v33_day = 1
    show screen ns_v33_clock
    $ ns_play_music('my_daily_life', fadein=1.5, loop=True)
    jump ns_ed_1_00283
