# -*- coding: utf-8 -*-
label ns_ed_3_02628:
    pass
    $ save_name = "D3-03G-1 — Ещё один куплет"
    $ ns_d1_scene_name = "D3-03G-1 — Ещё один куплет"
    $ ns_v611_scene = "D3-03G-1"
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
    $ ns_edition_flags['day3_devola_listen'] = 0
    ns_semyon "Не возражаешь, если я ещё немного посижу?"
    "Девола подняла голову от листка."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Хочешь ещё раз послушать?"
    ns_semyon "Ага."
    ns_semyon "Если не мешаю."
    show ns_ed_cg ed3_d3cg_08_devola_rehearsal as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она улыбнулась."
    $ ns_reveal_name('devola')
    ns_devola "Конечно, оставайся."
    ns_devola "Только после репетиции мне ещё в медпункт зайти нужно."
    ns_semyon "Хорошо."
    "Я устроился поудобнее, а Девола вернулась к началу песни."
    "На этот раз она сыграла вступление немного иначе."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Задержав последний аккорд, девушка начала петь чуть позже, чем прежде."
    "Я дослушал куплет, после чего она остановилась."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Какое вступление больше понравилось?"
    ns_devola "Это или предыдущее?"
    "Я задумался."
    ns_semyon "Наверное, это."
    ns_semyon "Не сразу начинаешь петь, есть время саму мелодию послушать."
    "Девола попробовала сыграть оба варианта подряд."
    "Первый, затем второй."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Да."
    ns_devola "Второй мне тоже больше нравится."
    "Она сделала ещё одну пометку на листе."
    ns_semyon "А ты всегда так долго над песнями работаешь?"
    $ ns_reveal_name('devola')
    ns_devola "По-разному."
    ns_devola "Иногда сразу получается примерно так, как хочется."
    ns_devola "А иногда одну строчку полдня поёшь и всё равно недовольна."
    ns_semyon "И не надоедает?"
    "Она провела пальцами по струнам."
    $ ns_reveal_name('devola')
    ns_devola "Бывает."
    ns_devola "Тогда откладываю и возвращаюсь позже."
    $ ns_reveal_name('devola')
    ns_devola "Хотя сегодня довольно весело получилось."
    ns_semyon "Благодаря моим выдающимся музыкальным познаниям?"
    $ ns_reveal_name('devola')
    ns_devola "Благодаря веслу."
    "Я рассмеялся."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Она улыбнулась и снова начала играть."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Некоторое время я просто сидел рядом и слушал."
    "Приятно было наблюдать, как песня, которую вчера Девола показывала мне в виде исписанной страницы, постепенно приобретала законченный вид."
    "Причём девушка сама выбирала, что оставить, что изменить и как именно исполнить тот или иной фрагмент."
    "Мне же оставалось слушать и иногда отвечать на её вопросы."
    "Закончив последнюю попытку, Девола положила ладонь на струны."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Всё."
    ns_devola "На сегодня хватит, иначе к вечеру сама от неё устану."
    ns_semyon "Значит, премьера состоится?"
    $ ns_reveal_name('devola')
    ns_devola "Ага."
    "Она улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Приходи послушать."
    ns_devola "Интересно будет узнать, как тебе уже готовый вариант."
    ns_semyon "Обязательно приду."
    "Девола осторожно уложила гитару в раскрытый чехол."
    "Затем сложила исписанный лист пополам и убрала его вместе с карандашом во внешний карман чехла."
    "Застегнув его, поднялась со скамейки."
    "Я тоже встал."
    ns_semyon "Помочь донести?"
    $ ns_reveal_name('devola')
    ns_devola "Не нужно."
    ns_devola "Пока оставлю здесь, в медпункте."
    ns_devola "Потом заберу перед выступлением."
    "Она перекинула ремень через плечо и подошла к двери."
    "Уже взявшись за ручку, повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "Спасибо, что остался."
    ns_semyon "Мне самому понравилось."
    "Она улыбнулась."
    $ ns_reveal_name('devola')
    ns_devola "Тогда до вечера, Семён."
    ns_semyon "До вечера."
    "Девола вошла в медпункт вместе с гитарой, а я спустился с крыльца."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Направившись по аллее, я поймал себя на том, что напеваю только что услышанную мелодию."
    "Дойдя до знакомой строчки, невольно усмехнулся."
    "Главное, самому вечером не начать смеяться."
    jump ns_ed_3_03008
    jump ns_ed_3_02694
