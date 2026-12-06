# -*- coding: utf-8 -*-
label ns_ed_1_01919:
    pass
    $ save_name = "Сцена 3. Музыка из старой коробки"
    $ ns_d1_scene_name = "Сцена 3. Музыка из старой коробки"
    $ ns_v611_scene = "Сцена 3. Музыка из старой коробки"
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
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возвращаясь к домику, я услышал негромкую музыку."
    "С каждым шагом она становилась отчётливее."
    "Подойдя к нашему крыльцу, я понял, что звук доносится из открытого окна."
    "Девятка вернулся, что ли?"
    "Я поднялся по ступенькам и нажал на дверную ручку."
    "Дверь оказалась открыта."
    hide ns_ed_frame
    $ ns_background('int_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_day')
    "9S сидел за столом, перед ним стоял уже собранный радиоприёмник."
    "Из динамика доносилась какая-то старая песня."
    "Услышав, как открылась дверь, сосед обернулся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, Семён!"
    ns_nines "Смотри!"
    "Он повернул регулятор громкости."
    "Музыка стала громче, затем тише."
    "Никаких перебоев."
    $ ns_reveal_name('nines')
    ns_nines "Работает!"
    "Я закрыл дверь и подошёл к столу."
label ns_ed_1_01939:
    pass
    if not (ns_edition_flags.get('day1_radio_help', -1) == 0):
        jump ns_ed_1_01947
    ns_semyon "Всё-таки контакт?"
    $ ns_reveal_name('nines')
    ns_nines "Ага!"
    ns_nines "Перепаял, и звук больше не пропадает."
    "Он ещё раз повернул регулятор."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо, что мы утром туда посмотрели."
    ns_nines "Я бы опять начал проверять всю схему."
    ns_semyon "Зато теперь знаешь, куда смотреть в следующий раз."
    "9S улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Точно."
    jump ns_ed_1_01954
label ns_ed_1_01947:
    pass
    if not (ns_edition_flags.get('day1_radio_help', -1) == 1):
        jump ns_ed_1_01954
    ns_semyon "И что с ним было?"
    $ ns_reveal_name('nines')
    ns_nines "Трещина в пайке возле регулятора громкости."
    ns_nines "Пришлось снять плату, чтобы её заметить."
    "Он указал на корпус приёмника."
    $ ns_reveal_name('nines')
    ns_nines "Самое неприятное, что неисправность проявлялась не всегда."
    ns_semyon "Знакомая история."
    ns_semyon "Особенно когда пытаешься кому-нибудь показать, что вещь сломана, а она внезапно начинает работать."
    $ ns_reveal_name('nines')
    ns_nines "Вот именно!"
label ns_ed_1_01954:
    pass
    "Я повесил полотенце сушиться и придвинул к столу свободный стул."
    "9S уменьшил громкость до комфортного уровня."
    $ ns_reveal_name('nines')
    ns_nines "Ну как прогулка?"
    ns_semyon "Побывал на спортплощадке, сходил в библиотеку, помог в медпункте."
    $ ns_reveal_name('nines')
    ns_nines "В медпункте?"
    ns_nines "Что-то случилось?"
    ns_semyon "Да нет."
    ns_semyon "Деволе с Пополой помогал бельё разбирать."
    "9S заметно успокоился."
    $ ns_reveal_name('nines')
    ns_nines "А, понятно."
    ns_nines "Они утром собирались провести инвентаризацию."
    "Он немного подвинул радиоприёмник, освобождая место передо мной."
    $ ns_reveal_name('nines')
    ns_nines "И как тебе здесь?"
    "Я задумался."
    "Хороший вопрос."
    "Ещё утром мне казалось, что предстоит очередная одинаковая смена."
    "А сейчас я уже сидел в совершенно другой компании, в которой никто не знал ни Шурика, ни Славю, ни Ольгу Дмитриевну."
    ns_semyon "Пока нравится."
    ns_semyon "Правда, привыкаю к вашим именам."
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Настолько непривычные?"
    ns_semyon "Ну, представь, если бы вместо моего имени тебе пришлось запоминать какой-нибудь дробный индекс."
    $ ns_reveal_name('nines')
    ns_nines "Дробный?"
    "Он задумчиво посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Например, семь целых две десятых?"
    ns_semyon "Например."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Буду звать тебя семь целых две десятых."
    ns_semyon "Даже не вздумай."
    "9S засмеялся ещё громче."
    "Я невольно улыбнулся."
    "Вот же зараза."
    "Тем временем песня закончилась, и из динамика послышался голос диктора."
    "9S протянул руку к ручке настройки."
    $ ns_reveal_name('nines')
    ns_nines "Интересно, сколько станций здесь вообще можно поймать."
    "Он посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Попробуем поискать?"
label ns_ed_1_01987:
    pass
    menu:
        "Давай покрутим":
            jump ns_ed_1_01990
        "Погоди, интересно, что будет дальше":
            jump ns_ed_1_02027
label ns_ed_1_01990:
    pass
    $ ns_edition_flags['day1_radio_tuning'] = 0
    ns_semyon "Давай покрутим."
    "9S медленно повернул ручку настройки."
    "Голос диктора сменился шипением."
    "Затем послышались обрывки другой передачи."
    "9S остановился и немного повернул ручку в обратную сторону."
    "Из динамика зазвучала музыка."
    $ ns_reveal_name('nines')
    ns_nines "Есть одна."
    "Он достал лежавший на столе блокнот и отметил положение указателя на шкале."
    "После этого продолжил поиск."
    "Через несколько секунд мы поймали ещё одну станцию."
    "На этот раз качество сигнала оказалось заметно хуже."
    ns_semyon "Может, антенну повернуть?"
    "9S посмотрел на выдвинутую антенну."
    $ ns_reveal_name('nines')
    ns_nines "Попробуй."
    "Я осторожно изменил её наклон."
    "Шипение усилилось."
    "Повернул в другую сторону — стало немного лучше."
    $ ns_reveal_name('nines')
    ns_nines "Вот!"
    ns_nines "Подожди, не двигай."
    "Он поправил настройку."
    "Голос диктора стал разборчивым."
    ns_semyon "Кажется, поймали."
    "9S записал положение указателя в блокнот."
    $ ns_reveal_name('nines')
    ns_nines "Интересно."
    ns_nines "Если перенести приёмник ближе к окну, возможно, получится найти ещё несколько."
    $ ns_reveal_name('nines')
    ns_nines "Переставим?"
    "Мы освободили место у края стола, после чего 9S перенёс туда приёмник."
    "Я снова занялся антенной, а сосед — настройкой."
    "В результате нашлось ещё две станции, одна из которых передавала инструментальную музыку."
    "9S отложил карандаш и довольно посмотрел на свои записи."
    $ ns_reveal_name('nines')
    ns_nines "Четыре станции."
    ns_nines "Для такого старого приёмника вполне неплохо."
    ns_semyon "Главное, теперь не придётся каждый раз искать их заново."
    "Он кивнул."
    $ ns_reveal_name('nines')
    ns_nines "Слушай, а завтра можем попробовать сделать внешнюю антенну."
    ns_nines "Если найдём подходящий провод."
    ns_semyon "Посмотрим."
    ns_semyon "Может, получится."
    "9S закрыл блокнот."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо!"
    "Кажется, одним радиоприёмником дело здесь не ограничится."
    jump ns_ed_1_02059
label ns_ed_1_02027:
    pass
    $ ns_edition_flags['day1_radio_tuning'] = 1
    ns_semyon "Погоди, интересно, что будет дальше."
    "9S убрал руку от регулятора."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    "После объявления диктора из динамика зазвучала очередная песня."
    "Я откинулся на спинку стула."
    "9S некоторое время внимательно слушал музыку."
    $ ns_reveal_name('nines')
    ns_nines "А тебе какая музыка нравится?"
    ns_semyon "Разная."
    ns_semyon "Зависит от настроения."
    $ ns_reveal_name('nines')
    ns_nines "Например?"
    "Я попытался вспомнить, кого из исполнителей мог бы назвать, не вызвав ещё десяток вопросов."
    ns_semyon "Иногда хочется чего-нибудь спокойного."
    ns_semyon "Особенно вечером."
    "9S кивнул."
    $ ns_reveal_name('nines')
    ns_nines "Мне тоже нравится спокойная музыка."
    "Он прислушался к песне."
    $ ns_reveal_name('nines')
    ns_nines "Хотя я пока не очень хорошо различаю музыкальные жанры."
    ns_semyon "Да необязательно их различать."
    ns_semyon "Нравится — слушаешь."
    $ ns_reveal_name('nines')
    ns_nines "Наверное, ты прав."
    "Мы продолжили слушать передачу."
    "Через некоторое время началась песня с более быстрым ритмом."
    "9S машинально начал постукивать пальцем по столу."
    ns_semyon "А говорил, танцевать не умеешь."
    "9S перестал отбивать ритм."
    $ ns_reveal_name('nines')
    ns_nines "Это же не танец!"
    ns_semyon "Начинается всё именно так."
    "Он смущённо улыбнулся."
    $ ns_reveal_name('nines')
    ns_nines "Тогда, может, к концу смены научусь."
    ns_semyon "Главное, не рассчитывай на меня как на преподавателя."
    $ ns_reveal_name('nines')
    ns_nines "Договорились."
    "Мы дослушали песню, почти не разговаривая."
    "Удивительно, но в компании этого паренька даже молчание не казалось неловким."
    jump ns_ed_1_02059
label ns_ed_1_02059:
    pass
    "9S взглянул на часы."
    $ ns_reveal_name('nines')
    ns_nines "Ого."
    ns_nines "Скоро обед."
    "Я тоже посмотрел на время."
    "Утро пролетело значительно быстрее, чем я ожидал."
    ns_semyon "Ты после обеда опять в клуб?"
    "9S посмотрел на радиоприёмник."
    $ ns_reveal_name('nines')
    ns_nines "Пока не знаю."
    ns_nines "Основную работу закончил."
    ns_nines "Возможно, немного отдохну."
    "Он выключил приёмник."
    $ ns_reveal_name('nines')
    ns_nines "Если хочешь слушать музыку, можешь включать."
    ns_nines "Теперь он общий."
    ns_semyon "А если опять сломается?"
    "9S усмехнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Тогда будет что ремонтировать."
    "Я поднялся со стула и подошёл к окну."
    "На дорожках между домиками уже появлялись пионеры, направлявшиеся к столовой."
    play sound "sound/sfx/click_3.ogg" noloop volume 0.250000
    "Со стороны площади раздался горн."
    $ ns_reveal_name('nines')
    ns_nines "Ну вот."
    ns_nines "Пойдём?"
    ns_semyon "Пошли."
    "Он забрал ключ со стола, и мы вышли из домика."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Пока 9S запирал дверь, я посмотрел на соседние домики."
    "Девола, Попола, 6O, A2, 21O, 2B, Белая и вот этот любитель радиотехники."
    "Ещё несколько часов назад никого из них я не знал."
    "Теперь хотелось узнать, чем они занимаются, когда заканчивают с делами."
    "9S убрал ключ в карман."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Семён?"
    ns_semyon "Да иду я."
    "Я поравнялся с ним, и мы направились к столовой."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    ns_semyon "Как думаешь, что сегодня на обед?"
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Не знаю."
    ns_semyon "Главное, чтобы не манная каша."
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    jump ns_ed_1_02096
