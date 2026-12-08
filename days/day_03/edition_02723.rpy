# -*- coding: utf-8 -*-
label ns_ed_3_02723:
    pass
    $ save_name = "D3-03H — Счёт помнят все"
    $ ns_d1_scene_name = "D3-03H — Счёт помнят все"
    $ ns_v611_scene = "D3-03H"
    # Музыкальный акцент: Отдельная встреча с Пополой.
    play music "mods/Nier sovyonok/audio/ost/calm_waters.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["calm_waters"])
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
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я направился к спортивной площадке."
    "Вчера Попола хотела продолжить работу над точностью подач."
    "Интересно, удалось ли ей сегодня повторить то, что получилось во время тренировки?"
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Ещё издалека я услышал удары мяча и чей-то громкий смех."
    hide ns_ed_frame
    $ ns_background('ext_playground_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Когда подошёл к ограде, обнаружил возле волейбольной сетки 6O с блокнотом в руках."
    "Перед ней собрались несколько пионеров, которые никак не могли определиться, кто за кого будет играть."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Так!"
    ns_sixo "Если ты переходишь к Пополе, тогда кто-нибудь из её команды должен перейти на другую сторону."
    ns_edition_voice_2 "А почему обязательно я?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Потому что вас тогда на одного больше будет!"
    "Парень посмотрел на остальных и с явной неохотой направился к противоположной стороне площадки."
    "Попола тем временем стояла возле задней линии, перебрасывая мяч из одной руки в другую."
    "Заметив меня возле ограды, она подняла руку."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Семён!"
    ns_popola "Привет!"
    "Я подошёл ближе."
    ns_semyon "Привет."
    ns_semyon "Сегодня уже без индивидуальных тренировок?"
    "Она посмотрела на собравшихся игроков."
    $ ns_reveal_name('popola')
    ns_popola "До игры успела несколько раз подать."
    ns_popola "Вроде получается лучше, чем вчера."
    ns_semyon "Значит, мои услуги по наблюдению за падающими мячами больше не требуются?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Сегодня можешь попробовать сам поиграть."
    "Я посмотрел на сетку."
    "Вообще-то собирался просто посидеть на скамейке и посмотреть, как другие люди добровольно занимаются физическими упражнениями."
    "Услышав наше предложение, 6O повернулась ко мне."
    $ ns_reveal_name('sixo')
    ns_sixo "О!"
    ns_sixo "Семён, ты будешь участвовать?"
    ns_semyon "Если место найдётся."
    "6O тут же принялась пересчитывать игроков."
    $ ns_reveal_name('sixo')
    ns_sixo "Конечно найдётся!"
    ns_sixo "Сейчас только распределим всех поровну."
    "Она попросила ещё одного пионера, сидевшего на скамейке, присоединиться к игре."
    "Тот отложил полотенце и поднялся."
    $ ns_reveal_name('sixo')
    ns_sixo "Вот теперь хватает!"
    "Попола подбросила мяч и поймала его."
    $ ns_reveal_name('popola')
    ns_popola "Ну что, Семён?"
    ns_popola "За нас будешь играть или против?"
    "Я посмотрел на обе половины площадки."
    "Вчера мне было достаточно просто стоять возле задней линии и следить за тем, куда падает мяч."
    "Сегодня же позволять ему падать было совершенно нежелательно."
    "Ладно."
    "В крайнем случае хотя бы развеселю окружающих."
label ns_ed_3_02760:
    pass
    menu:
        "На одной стороне":
            jump ns_ed_3_02763
        "По другую сторону сетки":
            jump ns_ed_3_02814
    jump ns_ed_3_02763
