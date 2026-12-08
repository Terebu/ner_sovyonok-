# -*- coding: utf-8 -*-
label ns_ed_1_01496:
    pass
    $ save_name = "Сцена 4. Испытание громкоговорителя"
    $ ns_d1_scene_name = "Сцена 4. Испытание громкоговорителя"
    $ ns_v611_scene = "Сцена 4. Испытание громкоговорителя"
    # Музыкальный акцент: Проверка громкоговорителя: слушаем происходящее, а не музыку.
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
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "К площади я вернулся по той же дорожке, которой совсем недавно шёл в библиотеку."
    "Книга лежала под мышкой."
    "Я придерживал её рукой, чтобы не выронить на ходу, и размышлял, с чего начать чтение."
    "Впрочем, до обеда времени оставалось достаточно, так что торопиться было незачем."
    "Едва я вышел на площадь, как заметил знакомую беловолосую фигуру."
    "Возле громкоговорителя стоял 9S. Рядом с ним находилась 2B, державшая в руках небольшой лист бумаги."
    "У ног моего соседа лежал раскрытый ящик с инструментами."
    "Похоже, работа шла полным ходом."
    "Я подошёл ближе."
    ns_semyon "Ну что, нашли неисправность?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S поднял голову и приветливо улыбнулся."
    show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Похоже, да."
    ns_nines "Контакт в соединительной коробке ослаб."
    "Он указал на небольшой распределительный щиток."
    $ ns_reveal_name('nines')
    ns_nines "Уже закрепил."
    ns_nines "Теперь нужно проверить."
    ns_semyon "То есть дело оказалось не таким серьёзным?"
    ns_nines "Пока не знаю."
    ns_nines "Сначала проверим, а там будет видно."
    "Он присел возле ящика, убрал отвёртку и закрыл крышку соединительной коробки."
    "2B посмотрела на него."
    show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at ns_middle(0.28)
    show ns_ed_twob pioneer_clipboard_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Готов?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Можно включать."
    "Она отошла на несколько шагов и обратилась к стоявшему неподалёку дежурному пионеру."
    $ ns_reveal_name('twob')
    ns_twob "Передай командующей, что можно подавать пробный сигнал."
    "Пионер кивнул и направился по аллее в сторону домика Белой."
    "9S выпрямился, поднял ящик с инструментами и наконец обратил внимание на книгу, которую я держал под мышкой."
    $ ns_reveal_name('nines')
    ns_nines "Ты в библиотеке был?"
    ns_semyon "Ага."
    ns_semyon "Познакомился с 21O."
    $ ns_reveal_name('nines')
    ns_nines "Что взял?"
    "Я повернул книгу обложкой к нему."
label ns_ed_1_01522:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 0):
        jump ns_ed_1_01527
    $ ns_reveal_name('nines')
    ns_nines "О!"
    ns_nines "А там объясняется, как она работает?"
    ns_semyon "Не знаю."
    ns_semyon "Ещё не начал читать."
    "9S заинтересованно посмотрел на обложку."
    $ ns_reveal_name('nines')
    ns_nines "Потом расскажешь?"
    ns_nines "Мне интересно, как автор это себе представлял."
    ns_semyon "Хорошо."
    jump ns_ed_1_01532
label ns_ed_1_01527:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 1):
        jump ns_ed_1_01532
    $ ns_reveal_name('nines')
    ns_nines "Про необитаемый остров?"
    ns_semyon "Да."
    ns_semyon "Насколько помню, герои там много чего сооружают своими руками."
    "9S заметно оживился."
    $ ns_reveal_name('nines')
    ns_nines "Вот это интересно."
    ns_nines "Дашь потом почитать?"
    ns_semyon "Без проблем."
label ns_ed_1_01532:
    pass
    "Мы ещё немного постояли возле ящика с инструментами."
    "9S выглядел довольным проделанной работой, хотя, судя по всему, окончательно расслабляться пока не собирался."
    "Он то поглядывал на громкоговоритель, то проверял содержимое ящика."
    "2B тем временем несколько раз посмотрела в сторону домика командующей."
    "Видимо, ожидала подтверждения."
    "Наконец над нашими головами что-то щёлкнуло."
    play sound "sound/sfx/radio_squelch_2.ogg" noloop volume 0.18205915
    "Следом послышался неприятный треск."
    "Я невольно поднял голову."
    "Из громкоговорителя донеслось шипение, словно кто-то пытался настроить старый радиоприёмник."
    "На мгновение звук стал громче, потом снова стих."
    "Даже птицы на ближайших деревьях будто притихли."
    "А затем раздался голос."
    ns_edition_announcement "Проверка связи."
    ns_edition_announcement "Раз, два, три."
    "Голос звучал достаточно отчётливо."
    "Я посмотрел на 9S."
    "Тот внимательно прислушивался, слегка наклонив голову."
    ns_edition_announcement "Проверка на повышенной громкости."
    ns_edition_announcement "Раз, два, три."
    "Громкость заметно увеличилась."
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_white pioneer_idle_neutral as ns_d1_white at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    "Теперь голос Белой разносился по всей площади, но никаких посторонних тресков или неприятных помех я не услышал."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S довольно улыбнулся."
    show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Вот теперь нормально!"
    "Он посмотрел на соединительную коробку, словно хотел убедиться, что проблема действительно устранена."
    if renpy.showing('ns_d1_twob') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twob') != ('pioneer_clipboard_neutral',):
        show ns_ed_twob pioneer_clipboard_neutral as ns_d1_twob at renpy.get_at_list('ns_d1_twob')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "2B прислушалась к последним словам Белой и сделала пометку в своём листе."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Неисправность устранена."
    "Она повернулась к 9S."
    $ ns_reveal_name('twob')
    ns_twob "Благодарю за работу."
    $ ns_reveal_name('nines')
    ns_nines "Да ничего сложного."
    "Он закрыл ящик с инструментами и поднял его."
    $ ns_reveal_name('nines')
    ns_nines "Тогда я в клуб."
    ns_nines "Приёмник ещё надо закончить."
    ns_semyon "Удачи."
    ns_nines "Спасибо!"
    $ ns_reveal_name('nines')
    ns_nines "Увидимся за обедом?"
    ns_semyon "Ага."
    "Он направился по дорожке в сторону технического клуба."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил его взглядом."
    "Похоже, мой сосед действительно не собирался оставлять неисправные вещи без внимания."
    "Сначала радиоприёмник, потом громкоговоритель."
    "Если так пойдёт дальше, к концу смены ему можно будет поручить ремонт всего лагеря."
    "Впрочем, судя по его энтузиазму, он вряд ли станет возражать."
    hide ns_d1_nines
    hide ns_d1_twob
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я повернулся к 2B."
    "Она внимательно изучала оставшиеся записи в своём листе."
    ns_semyon "У тебя ещё много дел?"
    "2B подняла голову."
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Нужно проверить спортивную площадку, затем передать командующей результаты утреннего обхода."
    ns_semyon "И каждый день так?"
    $ ns_reveal_name('twob')
    ns_twob "В зависимости от необходимости."
    ns_semyon "А когда отдыхаешь?"
    if renpy.showing('ns_d1_twob') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twob') != ('pioneer_arms_crossed_thoughtful',):
        show ns_ed_twob pioneer_arms_crossed_thoughtful as ns_d1_twob at renpy.get_at_list('ns_d1_twob')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "2B ненадолго задумалась."
    $ ns_reveal_name('twob')
    ns_twob "Когда заканчиваю работу."
    "Я посмотрел на неё."
    ns_semyon "Удобный график."
    "Она перевела на меня взгляд, но отвечать на замечание не стала."
    "Вместо этого её внимание привлекла клумба на противоположной стороне площади."
    "Там появилась 6O."
    "Она пыталась одновременно удерживать небольшую лейку и пакет, содержимое которого, судя по форме, было довольно хрупким."
    "Заметив нас, девушка остановилась и приветливо помахала рукой."
    show ns_ed_twob pioneer_arms_crossed_thoughtful as ns_d1_twob at ns_middle(0.28)
    show ns_ed_sixo pioneer_idle_neutral as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "2B!"
    ns_sixo "У тебя есть минутка?"
    $ ns_reveal_name('twob')
    ns_twob "Что случилось?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ничего!"
    ns_sixo "Мне просто нужно твоё мнение."
    "Она поставила лейку возле клумбы и раскрыла пакет."
    "Внутри лежали несколько небольших пакетиков с семенами."
    "6O достала их и разложила перед собой."
    $ ns_reveal_name('sixo')
    ns_sixo "Смотри!"
    ns_sixo "Как думаешь, какие лучше посадить здесь?"
    "2B подошла к ней и посмотрела на предложенные пакетики."
    "Я остался немного в стороне, наблюдая за происходящим."
    "2B внимательно изучила изображения цветов."
    $ ns_reveal_name('twob')
    ns_twob "Какие из них лучше растут на солнце?"
    "6O немного растерялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Ну…"
    ns_sixo "Я вообще-то спрашивала, какие тебе больше нравятся."
    "2B снова посмотрела на пакетики."
    "На этот раз уже не пытаясь оценивать условия выращивания, она указала на один из них."
    $ ns_reveal_name('twob')
    ns_twob "Эти."
    "6O просияла."
    $ ns_reveal_name('sixo')
    ns_sixo "Мне тоже!"
    "Она аккуратно убрала семена обратно в пакет."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо!"
    $ ns_reveal_name('twob')
    ns_twob "Не за что."
    ns_twob "Только полив до обеда закончи."
    $ ns_reveal_name('sixo')
    ns_sixo "Конечно!"
    "Я невольно задержал на них взгляд."
    "Утром 2B показалась мне девушкой, с которой даже обычное знакомство превращалось в собеседование."
    "Сдержанная, серьёзная, с таким выражением лица, будто в любой момент собиралась потребовать от меня отчёт о проделанной работе."
    "А сейчас она совершенно спокойно стояла возле клумбы и выбирала цветы вместе с подругой."
    "Причём не просто соглашалась со всем подряд, а действительно пыталась помочь."
    "Вот это поворот."
    "Я посмотрел на 2B ещё раз."
    "Возможно, я просто не с той стороны начал знакомство?"
    "В конце концов, если человек постоянно занят работой, это ещё не означает, что он не умеет отдыхать или общаться."
    "Просто у каждого свой способ проводить свободное время."
    "2B посмотрела на часы."
    $ ns_reveal_name('twob')
    ns_twob "Мне пора."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    ns_sixo "Увидимся!"
    "2B коротко кивнула и направилась в сторону спортивной площадки."
    hide ns_d1_twob
    show ns_ed_sixo as ns_d1_sixo at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Похоже, проверка громкоговорителя закончилась, но остальные пункты её утреннего обхода ещё оставались невыполненными."
    "Я проводил её взглядом."
    hide ns_d1_twob
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Затем 6O повернулась ко мне."
    show ns_ed_sixo pioneer_idle_neutral as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Ой, Семён!"
    ns_sixo "Ты уже в библиотеку сходил?"
    ns_semyon "Да."
    ns_semyon "Решил взять что-нибудь на вечер."
    "Она посмотрела на книгу у меня под мышкой."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошая идея!"
    ns_sixo "Я тоже хотела зайти к 21O. Мне нужна книга про садовые растения."
    ns_semyon "Решила расширить свои знания?"
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O улыбнулась."
    ns_sixo "Ну, я же хочу, чтобы цветы хорошо росли."
    ns_sixo "А для этого нужно знать, как за ними ухаживать."
    "Она посмотрела на клумбу."
    "На земле ещё оставались небольшие свободные участки, а рядом стояла лейка."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда, сначала нужно закончить здесь."
    ns_semyon "Тогда не буду отвлекать."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    ns_sixo "Увидимся за обедом!"
    ns_semyon "Договорились."
    "Она взяла лейку и вернулась к цветам."
    "Я ещё немного постоял, наблюдая за тем, как девушка осторожно поливает землю возле растений."
    "Судя по её отношению к клумбе, это занятие доставляло ей настоящее удовольствие."
    "Причём, похоже, гораздо большее, чем некоторым людям доставляли обязательные лагерные мероприятия."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я поправил книгу под мышкой и посмотрел на площадь."
    "Громкоговоритель больше не издавал посторонних звуков."
    "9S уже скрылся за деревьями, 2B отправилась проверять спортивную площадку, а 6O вернулась к своим цветам."
    "Каждый занимался чем-то своим."
    "И никто почему-то не собирался искать мне работу."
    "Что ж, пожалуй, пора и мне найти себе занятие."
    "До домика я добрался довольно быстро."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    jump ns_ed_1_01619
