# -*- coding: utf-8 -*-
label ns_ed_1_03133:
    pass
    $ save_name = "Сцена 2. Знакомая мелодия"
    $ ns_d1_scene_name = "Сцена 2. Знакомая мелодия"
    $ ns_v611_scene = "Сцена 2. Знакомая мелодия"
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
    $ ns_background('ext_square_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Когда я вышел на площадь, солнце уже скрылось за крышами домиков."
    "Воздух постепенно остывал, и даже ветер, который днём практически не ощущался, теперь приятно обдувал лицо."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я собирался пройти мимо Генды и свернуть к жилому сектору, однако со стороны эстрады донеслись звуки гитары."
    "Кто-то несколько раз перебрал струны, ненадолго остановился, а затем начал играть мелодию."
    "Я замедлил шаг."
    "Гитара…"
    "Точно."
    "Девола ведь приглашала меня прийти, если вечером услышу музыку."
    "Прислушавшись, я определил, откуда доносился звук, и направился в сторону эстрады."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    hide ns_ed_frame
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "На одной из скамеек возле сцены сидели Девола и Попола."
    "Девола держала на коленях акустическую гитару, а Попола тихонько напевала знакомую ей мелодию."
    "Я остановился возле крайнего ряда скамеек, не желая прерывать их."
    "Девола несколько раз провела пальцами по струнам, после чего постепенно замедлила игру."
    "Последние звуки гитары затихли, и только тогда я подошёл ближе."
    "Девола заметила меня первой."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "О!"
    ns_devola "А вот и наш первый слушатель!"
    "Попола повернула голову в мою сторону."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Добрый вечер, Семён."
    ns_semyon "Добрый."
    ns_semyon "Услышал музыку и вспомнил, что вы приглашали."
    "Девола немного подвинулась, освобождая место на скамейке."
    $ ns_reveal_name('devola')
    ns_devola "Ну, раз пришёл, садись."
    ns_devola "Только предупреждаю, деньги за билеты не возвращаем."
    ns_semyon "А если я билет не покупал?"
    $ ns_reveal_name('devola')
    ns_devola "Тогда возвращать тем более нечего."
    "Я усмехнулся и сел рядом, оставив достаточно места, чтобы не мешать ей играть."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Только давай сначала нормально настроим третью струну."
    "Девола опустила взгляд на гитару и несколько раз дёрнула указанную струну."
    $ ns_reveal_name('devola')
    ns_devola "Опять?"
    $ ns_reveal_name('popola')
    ns_popola "Немного низит."
    "Девола повернула колок и снова проверила звук."
    $ ns_reveal_name('devola')
    ns_devola "Теперь?"
    "Попола прислушалась и кивнула."
    $ ns_reveal_name('popola')
    ns_popola "Теперь хорошо."
    ns_semyon "Давно играешь?"
    "Девола провела большим пальцем по струнам."
    $ ns_reveal_name('devola')
    ns_devola "Достаточно давно, чтобы не помнить, когда начала."
    ns_semyon "Самоучка?"
    "Она посмотрела на Пополу."
    $ ns_reveal_name('devola')
    ns_devola "В основном."
    ns_devola "Но если что-нибудь звучит неправильно, у меня есть личный музыкальный критик."
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Кто-то же должен говорить тебе, когда ты начинаешь играть слишком быстро."
    $ ns_reveal_name('devola')
    ns_devola "Это называется творческая интерпретация."
    $ ns_reveal_name('popola')
    ns_popola "Особенно когда я не успеваю за тобой петь."
    "Девола рассмеялась и вернулась к гитаре."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я посмотрел на Пополу."
    ns_semyon "А ты сама на чём-нибудь играешь?"
    $ ns_reveal_name('popola')
    ns_popola "Немного умею играть на гитаре."
    ns_popola "Но Девола справляется с этим гораздо лучше."
    $ ns_reveal_name('devola')
    ns_devola "Зато поёт она лучше меня."
    "Попола приоткрыла рот, но сестра тут же подняла руку."
    $ ns_reveal_name('devola')
    ns_devola "Даже не начинай."
    ns_devola "Сегодня у нас свидетель."
    ns_semyon "Свидетель пока не располагает достаточным количеством доказательств."
    "Девола довольно улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот сейчас и исправим."
    "Она поудобнее устроила гитару на коленях и повернулась к сестре."
    $ ns_reveal_name('devola')
    ns_devola "Что сыграем?"
    "Попола немного подумала."
    $ ns_reveal_name('popola')
    ns_popola "Давай ту, которую вчера не закончили."
    $ ns_reveal_name('devola')
    ns_devola "С самого начала?"
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Только вступление чуть медленнее."
    "Девола кивнула и положила пальцы на струны."
    "Я откинулся на спинку скамейки."
    jump ns_ed_1_03196
