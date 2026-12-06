# -*- coding: utf-8 -*-
label ns_ed_1_01496:
    pass
    $ save_name = "Сцена 4. Испытание громкоговорителя"
    $ ns_d1_scene_name = "Сцена 4. Испытание громкоговорителя"
    $ ns_v611_scene = "Сцена 4. Испытание громкоговорителя"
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
    "Возвращаясь через площадь, я заметил 9S."
    "Рядом с ним стояла 2B, державшая небольшой лист бумаги."
    "Возле 9S лежал раскрытый ящик с инструментами."
    "Я подошёл к ним."
    ns_semyon "Ну что, нашли неисправность?"
    "9S поднял голову."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Похоже, да."
    ns_nines "Контакт в соединительной коробке ослаб."
    "Он показал мне небольшой распределительный щиток."
    $ ns_reveal_name('nines')
    ns_nines "Уже закрепил."
    ns_nines "Теперь нужно проверить."
    "2B посмотрела на него."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Готов?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Можно включать."
    "2B отошла на несколько шагов, чтобы обратиться к стоявшему неподалёку дежурному пионеру."
    $ ns_reveal_name('twob')
    ns_twob "Передай командующей, что можно подавать пробный сигнал."
    "Пионер кивнул и направился по аллее к домику Белой."
    "9S тем временем закрыл соединительную коробку и убрал отвёртку в ящик."
    "Заметив книгу у меня под мышкой, он заинтересованно наклонил голову."
    $ ns_reveal_name('nines')
    ns_nines "Ты в библиотеке был?"
    ns_semyon "Ага."
    ns_semyon "Познакомился с 21O."
    $ ns_reveal_name('nines')
    ns_nines "Что взял?"
    "Я показал ему обложку."
label ns_ed_1_01522:
    pass
    if not (ns_edition_flags.get('day1_book', -1) == 0):
        jump ns_ed_1_01527
    $ ns_reveal_name('nines')
    ns_nines "О!"
    ns_nines "А там объясняется, как она работает?"
    ns_semyon "Не знаю."
    ns_semyon "Ещё не начал читать."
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
    $ ns_reveal_name('nines')
    ns_nines "Вот это интересно."
    ns_nines "Дашь потом почитать?"
    ns_semyon "Без проблем."
label ns_ed_1_01532:
    pass
    "Мы ещё немного постояли возле ящика с инструментами."
    "2B время от времени поглядывала в сторону домика командующей."
    "Наконец громкоговоритель щёлкнул."
    ns_edition_announcement "Проверка связи."
    ns_edition_announcement "Раз, два, три."
    "9S поднял голову."
    "Голос Белой звучал достаточно отчётливо."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Проверка на повышенной громкости."
    ns_white "Раз, два, три."
    "На этот раз голос стал значительно громче, но постороннего треска я не услышал."
    "9S довольно улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Вот теперь нормально!"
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
    "2B кивнула."
    "9S посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Увидимся за обедом?"
    ns_semyon "Ага."
    "Он направился к техническому клубу."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я посмотрел на 2B."
    "Она внимательно изучала оставшиеся записи в листе."
    ns_semyon "У тебя ещё много дел?"
    "2B подняла голову."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Нужно проверить спортивную площадку, затем передать командующей результаты утреннего обхода."
    ns_semyon "И каждый день так?"
    $ ns_reveal_name('twob')
    ns_twob "В зависимости от необходимости."
    ns_semyon "А когда отдыхаешь?"
    "2B ненадолго задумалась."
    $ ns_reveal_name('twob')
    ns_twob "Когда заканчиваю работу."
    ns_semyon "Удобный график."
    "Она посмотрела на меня, но отвечать на замечание не стала."
    "Вместо этого её внимание привлекла клумба на противоположной стороне площади."
    "Там появилась 6O, которая пыталась одновременно нести лейку и небольшой пакет."
    "Заметив нас, она остановилась."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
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
    "Внутри лежали несколько пакетиков с семенами."
    $ ns_reveal_name('sixo')
    ns_sixo "Смотри!"
    ns_sixo "Как думаешь, какие лучше посадить здесь?"
    "2B подошла к ней и посмотрела на предложенные пакетики."
    $ ns_reveal_name('twob')
    ns_twob "Какие из них лучше растут на солнце?"
    "6O немного растерялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Ну…"
    ns_sixo "Я вообще-то спрашивала, какие тебе больше нравятся."
    "2B ещё раз посмотрела на изображения цветов."
    "Затем указала на один из пакетиков."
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
    "Утром 2B показалась мне девушкой, с которой даже обычное знакомство превращалось в собеседование."
    "А сейчас она совершенно спокойно стояла возле клумбы и выбирала цветы вместе с подругой."
    "Может, я просто не с той стороны начал знакомство?"
    "2B посмотрела на часы."
    $ ns_reveal_name('twob')
    ns_twob "Мне пора."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо."
    ns_sixo "Увидимся!"
    "2B направилась в сторону спортивной площадки."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "6O повернулась ко мне."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Ой, Семён!"
    ns_sixo "Ты уже в библиотеку сходил?"
    ns_semyon "Да."
    ns_semyon "Решил взять что-нибудь на вечер."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошая идея!"
    ns_sixo "Я тоже хотела зайти к 21O. Мне нужна книга про садовые растения."
    "Она посмотрела на лейку, затем на клумбу."
    $ ns_reveal_name('sixo')
    ns_sixo "Но сначала нужно закончить здесь."
    ns_semyon "Тогда не буду отвлекать."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    ns_sixo "Увидимся за обедом!"
    "Она взяла лейку и вернулась к цветам."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я посмотрел на часы."
    "До обеда оставалось ещё достаточно времени."
    "Можно было вернуться в домик, начать читать или ещё немного погулять."
    "По крайней мере, теперь я представлял, кто населяет этот лагерь."
    "И, что гораздо важнее, чем эти люди занимаются."
    "Хотя нормальных имён здесь явно недостаёт."
    "Я поправил книгу под мышкой и направился к жилым домикам."
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    jump ns_ed_1_01619
