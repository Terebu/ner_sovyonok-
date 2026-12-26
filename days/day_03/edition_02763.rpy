# -*- coding: utf-8 -*-
label ns_ed_3_02763:
    pass
    $ save_name = "D3-03H-1 — На одной стороне"
    $ ns_d1_scene_name = "D3-03H-1 — На одной стороне"
    $ ns_v611_scene = "D3-03H-1"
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
    $ ns_edition_flags['day3_popola_team'] = 0
    # DOCX служебная ремарка, абзац 13033: CHOICE / OPTION «На одной стороне» / OPTION «По другую сторону сетки» / END
    # DOCX служебная ремарка, абзац 13034: Вариант 1. На одной стороне
    # DOCX 3.0: абзац 13035
    ns_semyon "Давай сегодня по одну сторону сетки."
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13036
    "Попола улыбнулась и показала на свободный угол ближе к задней линии."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13037
    ns_popola "Тогда вставай вон туда."
    # DOCX 3.0: абзац 13038
    "6O отправила второго новичка к соперникам и быстро черкнула что-то в блокноте."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13039
    ns_sixo "Играем три партии до пятнадцати очков!"
    # DOCX 3.0: абзац 13039
    ns_sixo "Счёт на мне!"
    # DOCX 3.0: абзац 13040
    "Она устроилась сбоку от сетки, откуда хорошо просматривалась вся площадка."
    # DOCX 3.0: абзац 13041
    "Я занял указанное Пополой место."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 13042
    ns_semyon "Сразу предупреждаю: если мяч прилетит прямо в меня, за траекторию я не ручаюсь."
    $ ns_reveal_name('popola')
    # DOCX служебная ремарка, абзац 13043: IF во второй день Семён помогал Пополе с подачами
    # DOCX 3.0: абзац 13044
    if (ns_edition_route == 7):
        ns_popola "Главное — не хватай его в охапку, как вчера."
    # DOCX 3.0: абзац 13045
    if (ns_edition_route == 7):
        "Я рассмеялся."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13046
    if (ns_edition_route == 7):
        ns_semyon "Урок усвоен навсегда."
    # DOCX служебная ремарка, абзац 13047: ELSE
    # DOCX 3.0: абзац 13048
    if not (ns_edition_route == 7):
        ns_popola "Просто подбей повыше, а дальше я сама подхвачу."
    # DOCX 3.0: абзац 13049
    if not (ns_edition_route == 7):
        "Я сложил руки замком, изображая приём."
    # DOCX 3.0: абзац 13050
    if not (ns_edition_route == 7):
        ns_popola "Правильно, только локти не сгибай."
    # DOCX служебная ремарка, абзац 13051: END
    # DOCX 3.0: абзац 13052
    "Первая партия стартовала бодро."
    # DOCX 3.0: абзац 13053
    "Мяч резво летал над сеткой, игроки перебегали с места на место, то и дело выкрикивая «моё!» и «беру!»."
    # DOCX 3.0: абзац 13054
    "Первые несколько розыгрышей мне вообще везло — мяч облетал мой угол стороной."
    # DOCX 3.0: абзац 13055
    "Я честно делал пару шагов то влево, то вправо, изображая предельную боевую готовность, и с тихим облегчением смотрел, как всю работу делают партнёры."
    # DOCX 3.0: абзац 13056
    "Понятно, что вечно так продолжаться не могло."
    # DOCX 3.0: абзац 13057
    "На очередной подаче мяч по дуге пошёл прямиком на меня."
    # DOCX 3.0: абзац 13058
    "Я шагнул вперёд, сцепил кисти и подставил предплечья."
    # DOCX служебная ремарка, абзац 13059: Звук: плотный глухой хлопок мяча
    # DOCX 3.0: абзац 13060
    "Мяч звонко отлетел почти вертикально вверх."
    # DOCX 3.0: абзац 13061
    "Так, уже победа: по крайней мере, не в песок."
    # DOCX 3.0: абзац 13062
    "Пионер у сетки успел подскочить и аккуратно скинул пас Пополе."
    # DOCX 3.0: абзац 13063
    "Она выждала секунду, выбрала точку и точно перебила мяч на чужую половину."
    # DOCX 3.0: абзац 13064
    "Соперник попытался вытащить удар, но от его ладоней мяч улетел далеко за боковую."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13065
    ns_sixo "Очко команде Пополы!"
    # DOCX 3.0: абзац 13066
    "Попола обернулась ко мне."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13067
    ns_popola "Отличный приём!"
    # DOCX 3.0: абзац 13068
    ns_semyon "Сам в шоке."
    # DOCX 3.0: абзац 13069
    "Она рассмеялась и вернулась на позицию."
    # DOCX 3.0: абзац 13070
    "Спустя пару переходов право подачи добралось до меня."
    # DOCX 3.0: абзац 13071
    "Я взял мяч, отошёл за заднюю линию и оглядел чужую половину."
    # DOCX служебная ремарка, абзац 13072: IF во второй день Семён помогал Пополе с подачами
    # DOCX 3.0: абзац 13073
    if (ns_edition_route == 7):
        "Вчера я целый час наблюдал за техникой."
    # DOCX 3.0: абзац 13074
    if (ns_edition_route == 7):
        "Пора показать, что наука не прошла даром."
    # DOCX служебная ремарка, абзац 13075: ELSE
    # DOCX 3.0: абзац 13076
    if not (ns_edition_route == 7):
        "Я взвесил мяч на ладони, прикидывая, хватит ли сил хотя бы перекинуть его через трос."
    # DOCX служебная ремарка, абзац 13077: END
    # DOCX 3.0: абзац 13078
    "Я подбросил мяч и приложился ладонью."
    # DOCX 3.0: абзац 13079
    "Мяч бодро долетел ровно до середины сетки."
    # DOCX 3.0: абзац 13080
    "И там его героический полёт оборвался — он мягко стукнулся о ячейки и шлёпнулся обратно на нашу сторону."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 13081
    ns_sixo "Очко соперникам!"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13082
    "Попола прикрыла рот ладонью, но смеющиеся глаза выдавали её с головой."
    # DOCX 3.0: абзац 13083
    "Я с самым серьёзным видом глянул на сетку."
    # DOCX 3.0: абзац 13084
    ns_semyon "Это была разведывательная подача."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13085
    ns_popola "И что удалось разведать?"
    # DOCX 3.0: абзац 13086
    ns_semyon "Сетка натянута качественно, никуда не делась."
    # DOCX 3.0: абзац 13087
    "Она расхохоталась вместе с остальными ребятами."
    # DOCX 3.0: абзац 13088
    "Я поднял мяч и перебросил его через сетку."
    # DOCX 3.0: абзац 13089
    "Впрочем, дальше дело пошло заметно живее."
    # DOCX 3.0: абзац 13090
    "Я перестал инстинктивно уклоняться от летящего мяча и даже пару раз вполне толково вытащил чужую подачу."
    # DOCX 3.0: абзац 13091
    "Попола играла собранно и уверенно: стоило кому-то из наших не дотянуться, как она уже была рядом на подстраховке."
    # DOCX 3.0: абзац 13092
    "Вскоре я сам удивился, поймав себя на том, что уже не просто жду свистка, а заранее просчитываю, в какой угол ударят соперники."
    # DOCX 3.0: абзац 13093
    "Первую партию мы дожали в свою пользу."
    # DOCX 3.0: абзац 13094
    ns_semyon "Надо же."
    # DOCX 3.0: абзац 13094
    ns_semyon "И даже моё присутствие не помешало."
    # DOCX 3.0: абзац 13095
    ns_popola "Видишь?"
    # DOCX 3.0: абзац 13095
    ns_popola "Не зря вышел на площадку."
    # DOCX 3.0: абзац 13096
    "Во второй партии удача отвернулась."
    # DOCX 3.0: абзац 13097
    "Соперники нащупали нашу заднюю линию и принялись закидывать мяч в самые дальние углы, куда мы пару раз просто не успели добежать."
    # DOCX 3.0: абзац 13098
    "Один мяч я всё-таки достал в прыжке, но отлетел он куда угодно, только не к своим."
    # DOCX 3.0: абзац 13099
    "К концу сета рубашка уже ощутимо прилипла к спине, а кеды покрылись ровным слоем серой пыли."
    # DOCX 3.0: абзац 13100
    "Когда 6O объявила конец второй партии, я подошёл к Пополе перевести дух."
    # DOCX 3.0: абзац 13101
    ns_semyon "Ну что, всё решится в третьей?"
    # DOCX 3.0: абзац 13102
    "Она стёрла тыльной стороной ладони пот со лба."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13103
    ns_popola "Ага."
    # DOCX 3.0: абзац 13103
    ns_popola "Надо дожимать."
    # DOCX 3.0: абзац 13104
    ns_semyon "Обещаю официально свернуть программу разведывательных подач."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 13105
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 13106
    ns_popola "Вот это уже серьёзная заявка на победу."
    jump ns_ed_3_02867
    jump ns_ed_3_02814
