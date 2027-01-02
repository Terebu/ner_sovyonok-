# -*- coding: utf-8 -*-
label ns_lit_d5_taga:
    $ save_name = "D5-TAGA · Два дня до конца смены"
    $ ns_v611_scene = "D5-TAGA"
    $ ns_d1_scene_name = "Два дня до конца смены"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_d1_twob
    hide ns_d1_nines
    hide ns_d1_a2
    hide ns_d1_sixo
    hide ns_d1_twentyone
    hide ns_d1_white
    hide ns_d1_devola
    hide ns_d1_popola
    # DOCX 36148: MUSIC afterword | fadein 3
    $ ns_play_music('afterword', loop=True, restart=False, fadein=2.0)
    # DOCX 36148: BG int_house_of_un_night | fade
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_house_of_un_night', 'int_house_of_un_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_house_of_un_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_house_of_un_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    if ns_edition_flags.get('v6_d5_ending', '') == "b2_rom":
        # DOCX 36148: Воспоминание Семёна о ночи перед встречей на рассвете.
        # DOCX 3.0: абзац 36149
        "Ещё до того, как мы встретились у фонаря, мне всё казалось, что за окном кто-то ходит."
    # DOCX 36150: AMB ambience_int_cabin_night
    $ ns_play_ambience('ambience_int_cabin_night')
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) != "n9":
        # DOCX 3.0: абзац 36151
        "В темноте я нащупал книгу на тумбочке, достал билет."
        # DOCX 3.0: абзац 36151
        "На площади едва успел поймать его на лету; тогда больше волновало, влезет ли сумка в багажник."
        # DOCX 3.0: абзац 36151
        "«Главное не потерять билет»."
        # DOCX 3.0: абзац 36151
        "В архиве под этой фразой значилась чужая фамилия, а моя рука помнила ту же петлю у буквы «д»."
        # DOCX 3.0: абзац 36151
        "Я задвинул билет между страницами и вернул книгу на тумбочку."
        # DOCX 3.0: абзац 36151
        "Справа на миг вспыхнула стена: на экране прибора Девятки мелькнула строка и погасла прежде, чем я успел её разобрать."
        # DOCX 3.0: абзац 36151
        "За окном глухо шумели сосны."
        # DOCX 3.0: абзац 36151
        "Я ещё с минуту ждал, что экран загорится снова."
    jump ns_lit_d5_tagb
