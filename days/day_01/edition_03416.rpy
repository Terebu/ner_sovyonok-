# -*- coding: utf-8 -*-
label ns_ed_1_03416:
    pass
    $ save_name = "Сцена 6. Пора спать"
    $ ns_d1_scene_name = "Сцена 6. Пора спать"
    $ ns_v611_scene = "Сцена 6. Пора спать"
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
    "Когда очередная композиция закончилась, я посмотрел на часы."
    "Пожалуй, стоило уже готовиться ко сну."
    "Я поднялся с кровати, снял высохшее полотенце и достал из тумбочки умывальные принадлежности."
    ns_semyon "Я к умывальникам."
    ns_semyon "Ты уже ходил?"
    "9S посмотрел на полотенце у меня в руках."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага, пока тебя не было."
    ns_semyon "Тогда скоро вернусь."
    "Он кивнул и снова придвинул к себе стул."
    # Missing supplied background: умывальники, ночь
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    stop ambience fadeout 1.0
    "Вода оказалась настолько холодной, что после первого же умывания желание спать на некоторое время исчезло."
    ns_semyon "Ух ты…"
    "Я выпрямился и вытер лицо полотенцем."
    "Бесплатная криотерапия."
    "Входит в стоимость путёвки."
    "Почистив зубы, я собрал принадлежности и направился обратно."
    hide ns_ed_frame
    $ ns_background('int_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    show ns_ed_cg ed1_8 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Когда я вернулся, радиоприёмник всё ещё тихонько играл."
    "9S уже сидел на своей кровати, переодевшись ко сну."
    "Я повесил полотенце сушиться, убрал принадлежности в тумбочку и закрыл дверь на ключ."
    "Затем снял пионерскую форму, аккуратно сложил её на стуле и переоделся."
    "9S посмотрел на радиоприёмник."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну что, выключаем?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я прислушался к музыке."
    "Мелодия как раз подходила к концу."
    ns_semyon "Давай дослушаем."
    "Он кивнул."
    "Я забрался под одеяло и устроился поудобнее."
    "Через некоторое время музыка затихла, а из динамика послышался голос диктора."
    show ns_ed_cg ed1_4 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "9S поднялся, выключил приёмник и потянулся к настольной лампе."
    $ ns_reveal_name('nines')
    ns_nines "Свет тоже?"
    ns_semyon "Да."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    hide ns_ed_frame
    $ ns_background('int_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_day')
    "В комнате стало темно."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Через окно проникало немного света от ближайшего лагерного фонаря, благодаря чему можно было различить очертания мебели."
    "9S вернулся к своей кровати и забрался под одеяло."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Спокойной ночи, Семён."
    "Я повернулся в его сторону."
    ns_semyon "Спокойной ночи, 9S."
    "Послышался негромкий шорох одеяла, после чего в комнате окончательно стало тихо."
    "Я устроил голову поудобнее на подушке и закрыл глаза."
    "Однако засыпать сразу почему-то не хотелось."
    "Раньше я уже с первого вечера представлял, что меня ожидает завтра."
    "Знал, кого встречу по дороге в столовую, кто займёт привычное место за завтраком и от кого лучше держаться подальше, если не хочется получать очередное поручение."
    "Теперь же ничего подобного я предсказать не мог."
    "Я повернулся на бок."
    "Откуда-то с улицы донёсся стрекот сверчка."
    "Интересно, распустится ли завтра тот цветок, который показывала 6O?"
    "Надо будет посмотреть."
    "Да и книгу, взятую в библиотеке, стоило почитать как следует."
    "Я немного приподнял одеяло, укрывая плечо."
    "Странно."
    "Обычно я ждал, когда закончится смена."
    "А сегодня поймал себя на совершенно другой мысли."
    "Мне хотелось узнать, что будет завтра."
    "Ладно."
    "Завтра и посмотрим."
    "Я ещё немного полежал, прислушиваясь к звукам ночного лагеря."
    "Постепенно мысли начали путаться, а стрекот сверчков становился всё менее различимым."
    window hide
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    "Я уснул."
    window hide
    $ ns_day_silence()
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    jump ns_ed_2_00033
