# -*- coding: utf-8 -*-
label ns_ed_1_03296:
    pass
    $ save_name = "Сцена 4. Последняя песня"
    $ ns_d1_scene_name = "Сцена 4. Последняя песня"
    $ ns_v611_scene = "Сцена 4. Последняя песня"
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
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Вечер постепенно становился темнее."
    "Остатки дневного света почти исчезли за крышами, а на площадке уже отчётливо чувствовалось приближение ночи."
    "Я не заметил, сколько именно прошло времени."
    "Девола успела сыграть ещё несколько знакомых мелодий."
    "Иногда Попола подпевала ей, иногда они останавливались, чтобы обсудить темп или отдельные аккорды."
    "В одном месте Девола немного ускорилась."
    "Попола тут же подняла руку, заставляя её остановиться."
    ns_popola "Подожди."
    ns_popola "Ты опять слишком быстро."
    ns_devola "Да нормально же было!"
    ns_popola "Вступление нормальное."
    ns_popola "А дальше ты торопишься."
    "Девола снова посмотрела на струны."
    ns_devola "Ладно."
    ns_devola "Давай ещё раз."
    "Она повторила фрагмент, на этот раз немного медленнее."
    "Попола внимательно слушала."
    ns_popola "Вот."
    ns_popola "Теперь лучше."
    ns_devola "Угодить тебе сложнее, чем сыграть на сцене перед целым лагерем."
    ns_popola "Зато я хотя бы слушаю."
    ns_semyon "Кажется, у вас довольно строгая система контроля качества."
    ns_devola "Не то слово."
    ns_popola "Иначе она бы уже давно играла как попало."
    ns_devola "Вот спасибо!"
    "Обе улыбнулись."
    "Я посмотрел на небо."
    "Оно окончательно потемнело."
    "Площадка постепенно теряла очертания, и различать отдельные детали становилось всё сложнее."
    "Впрочем, девушки, кажется, этого почти не замечали."
    "Девола продолжала перебирать струны, а Попола время от времени напевала знакомые фрагменты."
    "Наконец Попола взглянула в сторону лагерных домиков."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола, кажется, мы немного засиделись."
    "Девола остановилась."
    "Несколько секунд она смотрела на гитару, словно решая, стоит ли играть ещё что-нибудь."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    $ ns_reveal_name('devola')
    "Затем вздохнула и улыбнулась."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "На сегодня концерт окончен."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она провела пальцами по струнам, заглушая последние колебания."
    "Я поднялся со скамейки."
    ns_semyon "Спасибо за вечер."
    ns_semyon "Мне действительно понравилось."
    "Девола посмотрела на меня."
    $ ns_reveal_name('popola')
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Правда?"
    ns_semyon "Конечно."
    ns_semyon "Не каждый день удаётся попасть на концерт, где ещё и не требуют покупать билеты."
    ns_devola "А то обычно только друг друга и слушаем…"
    ns_devola "Но дополнительная публика нам не помешает."
    "Попола повернула голову к сестре."
    $ ns_reveal_name('popola')
    ns_popola "Тебе уже надоело меня слушать?"
    "Девола на мгновение замерла."
    "Затем посмотрела на неё с привычной улыбкой."
    ns_devola "Я этого не говорила."
    ns_popola "Но прозвучало именно так."
    ns_devola "Ну, тогда придётся тебе спеть что-нибудь ещё, чтобы я могла убедиться в обратном."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола тихонько рассмеялась."
    ns_popola "Не сегодня."
    ns_devola "Жаль."
    ns_devola "А я уже приготовилась слушать."
    ns_semyon "Думаю, у вас ещё будет возможность устроить концерт."
    ns_devola "Разумеется."
    ns_devola "Мы ведь не собираемся останавливаться на достигнутом."
    "Она аккуратно придержала гитару, поднимаясь со скамейки."
    "Попола тоже встала."
    "Я немного отступил, пропуская девушек, после чего мы вместе направились от эстрады в сторону жилых домиков."
    $ ns_reveal_name('devola')
    "Площадка осталась позади."
    "Теперь, когда музыка стихла, особенно хорошо слышались вечерние звуки лагеря."
    "Где-то стрекотали сверчки."
    "Издалека доносились голоса пионеров."
    $ ns_reveal_name('devola')
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    "Я шёл рядом с сёстрами, засунув руки в карманы."
    hide ns_ed_frame
    $ ns_background('ext_houses_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Некоторое время никто ничего не говорил."
    "Затем Девола негромко напела несколько нот из последней песни."
    "Сначала совсем тихо, словно просто вспомнила мелодию."
    "Попола повернула к ней голову и через мгновение присоединилась."
    "Их голоса снова встретились."
    "На этот раз без гитары."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    "Девола напевала основную мелодию, а Попола подхватывала её, немного меняя интонацию."
    "Я слушал их, стараясь не мешать."
    "Получалось удивительно естественно."
    "В какой-то момент Девола заметила, что я прислушиваюсь, и повернулась ко мне."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Если ещё захочешь послушать, приходи."
    ns_devola "У нас репертуар сегодняшним вечером не ограничивается."
    ns_semyon "Обязательно."
    ns_semyon "Теперь хотя бы знаю, где искать исполнителей."
    ns_devola "Вот и договорились."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась."
    ns_popola "Только в следующий раз постарайся прийти немного раньше."
    ns_semyon "Чтобы успеть на все песни?"
    ns_popola "Именно."
    ns_semyon "Постараюсь."
    "Девола снова напела несколько нот, и Попола подхватила её."
    $ ns_reveal_name('popola')
    "Я шёл рядом, слушая их голоса."
    "Первый день постепенно подходил к концу."
    "Утром я ещё пытался разобраться, что за место меня окружает, кто здесь живёт и чего от меня вообще хотят."
    "А теперь сидел на скамейке, слушал музыку, помогал кому-то с бельём или цветами, разговаривал с людьми, которых ещё совсем недавно не знал."
    "И, что самое странное, мне совершенно не хотелось возвращаться к прежнему состоянию, когда единственным желанием было поскорее выбраться отсюда."
    "По крайней мере, не сегодня."
    "Вечер получился на удивление хорошим."
    "И, кажется, я наконец начал привыкать к тому, что здесь можно просто жить."
    "Не пытаясь каждую минуту найти объяснение происходящему."
    jump ns_ed_1_03342
