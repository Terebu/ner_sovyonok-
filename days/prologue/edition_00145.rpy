# -*- coding: utf-8 -*-
label ns_ed_1_00145:
    pass
    # Посадка звучит без музыки: остаются согласованные природа и пионеры.
    stop music fadeout 2.5
    $ save_name = "Общая ветка. Дорога домой"
    $ ns_d1_scene_name = "Общая ветка. Дорога домой"
    $ ns_v611_scene = "Общая ветка. Дорога домой"
    hide ns_ed_frame
    hide ns_original_el
    hide ns_original_sh
    hide ns_original_dv
    hide ns_original_us
    hide ns_original_sl
    hide ns_original_mi
    hide ns_original_un
    hide ns_original_mt
    hide ns_d1_twob
    hide ns_d1_nines
    hide ns_d1_sixo
    hide ns_d1_twentyone
    hide ns_d1_white
    hide ns_d1_a2
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.45), always=True)
    $ ns_background('ext_bus_sunset')
    $ ns_play_ambience('ns_amb_departure')
    # Двигатель на sound; двери на audio не прерывают его и фон пионеров.
    play sound "mods/Nier sovyonok/audio/sfx/bus_idle_outside.ogg" loop fadeout .5 fadein 1.0
    play audio "sound/sfx/ikarus_open_doors.ogg" volume .35
    window auto
    # Ремарка сценария: Площадка перед воротами лагеря.
    "Стоило мне выйти за ворота, как я оказался посреди привычной суеты."
    "Здесь всё выглядело немного иначе, чем на центральной площади."
    "Возле автобуса собралась большая часть отряда."
    "Кто-то передавал вещи водителю, кто-то пытался протиснуться между открытыми дверцами багажных отсеков, а кто-то уже занял место в салоне и теперь выглядывал из окна, продолжая разговор с оставшимися снаружи."
    "От двигателя тянуло бензином."
    "Вместе с запахом нагретой резины, дорожной пыли и сосновой хвои он составлял весьма своеобразный аромат окончания лагерной смены."
    "Шурик и Электроник всё ещё возились со своей коробкой."
    show el normal pioneer as ns_original_el at Transform(xpos=.5, xanchor=.5, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Теперь они пытались разместить её в багажном отсеке автобуса."
    "Электроник поддерживал нижнюю часть, а Шурик осторожно направлял коробку внутрь, следя за тем, чтобы выступающие провода не зацепились за края."
    "Неподалёку от них Славя помогала водителю укладывать оставшиеся сумки."
    "Она держала в руках одну из них, но, заметив коробку кибернетиков, повернулась к ребятам."
    show sl normal pioneer as ns_original_sl at Transform(xpos=0.16, xanchor=.5, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show sh normal pioneer as ns_original_sh at Transform(xpos=0.84, xanchor=.5, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_edition_sl "Серёж, подожди немного."
    ns_edition_sl "Если мы вашу коробку положим сверху, она не помнётся?"
    "Шурик заглянул в багажный отсек, оценивая свободное пространство."
    if renpy.showing('ns_original_sh') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_original_sh') != ('serious', 'pioneer'):
        show sh serious pioneer as ns_original_sh at renpy.get_at_list('ns_original_sh')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    ns_edition_sh "Главное, чтобы на неё ничего тяжёлого не поставили."
    ns_edition_sl "Тогда давайте сюда, ближе к краю."
    "Она показала на свободное место сбоку."
    "Электроник немного приподнял коробку, а Шурик взялся за противоположный край."
    "Вместе они осторожно задвинули её внутрь."
    "Картон слегка прогнулся, но выдержал."
    "Шурик придержал крышку, пока Электроник освобождал руки."
    "Славя внимательно посмотрела на результат."
    ns_edition_sl "Вот так, кажется, будет лучше."
    ns_edition_sh "Главное, чтобы по дороге ничего не сдвинулось."
    ns_edition_el "Да всё нормально будет!"
    ns_edition_el "Мы её закрепим."
    "Шурик что-то недовольно пробормотал, после чего снова заглянул внутрь багажника."
    "Я невольно улыбнулся."
    "Похоже, даже в последние минуты смены их робот продолжал требовать к себе внимания."
    hide ns_original_sh
    hide ns_original_el
    show sl normal pioneer as ns_original_sl at Transform(xpos=.5, xanchor=.5, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Славя тем временем вернулась к остальным вещам."
    "Именно тогда она заметила меня."
    ns_edition_sl "Семён!"
    ns_edition_sl "А мы уже думали, что ты решил остаться."
    "Я подошёл ближе, придерживая сумку за ремень."
    ns_semyon "Нет уж."
    ns_semyon "В мои планы это не входит."
    "Славя улыбнулась."
    show sl smile pioneer as ns_original_sl at Transform(xpos=0.3, xanchor=.5, yalign=1.0)
    show sl smile pioneer as ns_original_sl at Transform(xpos=.5, xanchor=.5, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_edition_sl "Давай вещи."
    ns_edition_sl "Здесь ещё немного места осталось."
    "Я снял сумку с плеча, но прежде чем передать её девушке, посмотрел на автобус."
    "На лобовом стекле стояла небольшая табличка с номером маршрута."
    "Четыреста десять."
    "Я задержал на ней взгляд."
    "Опять ты."
    "Номер был совершенно обычным."
    "Чёрные цифры на светлом фоне, ничего особенного."
    "Никаких предупреждений, никаких загадочных надписей, никаких намёков на то, что этот автобус уже успел стать для меня едва ли не самым неприятным транспортным средством в мире."
    "Просто четыреста десять."
    "Но почему-то смотреть на него было гораздо тяжелее, чем на бронзового Генду."
    "Славя заметила, что я отвлёкся, и проследила за моим взглядом."
    ns_edition_sl "Что-то не так?"
    ns_semyon "Да нет."
    ns_semyon "Просто смотрю, какой у нас автобус."
    ns_edition_sl "На нём и приехали, между прочим."
    ns_edition_sl "Неужели забыл?"
    "Я перевёл взгляд на неё."
    ns_semyon "Такое забудешь…"
    if renpy.showing('ns_original_sl') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_original_sl') != ('smile', 'pioneer'):
        show sl smile pioneer as ns_original_sl at renpy.get_at_list('ns_original_sl')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Славя улыбнулась в ответ."
    "Пожалуй, объяснять ей, насколько хорошо я помнил этот автобус, не стоило."
    "Она протянула руку, и я передал ей сумку."
    "Славя взялась за ремень, подняла вещи и уложила их рядом с остальным багажом."
    "Затем немного подвинула соседний рюкзак, освобождая место, чтобы ничто не мешало закрыть багажный отсек."
    ns_semyon "Спасибо, Славя."
    ns_edition_sl "Не за что."
    ns_edition_sl "Можешь садиться."
    ns_edition_sl "Я пока здесь помогу."
    "Она кивнула и вернулась к остальным сумкам."
    "Я ещё немного постоял рядом."
    "Из открытых окон доносились голоса пионеров."
    "Кто-то смеялся, кто-то звал своих товарищей, а где-то в глубине салона хлопнула дверца багажного отделения."
    "Обычный вечер последнего дня смены."
    hide ns_original_sl
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Обычный автобус."
    "Обычная дорога домой."
    "Я посмотрел на ворота «Совёнка», затем на табличку с номером маршрута."
    "На этот раз мне предстояло проверить, действительно ли дорога из «Совёнка» куда-нибудь ведёт."
    jump ns_ed_1_00179
