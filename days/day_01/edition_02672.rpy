# -*- coding: utf-8 -*-
label ns_ed_1_02672:
    pass
    $ save_name = "Сцена 4. Книга для цветовода"
    $ ns_d1_scene_name = "Сцена 4. Книга для цветовода"
    $ ns_v611_scene = "Сцена 4. Книга для цветовода"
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
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "По пути 6O достала из кармана несколько пакетиков с семенами."
    ns_semyon "Ты их с собой взяла?"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Ага."
    ns_sixo "Чтобы сразу показать 21O, какие цветы меня интересуют."
    "Она пересчитала пакетики и убрала их обратно."
    $ ns_reveal_name('sixo')
    ns_sixo "Надеюсь, у неё найдётся что-нибудь подходящее."
    "Добравшись до библиотеки, я поднялся на крыльцо и придержал дверь, пропуская девушку вперёд."
    hide ns_ed_frame
    $ ns_background('int_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_library_day')
    "21O сидела за столом и проверяла записи в нескольких читательских карточках."
    "Услышав, как открылась дверь, она подняла голову."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Добрый день."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Привет, 21O!"
    "Девушка подошла к столу и выложила перед ней пакетики."
    $ ns_reveal_name('sixo')
    ns_sixo "У тебя случайно нет книги про садовые цветы?"
    ns_sixo "Мне нужно кое-что уточнить."
    "21O отложила карточки и посмотрела на семена."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Что именно тебя интересует?"
    $ ns_reveal_name('sixo')
    ns_sixo "Хочу узнать, какие из них можно посадить в полутени."
    ns_sixo "А ещё желательно, чтобы они цвели в разное время."
    "21O взяла один из пакетиков и прочитала название."
    "Затем посмотрела на остальные."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Думаю, найдём."
    "Она поднялась из-за стола и направилась к стеллажам."
    "6O собрала семена и поспешила следом."
    "Я тоже решил присоединиться к поискам."
    "21O остановилась возле одной из полок и провела взглядом по корешкам книг."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Здесь у нас общая ботаника."
    ns_twentyone "Садоводство должно быть немного ниже."
    "Она присела и вытащила довольно толстую книгу."
    "Пролистав оглавление, 21O протянула её 6O."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Посмотри пока эту."
    "Девушка приняла книгу и с интересом осмотрела обложку."
    $ ns_reveal_name('sixo')
    ns_sixo "Ого, какая большая!"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Там не только цветы."
    ns_twentyone "Есть отдельные разделы по декоративным растениям, кустарникам и уходу за почвой."
    "6O раскрыла оглавление и начала искать нужный раздел."
    "Пока она этим занималась, 21O достала с соседней полки ещё одну книгу."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А вот эта уже непосредственно о цветоводстве."
    "6O подняла голову."
    $ ns_reveal_name('sixo')
    ns_sixo "Можно обе посмотреть?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Разумеется."
    ns_twentyone "Только за столом."
    ns_twentyone "Здесь неудобно."
    "Она передала девушке вторую книгу."
    "Мы вернулись к столу для читателей, где 6O разложила обе книги и свои пакетики."
    "21O придвинула к ней свободный стул."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Начни с указателя в конце."
    ns_twentyone "Так будет быстрее."
    "6O открыла одну из книг с последних страниц."
    $ ns_reveal_name('sixo')
    ns_sixo "Так…"
    ns_sixo "Астры, анютины глазки…"
    "Она нашла нужное название и принялась перелистывать страницы."
    "Я сел рядом и посмотрел на иллюстрации."
    "На одной из них были изображены цветы разных оттенков."
    "6O приложила к странице соответствующий пакетик."
    $ ns_reveal_name('sixo')
    ns_sixo "Вот они!"
    "21O наклонилась над книгой и указала на небольшой абзац под иллюстрацией."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Здесь как раз написано про освещение."
    "6O внимательно прочитала указанный текст."
    $ ns_reveal_name('sixo')
    ns_sixo "Значит, небольшая тень им не помешает?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Судя по описанию, нет."
    "Девушка посмотрела на остальные пакетики."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда, может быть, их и посажу с той стороны."
    "Она достала из кармана небольшой блокнот и карандаш, после чего записала название растения и номер страницы."
    "Я наблюдал за ней, пока она искала следующее название."
    "У человека уже собственная документация по клумбам имеется."
    "21O, убедившись, что 6O разобралась с указателем, повернулась ко мне."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Кстати, Семён."
    ns_twentyone "Ты уже начал читать книгу, которую взял утром?"
label ns_ed_1_02733:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 0):
        jump ns_ed_1_02744
    ns_semyon "Пока нет."
    ns_semyon "Оставил в домике, а потом так и не добрался до неё."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Понятно."
    ns_twentyone "А я думала, мы сможем продолжить утренний разговор."
    "Я вспомнил наше обсуждение путешествий во времени."
    ns_semyon "Тебе самой интересна эта тема?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "В определённой степени."
    ns_twentyone "Любопытно, как авторы пытаются объяснить явления, существование которых ещё не доказано."
    "Она посмотрела на книжные полки."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Особенно если учитывать, когда были написаны некоторые произведения."
    ns_semyon "Тогда постараюсь сегодня начать."
    ns_semyon "Будет хотя бы что обсуждать."
    "21O кивнула."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Интересно будет узнать твоё мнение."
    jump ns_ed_1_02755
label ns_ed_1_02744:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 1):
        jump ns_ed_1_02755
    ns_semyon "Пока не успел."
    ns_semyon "Сегодня как-то неожиданно много дел появилось."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Ничего страшного."
    ns_twentyone "Времени до окончания смены достаточно."
    "Я вспомнил разговор с соседом на площади."
    ns_semyon "Кстати, 9S заинтересовался этой книгой."
    ns_semyon "Попросил дать ему почитать, когда закончу."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Неудивительно."
    ns_twentyone "Там достаточно подробно описываются различные технические процессы."
    ns_semyon "Вот и я подумал, что ему понравится."
    "21O ненадолго задумалась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Если он захочет взять её после тебя, пусть зайдёт."
    ns_twentyone "Переоформлю на его карточку."
    ns_semyon "Хорошо, передам."
    "Она кивнула и вернулась к просмотру книг, лежавших на столе."
label ns_ed_1_02755:
    pass
    "Тем временем 6O добралась до следующей страницы и придвинула книгу ближе к нам."
    $ ns_reveal_name('sixo')
    ns_sixo "Смотрите, какие красивые!"
    "На иллюстрации была изображена целая группа разноцветных астр."
    "Девушка несколько секунд рассматривала их, после чего повернулась к 21O."
    $ ns_reveal_name('sixo')
    ns_sixo "А тебе какие больше нравятся?"
    "21O наклонилась над страницей."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Вот эти."
    "Она указала на цветы насыщенного фиолетового оттенка."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда?"
    ns_sixo "Мне тоже нравятся фиолетовые!"
    ns_sixo "Хотя белые тоже красивые."
    ns_sixo "А если посадить их рядом…"
    "6O придвинула к себе блокнот и принялась рисовать несколько кружков."
    "Я посмотрел на рисунок."
    ns_semyon "Это что, план клумбы?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ага!"
    ns_sixo "Вот здесь будут белые, а здесь фиолетовые."
    ns_sixo "Только нужно ещё посмотреть, сколько места между ними оставлять."
    "21O указала карандашом на строчку в книге."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Расстояние здесь указано."
    "6O внимательно прочитала её и перерисовала кружки, оставив между ними больше места."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда примерно вот так."
    "Я наклонил голову, рассматривая получившуюся схему."
    ns_semyon "Серьёзный подход."
    $ ns_reveal_name('sixo')
    ns_sixo "Конечно!"
    ns_sixo "Иначе потом окажется, что все цветы выросли в одном углу, а другой остался пустым."
    "Она ещё немного поправила рисунок и повернула блокнот к нам."
    $ ns_reveal_name('sixo')
    ns_sixo "Ну как?"
    "21O посмотрела на схему."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Вполне неплохо."
    ns_twentyone "Только сначала убедись, что тебе хватит семян."
    "6O посмотрела на пакетики."
    $ ns_reveal_name('sixo')
    ns_sixo "Точно…"
    "Она разложила их возле блокнота и начала сверять названия со своими записями."
    "Я невольно улыбнулся."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Судя по всему, завтра возле клумбы опять будет чем заняться."
    jump ns_ed_1_02785
