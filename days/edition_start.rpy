# -*- coding: utf-8 -*-
label ns_edition_start:
    $ ns_edition_flags = {}
    $ ns_edition_route = 0
    $ ns_v611_first_bg = False
    $ ns_background("ext_square_sunset")
    $ ns_play_ambience("ambience_camp_center_evening")
    # Вечернее прощание: первый музыкальный эпизод Purrple Cat до личного разговора.
    play music "mods/Nier sovyonok/audio/ost/goodbye_i_hope_we_meet_again.ogg" loop fadeout 1.5 fadein 3.0 volume (ns_v611_music_gains["goodbye_i_hope_we_meet_again"] * .70)
    window auto
    jump ns_ed_1_00018
