# -*- coding: utf-8 -*-
label ns_ed_3_02867:
    pass
    $ save_name = "Слияние веток"
    $ ns_d1_scene_name = "Слияние веток"
    $ ns_v611_scene = "Слияние веток"
    # Музыкальный акцент: Возврат из дневных ветвей и подготовка общего вечера.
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
    "Третья партия оказалась самой продолжительной."
    "К этому времени даже я начал внимательно следить за счётом, хотя в начале игры совершенно не собирался воспринимать происходящее всерьёз."
    "6O едва успевала объявлять заработанные очки и делать отметки в блокноте."
    "Площадка постепенно наполнялась пылью, которую мы поднимали всякий раз, когда приходилось резко менять направление."
    "В какой-то момент после неудачной передачи мяч полетел к боковой линии на половине Пополы."
    "Девушка бросилась за ним."
    "Ей удалось подставить руки и вернуть мяч ближе к центру площадки, однако при остановке одна нога проскользнула по сухому песку."
    "Попола потеряла равновесие и опустилась на колено, проехав по земле ещё несколько сантиметров."
    "Её товарищ попытался перебросить спасённый мяч через сетку, но тот упал рядом с ним."
    "6O уже собиралась объявить очередное очко, когда заметила Пополу."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Подождите!"
    ns_sixo "Попола, ты как?"
    "Девушка опёрлась ладонью о землю и поднялась."
    "Посмотрела на колено."
    "На коже осталась небольшая ссадина, к которой прилипли песчинки."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Нормально."
    ns_popola "Сейчас."
    "Пока остальные игроки остановились, я подошёл ближе."
    ns_semyon "Сильно?"
    "Попола осторожно согнула ногу, затем выпрямила её."
    $ ns_reveal_name('popola')
    ns_popola "Нет."
    ns_popola "Просто кожу ободрала."
    "6O положила блокнот на скамейку."
    $ ns_reveal_name('sixo')
    ns_sixo "У меня вода есть!"
    "Она достала из своей сумки небольшую бутылку и протянула Пополе."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо."
    "Девушка отошла к краю площадки, наклонилась и смыла с колена прилипший песок."
    "Затем вернула бутылку 6O и ещё раз осмотрела ссадину."
    ns_semyon "Может, на сегодня хватит?"
    "Попола посмотрела на игроков, ожидавших продолжения."
    $ ns_reveal_name('popola')
    ns_popola "Да нет, колено нормально двигается."
    ns_popola "Партию закончу, а потом в медпункт зайду."
    "Она сделала несколько шагов по площадке, проверяя, удобно ли наступать на ногу."
    "После чего вернулась на своё место."
    $ ns_reveal_name('popola')
    ns_popola "Давайте продолжать."
    "6O забрала блокнот."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    ns_sixo "Но если заболит, сразу говори."
    $ ns_reveal_name('popola')
    ns_popola "Конечно."
    "Мы вернулись на свои позиции."
    "Игра возобновилась."
    "Я ещё некоторое время поглядывал на Пополу, однако девушка двигалась вполне уверенно и, судя по всему, уже перестала обращать особое внимание на ссадину."
    "Последнее очко её команда заработала после подачи одного из товарищей."
    "Мяч перелетел через сетку, соперники приняли его, но при следующей передаче отправили за пределы площадки."
    "6O подняла руку."
    $ ns_reveal_name('sixo')
    ns_sixo "Всё!"
    ns_sixo "Пятнадцать — двенадцать!"
    ns_sixo "Победила команда Пополы!"
    "Она посмотрела в блокнот."
    $ ns_reveal_name('sixo')
    ns_sixo "Две партии из трёх!"
    "Со стороны победителей раздались радостные возгласы."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась и хлопнула по ладони стоявшей рядом девушки."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_3_02908:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 0):
        jump ns_ed_3_02918
    "Я подошёл к ней и протянул ладонь."
    ns_semyon "Ну что, поздравляю нас!"
    "Попола хлопнула по моей ладони."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо сыграли!"
    ns_semyon "Особенно учитывая первоначальное состояние одного из членов команды."
    "Она рассмеялась."
    $ ns_reveal_name('popola')
    ns_popola "Зато потом ты вполне нормально принимал мяч."
    ns_semyon "Значит, в следующий раз уже не стыдно будет к вам присоединиться."
    $ ns_reveal_name('popola')
    ns_popola "Конечно!"
    "Я посмотрел на сетку."
    "В начале игры мне казалось, что единственным моим достижением станет отсутствие серьёзных помех собственной команде."
    "А получилось даже немного лучше."
    jump ns_ed_3_02932
label ns_ed_3_02918:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 1):
        jump ns_ed_3_02932
    "Я обошёл сетку и подошёл к девушке."
    ns_semyon "Ладно."
    ns_semyon "Признаю поражение."
    "Попола повернулась ко мне с довольным выражением лица."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо за игру!"
    ns_semyon "Только прошу помнить, что одну партию мы всё-таки выиграли."
    "Она улыбнулась."
    $ ns_reveal_name('popola')
    ns_popola "Помню."
    "Стоявшая возле сетки 6O подняла блокнот."
    $ ns_reveal_name('sixo')
    ns_sixo "Я тоже помню!"
    ns_sixo "У меня всё записано!"
    ns_semyon "Отлично."
    ns_semyon "Значит, историческая справедливость обеспечена."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола рассмеялась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "В следующий раз сможете взять реванш."
    ns_semyon "Обязательно."
    "Вот ведь."
    "Ещё вчера мне совершенно не хотелось участвовать в игре, а сегодня я уже договаривался о реванше."
label ns_ed_3_02932:
    pass
    "Один из пионеров подобрал лежавший возле ограды мяч."
    ns_edition_voice_2 "Может, ещё одну партию?"
    "Попола посмотрела на часы, а затем на своё колено."
    $ ns_reveal_name('popola')
    ns_popola "Я на сегодня закончу."
    ns_popola "Мне ещё привести себя в порядок нужно."
    "Она перевела взгляд на остальных."
    $ ns_reveal_name('popola')
    ns_popola "А вы играйте, если хотите."
    "Парень подбросил мяч."
    ns_edition_voice_2 "Хорошо."
    ns_edition_voice_2 "Тогда поменяемся составами."
    "Попола подошла к скамейке, забрала свою сумку и полотенце."
    "6O тем временем передала блокнот одной из девушек, согласившейся вести счёт в следующей игре."
    $ ns_reveal_name('sixo')
    ns_sixo "Только потом верни, пожалуйста!"
    ns_edition_voice_3 "Хорошо!"
    "Я подошёл к Пополе."
    ns_semyon "Ты сейчас в медпункт?"
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Пластырь наклею."
    ns_popola "Не хочется, чтобы потом одеждой натирало."
    ns_semyon "Пойдём вместе?"
    ns_semyon "Мне всё равно пока заняться нечем."
    $ ns_reveal_name('popola')
    ns_popola "Давай."
    "Мы попрощались с остальными и направились к выходу."
    "За спиной вскоре снова послышались удары мяча."
    "Следующая игра началась уже без нас."
    "..."
    "На аллее было гораздо прохладнее, чем на открытой спортивной площадке."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я расстегнул верхнюю пуговицу рубашки и немного ослабил галстук."
    "Попола несколько раз поглядывала на колено, однако шла обычным шагом и замедляться не просила."
    ns_semyon "Не жалеешь, что за тем мячом побежала?"
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Нет."
    ns_popola "Только остановиться нужно было аккуратнее."
    ns_semyon "Зато почти спасла."
    $ ns_reveal_name('popola')
    ns_popola "Вот именно."
    ns_popola "Ещё бы передача после этого получилась."
    "Она усмехнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Тебе действительно нравится волейбол."
    $ ns_reveal_name('popola')
    ns_popola "Ага."
    ns_popola "Сегодня даже уходить не хотелось."
    "Она перекинула полотенце на другое плечо."
    $ ns_reveal_name('popola')
    ns_popola "Но если ещё одну партию сыграю, потом захочу следующую."
    ns_popola "А вечером хочу послушать, как Девола выступит."
    ns_semyon "Она сегодня сама будет петь?"
    $ ns_reveal_name('popola')
    ns_popola "Собиралась попробовать."
    ns_popola "Мы потом ещё вместе к эстраде пойдём."
    "Девушка улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Мне самой интересно, что у неё получится."
    ns_semyon "Значит, сегодня тебя среди выступающих не будет?"
    ns_popola "Сегодня побуду зрителем."
    ns_semyon "Хороший выбор."
    ns_semyon "Особенно после трёх партий."
    "Она рассмеялась."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Добравшись до медпункта, Попола поднялась на крыльцо и открыла дверь."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Подождёшь?"
    ns_popola "Я быстро."
    ns_semyon "Конечно."
    "Она вошла внутрь вместе со своими вещами."
    "Я остался на крыльце и прислонился к перилам."
    "Теперь, когда не требовалось постоянно бегать за мячом, я наконец почувствовал, насколько устал."
    "Предплечья немного ныли, ноги тоже настойчиво напоминали о своём существовании."
    "Впрочем, настроение было хорошее."
    "Не думал, что получу столько удовольствия от обыкновенной игры в волейбол."
    "Через несколько минут дверь снова открылась."
    "Попола вышла уже без сумки и полотенца."
    "На колене теперь красовался небольшой пластырь."
    ns_semyon "Ну вот."
    ns_semyon "Боевые награды уже выдавать начали."
    "Она посмотрела на пластырь и рассмеялась."
    $ ns_reveal_name('popola')
    ns_popola "Ничего особенного."
    ns_popola "Промыла ссадину в медпункте и заклеила."
    ns_popola "До завтра, наверное, даже вспоминать не буду."
    "Девушка спустилась с крыльца."
    $ ns_reveal_name('popola')
    ns_popola "Теперь пойду переоденусь перед ужином."
    ns_popola "Сумку и полотенце пока здесь оставила, вечером заберу."
    "Я посмотрел на часы."
    "Времени действительно оставалось не так много."
    "Мы вместе направились к ближайшей развилке."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Кстати, спасибо, что сегодня пришёл."
    ns_semyon "Да мне и самому понравилось."
    ns_semyon "Хотя утром совершенно не собирался заниматься спортом."
    $ ns_reveal_name('popola')
    ns_popola "Тогда приходи ещё."
label ns_ed_3_02988:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 0):
        jump ns_ed_3_02992
    ns_semyon "Хорошо."
    ns_semyon "Только про разведывательную подачу никому не рассказывай."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола рассмеялась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Поздно."
    ns_popola "Её уже вся площадка видела."
    ns_semyon "Надеюсь, 6O хотя бы не записала её отдельно в блокнот."
    ns_popola "Этого не обещаю."
    jump ns_ed_3_02998
label ns_ed_3_02992:
    pass
    if not (ns_edition_flags.get('day3_popola_team', -1) == 1):
        jump ns_ed_3_02998
    ns_semyon "Хорошо."
    ns_semyon "Только счёт сегодняшних партий желательно к тому времени забыть."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Не получится."
    ns_popola "Две из трёх!"
    ns_semyon "Вот ведь память у человека."
    "Она рассмеялась."
label ns_ed_3_02998:
    pass
    "Возле развилки Попола остановилась и указала на дорожку к жилым домикам."
    $ ns_reveal_name('popola')
    ns_popola "Мне сюда."
    ns_popola "Увидимся вечером!"
    ns_semyon "До встречи!"
    "Она помахала мне рукой и направилась к своему домику."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил её взглядом, после чего свернул на основную аллею."
    "После сегодняшней игры хотелось спокойно поужинать и провести остаток вечера сидя."
    "Благо на эстраде для этого имелось более чем достаточно скамеек."
    "И, что особенно приятно, сегодня я уже не собирался их никуда переносить."
    jump ns_ed_3_03008
    jump ns_ed_3_03007
