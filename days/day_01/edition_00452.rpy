# -*- coding: utf-8 -*-
label ns_ed_1_00452:
    pass
    $ save_name = "Сцена 3. Знакомая дорога, незнакомые люди"
    $ ns_d1_scene_name = "Сцена 3. Знакомая дорога, незнакомые люди"
    $ ns_v611_scene = "Сцена 3. Знакомая дорога, незнакомые люди"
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
    # Ремарка сценария: Объединение веток.
    hide ns_ed_frame
    $ ns_background('ext_clubs_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Мы прошли через ворота и направились вглубь лагеря."
    "Первым на нашем пути оказался клуб кибернетиков."
    "Я посмотрел на знакомое здание."
    "В другой смене здесь наверняка уже сидели бы Шурик с Электроником, обсуждая очередное гениальное изобретение."
    ns_semyon "А клубы у вас работают?"
    "2B посмотрела на здание, возле которого мы проходили."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Если хочешь записаться в один из них, сделаешь это после распределения."
    ns_semyon "А какие имеются?"
    $ ns_reveal_name('twob')
    ns_twob "Музыкальный, технический, спортивные секции."
    ns_twob "Есть библиотека."
    "То есть хотя бы в этом отношении ничего не поменялось."
    "Мы продолжили путь."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Выйдя на площадь, я невольно посмотрел на Генду."
    "Ещё вчера вечером я сидел перед этим памятником и надеялся, что больше его не увижу."
    ns_semyon "Ну, здравствуй опять."
    "2B остановилась и посмотрела туда же."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Ты с кем разговариваешь?"
    ns_semyon "Да так."
    ns_semyon "Со старым знакомым."
    "Я указал на памятник."
    "Она перевела взгляд с Генды на меня."
    $ ns_reveal_name('twob')
    ns_twob "Понятно."
    "Судя по её выражению лица, продолжать этот разговор она не собиралась."
    "Мы пересекли площадь и вышли на дорожку к жилым домикам."
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я постепенно начал привыкать к своей спутнице."
    "Шла она спокойно, с прямой спиной, не отвлекаясь на окружающее."
    "И, в отличие от Слави, совершенно не пыталась поддерживать разговор."
    "Мне же молчание начало немного надоедать."
    ns_semyon "2B, а ты здесь давно?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "С начала смены."
    ns_semyon "И какая у тебя должность?"
    $ ns_reveal_name('twob')
    ns_twob "Я помогаю командующей следить за порядком."
    ns_semyon "То есть заместитель вожатой?"
    $ ns_reveal_name('twob')
    ns_twob "Если тебе так удобнее."
    "Славя тоже этим занималась."
    "Только без воинских званий."
    "Вскоре между деревьями показался знакомый домик Ольги Дмитриевны."
    "2B свернула на ведущую к нему дорожку."
    "Я последовал за ней."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возле крыльца девушка остановилась."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Пришли."
    "Я посмотрел на домик."
    "Всё тот же треугольный домик, та же веранда, те же окна."
    ns_semyon "Здесь ваша командующая живёт?"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Здесь же она работает."
    "2B поднялась на крыльцо и постучала в дверь."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.250000
    "Через несколько секунд изнутри донёсся незнакомый женский голос."
    ns_edition_voice_0 "Войдите."
    "2B открыла дверь, после чего повернулась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Проходи."
    "Я поднялся по ступенькам, придерживая сумку, и заглянул внутрь."
    "Ну что ж."
    "Посмотрим, кто у нас теперь вместо Ольги Дмитриевны."
    window hide
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    jump ns_ed_1_00514
