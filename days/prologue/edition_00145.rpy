# -*- coding: utf-8 -*-
label ns_ed_1_00145:
    pass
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
    window auto
    # Ремарка сценария: Площадка перед воротами лагеря.
    "Стоило мне выйти за ворота, как я оказался посреди привычной суеты."
    "Шурик и Электроник пытались разместить свою коробку в багажном отсеке автобуса."
    "Неподалёку от них Славя помогала водителю укладывать оставшиеся сумки."
    show sl normal pioneer as ns_original_sl at Transform(xalign=0.3, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show sh normal pioneer as ns_original_sh at Transform(xalign=0.72, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_edition_sl "Серёж, подожди немного."
    ns_edition_sl "Если мы вашу коробку положим сверху, она не помнётся?"
    "Шурик заглянул в багажный отсек, оценивая свободное пространство."
    ns_edition_sh "Главное, чтобы на неё ничего тяжёлого не поставили."
    ns_edition_sl "Тогда давайте сюда, ближе к краю."
    "Они вдвоём подняли коробку и поставили её на указанное место."
    hide ns_original_sh
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Славя убедилась, что коробка стоит устойчиво, и повернулась к остальному багажу."
    "В этот момент она заметила меня."
    ns_edition_sl "Семён!"
    ns_edition_sl "А мы уже думали, что ты решил остаться."
    "Я подошёл к ней, придерживая сумку за ремень."
    ns_semyon "Нет уж."
    ns_semyon "В мои планы это не входит."
    "Славя улыбнулась и указала на открытый багажный отсек."
    show sl smile pioneer as ns_original_sl at Transform(xalign=0.3, yalign=1.0)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_edition_sl "Давай вещи."
    ns_edition_sl "Здесь ещё немного места осталось."
    "Я снял сумку с плеча, но, прежде чем передать её Славе, посмотрел на автобус."
    "На лобовом стекле стояла табличка с номером маршрута."
    "410."
    "Я задержал на ней взгляд."
    "Опять ты."
    "Славя заметила, что я отвлёкся, и проследила за моим взглядом."
    ns_edition_sl "Что-то не так?"
    ns_semyon "Да нет."
    ns_semyon "Просто смотрю, какой у нас автобус."
    ns_edition_sl "На нём и приехали, между прочим."
    ns_edition_sl "Неужели забыл?"
    ns_semyon "Такое забудешь…"
    "Славя улыбнулась в ответ."
    "Я передал ей сумку."
    "Она уложила её рядом с остальными вещами и немного подвинула соседний рюкзак, чтобы освободить место для закрытия люка."
    ns_edition_sl "Вот и всё."
    ns_edition_sl "Можешь садиться."
    ns_edition_sl "Я пока здесь помогу."
    ns_semyon "Спасибо, Славя."
    "Она кивнула и вернулась к багажу."
    hide ns_original_sl
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я направился к открытой двери автобуса."
    "На этот раз мне предстояло проверить, действительно ли дорога из «Совёнка» куда-нибудь ведёт."
    jump ns_ed_1_00179
