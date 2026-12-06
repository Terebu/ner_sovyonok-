# -*- coding: utf-8 -*-
label ns_ed_3_00459:
    pass
    $ save_name = "D3-01D — Дорога, которой пока не ходят"
    $ ns_d1_scene_name = "D3-01D — Дорога, которой пока не ходят"
    $ ns_v611_scene = "D3-01D"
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
    $ ns_background('ext_ns_d3_bg01_forest_bypass_clear', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Белая подошла к началу тропинки и посмотрела на деревья по обеим сторонам."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Здесь можно натянуть верёвку."
    ns_white "И повесить предупреждение, чтобы никто не решил пройти под ней."
    "Она указала на два дерева, между которыми начинался обход."
    $ ns_reveal_name('white')
    ns_white "Основную дорожку при этом не трогаем."
    "Со спортивной площадки вышли двое пионеров."
    "Один нёс баскетбольный мяч, а второй на ходу поправлял галстук."
    "Белая обратилась к ним."
    $ ns_reveal_name('white')
    ns_white "Ребята, подойдите, пожалуйста."
    "Пионеры остановились и направились к нам."
    $ ns_reveal_name('white')
    ns_white "Вы сейчас на площадке занимаетесь?"
    ns_edition_voice_2 "Да."
    ns_edition_voice_2 "Мы за водой собирались сходить."
    "Белая указала на начало тропинки."
    $ ns_reveal_name('white')
    ns_white "Нужно временно закрыть этот проход."
    ns_white "В хозяйственном сарае есть верёвка."
    ns_white "Сможете принести её, когда вернётесь?"
    "Парень с мячом посмотрел на товарища."
    ns_edition_voice_2 "Да, конечно."
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Попросите кого-нибудь из дежурных помочь вам закрепить её между этими деревьями."
    ns_white "Пока верёвки нет, предупредите остальных на площадке, чтобы сюда не сворачивали."
    ns_edition_voice_2 "А что там?"
    "Белая посмотрела на тропинку."
    $ ns_reveal_name('white')
    ns_white "Есть участок, который нужно проверить."
    ns_white "До окончания проверки будем пользоваться обычной аллеей."
    "Парень перевёл взгляд на дорогу, ведущую к площади."
    ns_edition_voice_2 "Понятно."
    ns_edition_voice_2 "Тогда через площадь пойдём."
    $ ns_reveal_name('white')
    ns_white "Спасибо."
    "Пионеры направились по основной дорожке."
    "Я посмотрел на деревья, между которыми вскоре должна была появиться верёвка."
    ns_semyon "Главное, чтобы после этого всем не стало ещё интереснее, что там находится."
    "Белая обернулась ко мне."
    $ ns_reveal_name('white')
    ns_white "Поэтому и нужно объяснить, что проход закрыт временно."
    ns_white "Без лишних подробностей, но и без выдуманных причин."
    ns_semyon "Ну да."
    ns_semyon "А то к обеду уже будут рассказывать, что за спортивной площадкой медведя видели."
    "9S рассмеялся."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Причём каждый будет утверждать, что видел его лично."
    "Белая улыбнулась и направилась к основной аллее."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('white')
    ns_white "Пойдёмте."
    ns_white "Нужно ещё кое с кем поговорить."
    "Мы с 9S последовали за ней."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "На площади несколько пионеров занимались уборкой."
    "Возле информационной доски стояла 2B с листом бумаги в руках."
    "Она что-то объясняла девушке с метлой, указывая на противоположную сторону площади."
    "Заметив Белую, 2B закончила разговор, передала девушке лист и направилась к нам."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Командир, утренние поручения распределены."
    ns_twob "Дежурные у столовой уже сменились."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "У меня к тебе ещё одна просьба."
    "2B остановилась перед нами."
    "Белая повернулась в сторону аллеи, по которой мы только что пришли."
    $ ns_reveal_name('white')
    ns_white "Короткий проход за спортивной площадкой временно закрываем."
    ns_white "Двое пионеров принесут верёвку из хозяйственного сарая."
    ns_white "Нужно проверить, чтобы её закрепили именно у входа на тропинку, не загораживая основную дорогу."
    $ ns_reveal_name('twob')
    ns_twob "Что произошло?"
    $ ns_reveal_name('white')
    ns_white "Обнаружили неизвестный участок покрытия среди деревьев."
    ns_white "Пока неясно, что там находится."
    ns_white "До проверки никого туда не отправляем."
    "2B посмотрела на нас с 9S."
    $ ns_reveal_name('twob')
    ns_twob "Кто-нибудь подходил близко?"
    ns_semyon "Нет."
    ns_semyon "Посмотрели с тропинки и вернулись."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Тогда проверю оба входа на обход."
    "Белая указала на информационную доску."
    $ ns_reveal_name('white')
    ns_white "И понадобится небольшое объявление."
    ns_white "Чтобы люди знали, какой именно проход закрыт."
    "Как раз в этот момент со стороны библиотеки показалась 21O."
    "Она несла несколько листов бумаги и направлялась к доске."
    "Увидев нас, девушка изменила направление и подошла ближе."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Доброе утро."
    ns_twentyone "Белая, я принесла объявление о вечерних чтениях."
    ns_twentyone "Хотела уточнить место, прежде чем вывешивать."
    $ ns_reveal_name('white')
    ns_white "Как раз вовремя."
    "Командующая посмотрела на листы в её руках."
    $ ns_reveal_name('white')
    ns_white "У нас небольшое изменение в распорядке передвижения по лагерю."
    ns_white "Нужно добавить отдельное предупреждение о закрытии короткой тропинки за спортивной площадкой."
    "21O достала из стопки чистый лист."
    $ ns_reveal_name('twentyone')
    ns_twentyone "На какой срок?"
    $ ns_reveal_name('white')
    ns_white "Пока до окончания проверки."
    ns_white "Точную дату указывать не будем."
    "Девушка положила чистый лист поверх остальных."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Остальные дорожки открыты?"
    $ ns_reveal_name('white')
    ns_white "Да."
    ns_white "Только к лодочной и непосредственно к воде пока ходим вдвоём."
    ns_white "Купание и прогулки по территории полностью не отменяем."
    "Я посмотрел в сторону дорожки, ведущей к пляжу."
    ns_semyon "А это тоже из-за того, что мы увидели за площадкой?"
    "Белая повернулась ко мне."
    $ ns_reveal_name('white')
    ns_white "Пока не знаем, ограничивается ли всё одним участком."
    ns_white "Возле воды лучше не оставаться одному, если возникнет что-нибудь непредвиденное."
    "Она снова обратилась к 21O."
    $ ns_reveal_name('white')
    ns_white "Подчеркни, что речь идёт именно о временной мере."
    ns_white "Не нужно создавать впечатление, будто весь лагерь закрыт."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Поняла."
    "Девушка придержала листы рукой и посмотрела на объявление о чтениях."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда вечернюю программу оставляем?"
    $ ns_reveal_name('white')
    ns_white "Да."
    ns_white "И чтения, и музыку."
    "21O развернула принесённое объявление."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Я собиралась вынести несколько книг к эстраде заранее."
    ns_twentyone "Чтобы желающие могли посмотреть, что будем читать."
    "Белая взглянула на небо."
    $ ns_reveal_name('white')
    ns_white "Если понадобится оставить книги до вечера, договорись с 9S. Под навесом мастерской они будут в порядке."
    ns_white "А перед чтениями перенесёте их к эстраде."
    "21O посмотрела на нашего соседа."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Там найдётся свободное место?"
    "9S задумался."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Возле стены есть свободный стол."
    ns_nines "Только лучше не ставить книги рядом с инструментами."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Разумеется."
    ns_twentyone "Принесу их позже."
    "Она отделила чистый лист от объявления и направилась к информационной доске, где можно было спокойно подготовить дополнительную запись."
    "9S достал из кармана блокнот."
    $ ns_reveal_name('nines')
    ns_nines "Кстати, Белая, ещё насчёт того звука."
    "Командующая повернулась к нему."
    "Сосед открыл страницу с нарисованной схемой тропинки."
    "Рядом с обозначением поворота он успел оставить короткую запись о двух щелчках."
    $ ns_reveal_name('nines')
    ns_nines "Семён, ты первый услышал ещё до того, как я поднял голову?"
    "Я посмотрел на схему."
    ns_semyon "Да."
    ns_semyon "Ты тогда ещё возле сосны что-то записывал."
    ns_semyon "Потом через несколько секунд щёлкнуло снова."
    "9S указал карандашом на свою пометку."
    $ ns_reveal_name('nines')
    ns_nines "Второй я хорошо слышал."
    ns_nines "Короткий, почти такой же, как первый?"
    ns_semyon "По-моему, да."
    "Он добавил несколько слов возле записи."
    $ ns_reveal_name('nines')
    ns_nines "Значит, звук прозвучал дважды."
    ns_nines "Но точного промежутка между щелчками мы не знаем."
    "2B наклонилась, рассматривая схему."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Источник звука не увидели?"
    $ ns_reveal_name('nines')
    ns_nines "Нет."
    ns_nines "И определить, связан ли он с найденной пластинкой, пока невозможно."
    "Он посмотрел на Белую."
    $ ns_reveal_name('nines')
    ns_nines "Саму пластинку мы вчера никуда не подключали."
    ns_nines "Сегодня тоже только место осмотрели."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Пока она останется у меня."
    "9S перелистнул блокнот на чистую страницу."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Можно позже отдельно посмотреть её в мастерской."
    ns_nines "Там освещение получше и есть увеличительное стекло."
    ns_nines "Возможно, удастся рассмотреть какие-нибудь детали, которых вчера не заметили."
    $ ns_reveal_name('white')
    ns_white "Обсудим это позже."
    ns_white "Пока ограничимся осмотром, без подключения."
    $ ns_reveal_name('nines')
    ns_nines "Конечно."
    "Он записал предложенный вариант проверки."
    "Я заглянул в блокнот."
    ns_semyon "А если окажется, что это действительно какая-нибудь старая деталь?"
    "9S пожал плечами."
    $ ns_reveal_name('nines')
    ns_nines "Тогда, может быть, узнаем, от чего она."
    ns_nines "Но пока даже этого обещать не могу."
    ns_semyon "Ладно."
    ns_semyon "Будем считать, что наша экскурсия добавила больше вопросов, чем ответов."
    "Белая посмотрела на часы."
    $ ns_reveal_name('white')
    ns_white "На этом пока остановимся."
    ns_white "У каждого ещё есть свои дела."
    "2B поправила галстук."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Тогда сначала проверю проходы, потом займусь подготовкой эстрады."
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Стулья для вечерних чтений оставьте там."
    ns_white "Не нужно переносить их туда-сюда без необходимости."
    "2B отправилась в сторону спортивной площадки."
    "9S закрыл блокнот и убрал его вместе с карандашом в карман."
    $ ns_reveal_name('nines')
    ns_nines "Я тогда в мастерскую пойду."
    ns_nines "Освобожу стол для книг."
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    "Он повернулся ко мне."
    $ ns_reveal_name('nines')
    ns_nines "Семён, увидимся позже!"
    ns_semyon "Давай."
    "Я проводил его взглядом."
    "Белая тем временем подошла к информационной доске, возле которой 21O уже начала составлять текст предупреждения."
    "Я остался стоять посреди площади."
    "Так."
    "Девятка ушёл заниматься своими делами, 2B отправилась проверять тропинку, а я, получается, свободен."
    "Причём сегодня даже успел позавтракать."
    "Неплохое начало дня."
    "Я уже собирался прогуляться по лагерю, когда заметил возле края площади знакомую пионерку."
    "Она держала деревянный стул за спинку и разговаривала с товарищем, который нёс ещё один."
    ns_edition_voice_3 "Эти тоже к эстраде?"
    ns_edition_voice_2 "Да."
    ns_edition_voice_2 "Там сказали ещё несколько поставить."
    "Девушка перехватила стул обеими руками и направилась к аллее."
    "Возле скамейки остался ещё один."
    "Я посмотрел в сторону эстрады."
    "Всё равно пока никуда конкретно идти не собирался."
    ns_semyon "Слушайте, а этот тоже туда?"
    "Пионер остановился и обернулся."
    ns_edition_voice_2 "Да."
    ns_edition_voice_2 "Сейчас за ним вернусь."
    "Я подошёл к оставшемуся стулу и взялся за спинку."
    ns_semyon "Да не надо."
    ns_semyon "Я донесу."
    ns_edition_voice_2 "О, спасибо!"
    "Он поправил свой стул и продолжил путь."
    "Я приподнял оставшийся над землёй и пошёл следом."
    "Один стул, Семён."
    "Всего один стул."
    "Главное — не начинать составлять списки."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Добравшись до площадки, я увидел, как девушка ставит принесённый стул возле боковой части сцены."
    ns_semyon "Сюда же?"
    "Она посмотрела на свободное место рядом со своим стулом."
    ns_edition_voice_3 "Да, сюда."
    ns_edition_voice_3 "Только проход к ступенькам оставь."
    "Я обошёл край зрительского ряда и поставил стул рядом с остальными, спинкой к стене."
    "Затем отошёл на шаг, убедившись, что он не мешает проходить к сцене."
    ns_semyon "Вот."
    ns_semyon "Теперь на одного сидячего зрителя больше."
    ns_edition_voice_3 "Спасибо, Семён!"
    "Я выпрямился и отряхнул ладони."
    "Ну вот."
    "Первое полезное дело после завтрака выполнено."
    jump ns_ed_3_00621
