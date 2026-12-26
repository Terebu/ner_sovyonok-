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
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX служебная ремарка, абзац 12980: Локация: спортивная площадка, волейбольная сетка, день — ext_playground_day / Музыка: бодрая спортивная дневная тема — sunny_camp / Звук: гулкие удары волейбольного мяча, смех и переклички игроков
    # DOCX 3.0: абзац 12981
    "Я повернул в сторону спортивной площадки."
    # DOCX служебная ремарка, абзац 12982: IF во второй день Семён помогал Пополе с подачами
    # DOCX 3.0: абзац 12983
    if (ns_edition_route == 7):
        "Вчера Попола собиралась ещё отработать точность подач."
    # DOCX 3.0: абзац 12983
    if (ns_edition_route == 7):
        "Интересно, получается ли у неё сегодня повторить вчерашний результат?"
    # DOCX служебная ремарка, абзац 12984: ELSE
    # DOCX 3.0: абзац 12985
    if not (ns_edition_route == 7):
        "За деревьями глухо бухнул мяч, а следом прозвучал второй удар — куда звонче и резче."
    # DOCX 3.0: абзац 12985
    if not (ns_edition_route == 7):
        "Я машинально ускорил шаг."
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 12986: END
    # DOCX 3.0: абзац 12987
    "Ещё на подходе стали слышны частые хлопки мяча и чей-то заливистый смех."
    hide ns_ed_frame
    $ ns_background('ext_playground_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 12988
    "Подойдя к ограде, я увидел возле волейбольной сетки 6O с раскрытым блокнотом в руках."
    # DOCX служебная ремарка, абзац 12989: Спрайт: 6O — у сетки с блокнотом, энергично распределяет команды
    # DOCX 3.0: абзац 12990
    "Вокруг неё толпились несколько пионеров, никак не способных поделиться поровну."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12991
    ns_sixo "Так, стоп!"
    # DOCX 3.0: абзац 12991
    ns_sixo "Если ты переходишь к Пополе, тогда кто-то с её половины должен перейти напротив!"
    # DOCX 3.0: абзац 12992
    ns_pioneer "А почему обязательно я?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12993
    ns_sixo "Потому что иначе вас будет на одного больше!"
    # DOCX 3.0: абзац 12994
    "Парень вздохнул, оглянулся на остальных и с деланной обречённостью перешёл под сеткой на другую сторону."
    # DOCX 3.0: абзац 12995
    "Попола тем временем стояла у задней линии и лениво перекидывала мяч из ладони в ладонь."
    # DOCX служебная ремарка, абзац 12996: Спрайт: Попола — пионерская форма, лёгкая дружелюбная улыбка, машет рукой
    # DOCX 3.0: абзац 12997
    "Заметив меня у входа, она сразу помахала рукой."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 12998
    ns_popola "Семён!"
    # DOCX 3.0: абзац 12998
    ns_popola "Привет!"
    # DOCX 3.0: абзац 12999
    "Я шагнул на площадку."
    # DOCX 3.0: абзац 13000
    ns_semyon "Привет."
    # DOCX 3.0: абзац 13000
    ns_semyon "Сегодня уже без персональных тренировок?"
    # DOCX служебная ремарка, абзац 13001: IF во второй день Семён помогал Пополе с подачами
    # DOCX 3.0: абзац 13002
    if (ns_edition_route == 7):
        "Она кивнула на разминающихся ребят."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13003
    if (ns_edition_route == 7):
        ns_popola "До общего сбора успела сделать серию подач."
    # DOCX 3.0: абзац 13003
    if (ns_edition_route == 7):
        ns_popola "Кажется, сегодня мяч слушается лучше, чем вчера."
    # DOCX 3.0: абзац 13004
    if (ns_edition_route == 7):
        ns_semyon "Выходит, мои экспертные услуги по наблюдению за падением мяча больше не востребованы?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13005
    if (ns_edition_route == 7):
        "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13006
    if (ns_edition_route == 7):
        ns_popola "Сегодня можешь сам встать в игру."
    # DOCX служебная ремарка, абзац 13007: ELSE
    # DOCX 3.0: абзац 13008
    if not (ns_edition_route == 7):
        ns_semyon "А зрителей на трибуну принимаете?"
    # DOCX 3.0: абзац 13009
    if not (ns_edition_route == 7):
        ns_popola "Вообще-то нам как раз не хватает одного человека."
    # DOCX 3.0: абзац 13010
    if not (ns_edition_route == 7):
        "Она ловко поймала отскочивший от песка мяч и протянула его мне."
    # DOCX 3.0: абзац 13011
    if not (ns_edition_route == 7):
        ns_popola "Сыграешь?"
    # DOCX служебная ремарка, абзац 13012: END
    # DOCX 3.0: абзац 13013
    "Я покосился на натянутую сетку."
    # DOCX 3.0: абзац 13014
    "По изначальному плану я вообще-то собирался тихонько посидеть на лавочке и понаблюдать, как другие добровольно тратят калории под палящим солнцем."
    # DOCX 3.0: абзац 13015
    "Услышав наш разговор, 6O тут же обернулась."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13016
    ns_sixo "О!"
    # DOCX 3.0: абзац 13016
    ns_sixo "Семён, ты в деле?!"
    # DOCX 3.0: абзац 13017
    ns_semyon "Ну, если место найдётся."
    # DOCX 3.0: абзац 13018
    "6O моментально пересчитала всех по головам."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13019
    ns_sixo "Найдётся!"
    # DOCX 3.0: абзац 13019
    ns_sixo "Сейчас ещё одного человека доберём — и ровно поровну!"
    # DOCX 3.0: абзац 13020
    "Она позвала пионера, отдыхавшего на скамейке с полотенцем."
    # DOCX 3.0: абзац 13021
    "Тот пожал плечами, отложил полотенце и вышел на песок."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13022
    ns_sixo "Всё, полный комплект!"
    # DOCX 3.0: абзац 13023
    "Попола коротко подбросила мяч и поймала его."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13024
    ns_popola "Ну что, Семён?"
    # DOCX 3.0: абзац 13024
    ns_popola "За нашу сторону или против?"
    # DOCX 3.0: абзац 13025
    "Я прикинул обе половины площадки."
    # DOCX служебная ремарка, абзац 13026: IF во второй день Семён помогал Пополе с подачами
    # DOCX 3.0: абзац 13027
    if (ns_edition_route == 7):
        "Вчера от меня требовалось только стоять у задней линии и смотреть, куда приземляется мяч."
    # DOCX 3.0: абзац 13028
    if (ns_edition_route == 7):
        "Сегодня давать ему приземляться было строго противопоказано."
    # DOCX служебная ремарка, абзац 13029: ELSE
    # DOCX 3.0: абзац 13030
    if not (ns_edition_route == 7):
        "Вот это скорость: я ещё даже до скамейки дойти не успел, а уже записан в состав."
    # DOCX служебная ремарка, абзац 13031: END
    # DOCX 3.0: абзац 13032
    "Ладно, рискнём."
    # DOCX 3.0: абзац 13032
    "В худшем случае хотя бы подниму людям настроение."
label ns_ed_3_02760:
    pass
    menu:
        "На одной стороне":
            jump ns_ed_3_02763
        "По другую сторону сетки":
            jump ns_ed_3_02814
    jump ns_ed_3_02763
