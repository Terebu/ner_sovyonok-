# -*- coding: utf-8 -*-
label ns_ed_3_04678:
    pass
    $ save_name = "D3-06B — До ствола справа"
    $ ns_d1_scene_name = "D3-06B — До ствола справа"
    $ ns_v611_scene = "D3-06B"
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
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(.4), always=True)
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    jump ns_ed_3_04682
