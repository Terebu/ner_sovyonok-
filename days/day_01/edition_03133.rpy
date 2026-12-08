# -*- coding: utf-8 -*-
label ns_ed_1_03133:
    pass
    $ save_name = "Сцена 2. Знакомая мелодия"
    $ ns_d1_scene_name = "Сцена 2. Знакомая мелодия"
    $ ns_v611_scene = "Сцена 2. Знакомая мелодия"
    # Музыкальный акцент: Перед живым исполнением убрать фоновую музыку; ASNAM начинает по прежней реплике.
    stop music fadeout 2.0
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
    "Небо ещё сохраняло остатки вечернего света, но сам лагерь постепенно погружался в сумерки."
    "Уличные фонари пока не зажглись."
    "По краям дорожек уже начинали стрекотать сверчки."
    "Их негромкие голоса постепенно становились заметнее по мере того, как стихали дневные звуки лагеря."
    "Я вдохнул прохладный воздух."
    "Ветер приятно обдувал лицо, заставляя немного забыть о дневной жаре."
    "Вот теперь хорошо."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я собирался пройти мимо Генды и свернуть к жилому сектору."
    "Впрочем, далеко уйти мне не удалось."
    "Со стороны эстрады донеслись звуки гитары."
    "Сначала несколько отдельных нот."
    "Затем короткая пауза."
    "И снова перебор струн."
    "Я замедлил шаг."
    "Гитара…"
    "Я остановился и прислушался."
    "Кто-то несколько раз провёл пальцами по струнам, ненадолго замолчал, а затем начал играть уже более уверенно."
    "Постойте-ка."
    "В памяти всплыл недавний разговор с Деволой."
    "Она ведь приглашала меня заглянуть вечером, если я услышу музыку."
    "Похоже, приглашение было вполне серьёзным."
    "Я повернул в сторону эстрады."
    "Подойдя ближе, я увидел двух знакомых девушек."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    hide ns_ed_frame
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "На одной из скамеек возле сцены сидела Девола с акустической гитарой на коленях."
    "Рядом находилась Попола."
    "Она тихонько напевала мелодию, время от времени поглядывая на сестру."
    "Девола перебирала струны, стараясь подобрать нужное звучание."
    "Я остановился возле крайнего ряда скамеек."
    "Не хотелось прерывать их раньше времени."
    "Девола несколько раз провела пальцами по струнам."
    "Мелодия постепенно замедлилась."
    "Последние звуки затихли, и на площадке ненадолго установилась тишина."
    "Я сделал несколько шагов вперёд."
    "Девола заметила меня первой."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "О!"
    ns_devola "А вот и наш первый слушатель!"
    "Попола повернула голову в мою сторону."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Добрый вечер, Семён."
    ns_semyon "Добрый."
    ns_semyon "Услышал музыку и вспомнил, что вы приглашали."
    "Девола немного подвинулась на скамейке, освобождая место."
    $ ns_reveal_name('devola')
    ns_devola "Ну, раз пришёл, садись."
    ns_devola "Только предупреждаю, деньги за билеты не возвращаем."
    ns_semyon "А если я билет не покупал?"
    $ ns_reveal_name('devola')
    ns_devola "Тогда возвращать тем более нечего."
    "Я усмехнулся."
    ns_semyon "У вас тут весьма строгие правила."
    ns_devola "Разумеется."
    ns_devola "Культурное мероприятие всё-таки."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась, глядя на сестру."
    "Я подошёл и сел рядом, оставив достаточно места, чтобы не мешать Деволе держать гитару."
    "Скамейка немного скрипнула под моим весом."
    "Некоторое время я просто осматривался."
    "С эстрады площадь выглядела совсем иначе, чем днём."
    "Без толпы пионеров, постоянных разговоров и движения она казалась заметно просторнее."
    "Впрочем, сейчас моё внимание довольно быстро вернулось к девушкам."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Только давай сначала нормально настроим третью струну."
    "Девола опустила взгляд на гитару."
    $ ns_reveal_name('devola')
    ns_devola "Опять?"
    $ ns_reveal_name('popola')
    ns_popola "Немного низит."
    play sound "sound/sfx/guitar/e.ogg" noloop volume 0.18325676
    "Девола несколько раз дёрнула указанную струну, прислушиваясь к звуку."
    "Затем повернула колок и снова проверила."
    "На этот раз она сыграла несколько нот подряд."
    "Попола внимательно слушала, слегка наклонив голову."
    $ ns_reveal_name('devola')
    ns_devola "Теперь?"
    $ ns_reveal_name('popola')
    ns_popola "Теперь хорошо."
    "Девола удовлетворённо кивнула и провела пальцами по остальным струнам."
    "Я посмотрел на гитару."
    ns_semyon "Давно играешь?"
    "Девола подняла на меня глаза."
    $ ns_reveal_name('devola')
    ns_devola "Достаточно давно, чтобы не помнить, когда начала."
    ns_semyon "Самоучка?"
    "Она на мгновение задумалась, после чего посмотрела на Пополу."
    $ ns_reveal_name('devola')
    ns_devola "В основном."
    ns_devola "Но если что-нибудь звучит неправильно, у меня есть личный музыкальный критик."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Кто-то же должен говорить тебе, когда ты начинаешь играть слишком быстро."
    $ ns_reveal_name('devola')
    ns_devola "Это называется творческая интерпретация."
    $ ns_reveal_name('popola')
    ns_popola "Особенно когда я не успеваю за тобой петь."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась."
    ns_devola "Ну, не могу же я каждый раз играть одинаково."
    ns_popola "Можешь."
    ns_popola "Просто иногда забываешь об этом."
    "Я перевёл взгляд с одной сестры на другую."
    "Похоже, музыкальная критика здесь осуществляется на совершенно добровольной основе."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Но, судя по всему, весьма регулярно."
    "Девола снова посмотрела на гитару и легко провела пальцами по струнам."
    "Несколько нот прозвучали особенно чисто."
    ns_semyon "А ты сама на чём-нибудь играешь?"
    "Я обратился к Пополе."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_reserved_embarrassed',):
        show ns_ed_popola pioneer_reserved_embarrassed as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Она немного смутилась и посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Немного умею играть на гитаре."
    ns_popola "Но Девола справляется с этим гораздо лучше."
    $ ns_reveal_name('devola')
    ns_devola "Зато поёт она лучше меня."
    "Попола приоткрыла рот, собираясь что-то ответить."
    "Но Девола тут же подняла руку, останавливая её."
    $ ns_reveal_name('devola')
    ns_devola "Даже не начинай."
    ns_devola "Сегодня у нас свидетель."
    "Я посмотрел на обеих."
    ns_semyon "Свидетель пока не располагает достаточным количеством доказательств."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола довольно улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот сейчас и исправим."
    $ ns_reveal_name('devola')
    $ ns_reveal_name('popola')
    $ ns_reveal_name('devola')
    $ ns_reveal_name('popola')
    "Я откинулся на спинку скамейки."
    "Кажется, вечер обещает быть интересным."
    jump ns_ed_1_03196
