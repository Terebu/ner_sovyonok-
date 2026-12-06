# -*- coding: utf-8 -*-
label ns_ed_3_01548:
    pass
    $ save_name = "D3-03C-3 — Следующее будет слаще"
    $ ns_d1_scene_name = "D3-03C-3 — Следующее будет слаще"
    $ ns_v611_scene = "D3-03C-3"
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
    $ ns_edition_flags['day3_a2_response'] = 2
    ns_semyon "Хорошо, не буду."
    "Я посмотрел на остаток яблока."
    ns_semyon "Лучше скажи, где ты такие кислые яблоки нашла."
    ns_semyon "Хочу знать, какого места следует избегать."
    "A2 покосилась на меня."
    "Затем посмотрела на своё яблоко."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "На кухне взяла."
    ns_semyon "Значит, это была диверсия со стороны столовой."
    "Она фыркнула."
    $ ns_reveal_name('a2')
    ns_a2 "Можешь завтра сам выбрать."
    ns_semyon "О!"
    ns_semyon "Вот это уже другое дело."
    ns_semyon "Завтра устроим сравнительную дегустацию."
    "A2 откусила очередной кусочек."
    $ ns_reveal_name('a2')
    ns_a2 "Только потом не жалуйся, если твоё окажется ещё кислее."
    ns_semyon "В таком случае поменяемся."
    $ ns_reveal_name('a2')
    ns_a2 "Размечтался."
    "Я рассмеялся."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    show ns_ed_cg ed3_d3cg_04_a2_sour_apple as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "По дорожке мимо мастерской прошли несколько пионеров с книгами."
    "Один из них остановился возле навеса и заглянул внутрь."
    ns_edition_voice_2 "Слушайте, а книги куда ставить?"
    "A2 указала на свободный стол под навесом."
    $ ns_reveal_name('a2')
    ns_a2 "Вон туда."
    ns_a2 "Только не возле инструментов."
    "Парень поблагодарил её и вместе с остальными направился к столу."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я посмотрел на принесённые книги."
    ns_semyon "Интересно, сколько человек сегодня читать будет?"
    $ ns_reveal_name('a2')
    ns_a2 "Не знаю."
    ns_semyon "А сама послушать придёшь?"
    "Она пожала плечами."
    $ ns_reveal_name('a2')
    ns_a2 "Если интересно будет — посижу."
    ns_semyon "Хороший подход."
    ns_semyon "Не понравилось — встал и ушёл."
    $ ns_reveal_name('a2')
    ns_a2 "А зачем сидеть, если не нравится?"
    ns_semyon "Сложно поспорить."
    "Мы закончили с яблоками и поднялись со скамейки."
    "A2 забрала сумку, а я направился к урне."
    "Выбросив огрызки, мы вышли на аллею."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "По дороге A2 рассказала, что сегодня собиралась ещё ненадолго заглянуть на спортивную площадку."
    "Я же задумался, чем заняться в оставшееся до вечерней программы время."
    ns_semyon "Если завтра опять понадобится что-нибудь перенести, зови."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Сам предложил."
    ns_a2 "Потом не жалуйся."
    ns_semyon "Только яблоки в следующий раз выбираю я."
    "Она рассмеялась."
    $ ns_reveal_name('a2')
    ns_a2 "Ладно."
    ns_a2 "Посмотрим, чего ты там навыбираешь."
    "Возле развилки девушка остановилась."
    $ ns_reveal_name('a2')
    ns_a2 "Мне туда."
    "Она указала на дорожку к спортивной площадке."
    ns_semyon "А мне, пожалуй, к эстраде."
    $ ns_reveal_name('a2')
    ns_a2 "Тогда увидимся."
    ns_semyon "Давай."
    ns_semyon "И спасибо за яблоко."
    $ ns_reveal_name('a2')
    ns_a2 "Даже за кислое?"
    ns_semyon "Пережил же как-то."
    "Она усмехнулась и направилась по своей дорожке."
    "Я остался на развилке."
    "Во рту до сих пор чувствовался кисловатый привкус."
    "Надо будет завтра действительно найти пару нормальных яблок."
    "Хотя бы ради того, чтобы посмотреть на её реакцию."
    "Я улыбнулся и повернулся в сторону эстрады."
    jump ns_ed_3_03008
    jump ns_ed_3_01605
