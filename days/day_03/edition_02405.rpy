# -*- coding: utf-8 -*-
label ns_ed_3_02405:
    pass
    $ save_name = "D3-03F-1 — Завтра в это же время"
    $ ns_d1_scene_name = "D3-03F-1 — Завтра в это же время"
    $ ns_v611_scene = "D3-03F-1"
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
    $ ns_edition_flags['day3_white_tea'] = 0
    show ns_ed_cg ed3_d3cg_07_white_mug_plan as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я допил чай и поставил кружку на стол."
    ns_semyon "Слушайте, а завтра у вас примерно в это же время найдётся свободная минутка?"
    "Белая повернулась ко мне."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Возможно."
    ns_white "А что?"
    ns_semyon "Да вот подумал, что неплохо было бы ещё раз так посидеть."
    "Она посмотрела на отложенную схему."
    $ ns_reveal_name('white')
    ns_white "Опять будем обсуждать расположение лагерной мебели?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    ns_semyon "Предлагаю завтра обойтись исключительно чаем."
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('pioneer_idle_slight_smile',):
        show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Белая улыбнулась."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Затем придвинула лежавшую возле папки записную книжку и открыла её."
    "Я дождался, пока она просмотрит записи."
    "Судя по количеству исписанных страниц, найти свободное время в её распорядке было не так уж просто."
    $ ns_reveal_name('white')
    ns_white "Завтра около четырёх должна освободиться."
    "Она закрыла книжку."
    $ ns_reveal_name('white')
    ns_white "Приходи."
    ns_white "Если не появится срочных дел, посидим."
    ns_semyon "Хорошо."
    ns_semyon "Тогда около четырёх."
    "Она улыбнулась и убрала записную книжку обратно к папке."
    $ ns_reveal_name('white')
    ns_white "Только не нужно специально искать какой-нибудь повод."
    "Я рассмеялся."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "А я уже собирался придумать ещё одну проблему с расстановкой столов."
    $ ns_reveal_name('white')
    ns_white "Оставь их в покое хотя бы до завтра."
    ns_semyon "Договорились."
    "Я поднялся и взял свою кружку."
    ns_semyon "Куда поставить?"
    "Белая указала на столик возле чайника."
    "Я отнёс кружку, задвинул свой стул и повернулся к ней."
    ns_semyon "Спасибо за чай."
    ns_semyon "И за компанию."
    $ ns_reveal_name('white')
    ns_white "Тебе спасибо."
    ns_white "Хорошо посидели."
    "Она осталась за столом, держа свою кружку обеими руками."
    "Папка и схема по-прежнему лежали у дальнего края стола."
    ns_semyon "Тогда до завтра?"
    $ ns_reveal_name('white')
    ns_white "До завтра."
    ns_white "Хотя вечером ещё наверняка увидимся."
    ns_semyon "Точно."
    ns_semyon "На чтениях."
    "Я подошёл к двери, открыл её и вышел на крыльцо."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Прикрыв за собой дверь, спустился по ступенькам."
    "Завтра около четырёх."
    "На этот раз никаких списков, схем и необходимости что-либо согласовывать."
    "Просто чай."
    "Удивительно, что для этого понадобилось всего лишь спросить."
    "Я улыбнулся и направился по аллее в сторону эстрады."
    jump ns_ed_3_03008
    jump ns_ed_3_02446
