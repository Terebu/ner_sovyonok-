# -*- coding: utf-8 -*-
label ns_ed_1_01648:
    pass
    $ save_name = "Сцена 2. Медпункт"
    $ ns_d1_scene_name = "Сцена 2. Медпункт"
    $ ns_v611_scene = "Сцена 2. Медпункт"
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
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Проходя мимо медпункта, я заметил Пополу."
    "Она стояла на крыльце, удерживая открытую дверь, и смотрела внутрь помещения."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Немного левее."
    ns_popola "Иначе угол заденешь."
    "Изнутри послышался голос её сестры."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Я бы с удовольствием, если бы видела, куда иду."
    "Через несколько секунд в дверном проёме показалась Девола с большой картонной коробкой в руках."
    "Коробка практически полностью закрывала ей обзор."
    $ ns_reveal_name('popola')
    ns_popola "Стой."
    ns_popola "Перед тобой ступенька."
    "Девола остановилась."
    $ ns_reveal_name('devola')
    ns_devola "Прекрасно."
    ns_devola "А поставить её куда-нибудь можно?"
    "Попола посмотрела на крыльцо, пытаясь найти свободное место."
    "Заметив происходящее, я подошёл ближе."
    ns_semyon "Давайте подержу дверь."
    "Попола обернулась."
    $ ns_reveal_name('popola')
    ns_popola "О, Семён."
    ns_popola "Доброе утро ещё раз."
    "Она освободила дверную ручку, когда я за неё взялся."
    "Затем подошла к сестре и подхватила коробку с другой стороны."
    $ ns_reveal_name('popola')
    ns_popola "Теперь осторожно."
    ns_popola "На счёт три."
    "Вдвоём они спустились с крыльца и поставили коробку возле стены медпункта."
    "Девола выпрямилась и размяла пальцы."
    $ ns_reveal_name('devola')
    ns_devola "Спасибо, Семён."
    ns_devola "А то я уже собиралась осваивать передвижение вслепую."
    "Я отпустил дверь, убедившись, что возвращаться через неё они пока не собираются."
    ns_semyon "Что у вас там?"
    ns_semyon "Медицинское оборудование?"
    "Девола приподняла крышку коробки."
    $ ns_reveal_name('devola')
    ns_devola "Сокровища."
    "Я заглянул внутрь."
    "Полотенца, простыни, несколько сложенных покрывал."
    ns_semyon "Богато живёте."
    "Попола достала верхнюю простыню и осмотрела её край."
    show ns_ed_cg ed1_3 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Разбираем бельё."
    ns_popola "Нужно отделить пригодное от того, которое пора заменить."
    "Девола вытащила из коробки полотенце и развернула его."
    "Посреди ткани обнаружилась большая прореха."
    $ ns_reveal_name('devola')
    ns_devola "Вот, например, прекрасный образец."
    "Она просунула палец в отверстие."
    $ ns_reveal_name('devola')
    ns_devola "Полотенце с дополнительной вентиляцией."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола посмотрела на находку сестры."
    $ ns_reveal_name('popola')
    ns_popola "Отложи."
    ns_popola "Его ещё можно использовать для хозяйственных нужд."
    "Девола сложила полотенце и положила поверх коробки."
    "Затем обратила внимание на полотенце у меня на плече."
    $ ns_reveal_name('devola')
    ns_devola "А ты куда собрался?"
    ns_semyon "К умывальникам."
    ns_semyon "После прогулки решил руки помыть."
    $ ns_reveal_name('popola')
    ns_popola "Можешь у нас."
    ns_popola "Вода есть."
    ns_semyon "Удобно."
    ns_semyon "Тогда не придётся идти дальше."
    "Попола открыла дверь и пропустила меня внутрь."
    hide ns_ed_frame
    $ ns_background('int_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_medstation_inside_day')
    "Запах медикаментов оказался настолько знакомым, что я машинально посмотрел в сторону стола, за которым раньше сидела Виола."
    "Впрочем, Виолы здесь, разумеется, не было."
    "Попола показала мне, где можно вымыть руки."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Мыло рядом."
    ns_popola "Только своё полотенце потом не забудь."
    ns_semyon "Хорошо."
    "Пока я мыл руки, Попола вернулась к столу."
    "Через открытую дверь донёсся голос Деволы."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Попола, тут ещё одна простыня с пятном."
    ns_devola "Посмотришь?"
    $ ns_reveal_name('popola')
    ns_popola "Сейчас."
    "Я вытер руки, повесил полотенце на спинку свободного стула и посмотрел на стол."
    "На нём лежали тетрадь, карандаш и несколько стопок сложенного белья."
    "Попола подошла к двери, забрала у сестры простыню и развернула её на свободном краю стола."
    "Осмотрев пятно, она отложила простыню отдельно."
    $ ns_reveal_name('popola')
    ns_popola "Эту сначала постираем."
    ns_popola "Пока не записывай."
    "Войдя в медпункт, Девола заглянула в тетрадь."
    $ ns_reveal_name('devola')
    ns_devola "А эту стопку мы уже считали?"
    "Попола посмотрела на указанное место."
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Если ты не добавляла туда ничего нового."
    "Девола немного помолчала."
    $ ns_reveal_name('devola')
    ns_devola "Возможно, добавляла."
    "Попола закрыла глаза на пару секунд."
    $ ns_reveal_name('popola')
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    ns_devola "Ну, они же одинаковые!"
    "Я посмотрел на несколько практически неразличимых стопок."
    "А ведь действительно."
    "Тут без собственной системы учёта чёрт ногу сломит."
label ns_ed_1_01724:
    pass
    menu:
        "А зачем вы считаете их по несколько раз?":
            jump ns_ed_1_01727
        "Может, сначала освободим стол?":
            jump ns_ed_1_01781
label ns_ed_1_01727:
    pass
    $ ns_edition_flags['day1_linen_help'] = 0
    ns_semyon "А зачем вы считаете их по несколько раз?"
    "Девола повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "Чтобы окончательно убедиться, что считать мы не умеем."
    "Попола придвинула тетрадь ближе."
    $ ns_reveal_name('popola')
    ns_popola "Мы начали с одного шкафа, потом нашли ещё бельё в другом."
    ns_popola "Теперь нужно объединить записи."
    "Я подошёл к столу и посмотрел на открытые страницы."
    ns_semyon "А если просто записывать каждую стопку отдельно, а потом сложить результаты?"
    "Попола посмотрела сначала на записи, затем на бельё."
    $ ns_reveal_name('popola')
    ns_popola "Можно."
    ns_popola "По крайней мере, не придётся пересчитывать всё заново после каждого пополнения."
    "Она перевернула страницу и провела карандашом несколько вертикальных линий."
    $ ns_reveal_name('popola')
    ns_popola "Тогда разделим по видам и состоянию."
    "Девола заглянула ей через плечо."
    $ ns_reveal_name('devola')
    ns_devola "А мне что делать?"
    "Попола указала на стопку полотенец."
    $ ns_reveal_name('popola')
    ns_popola "Проверяй и называй количество."
    ns_popola "Я запишу."
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Поздравляю, Семён."
    ns_devola "Ты только что модернизировал нашу систему здравоохранения."
    ns_semyon "Главное, чтобы пациенты не пострадали."
    "Девола рассмеялась и вернулась к белью."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола подвинула ко мне свободный стул."
    $ ns_reveal_name('popola')
    ns_popola "Если никуда не торопишься, можешь помочь пересчитать простыни."
    ns_semyon "Да мне, собственно, особо некуда."
    "Я сел возле стола и придвинул к себе первую стопку."
    "Пока Девола занималась полотенцами, мы с Пополой проверяли простыни и покрывала."
    "Я называл количество, а она записывала его в соответствующие столбцы."
    "Через некоторое время дело дошло до покрывал."
    ns_semyon "Семь."
    "Попола посмотрела на оставшуюся стопку."
    $ ns_reveal_name('popola')
    ns_popola "А нижнее?"
    "Я приподнял последнее покрывало."
    "Под ним обнаружилось ещё одно, почти полностью скрытое складками."
    ns_semyon "Восемь."
    "Попола исправила цифру."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо, что проверили."
    ns_semyon "Я бы сказал, что это была проверка твоей внимательности."
    "Она подняла на меня глаза."
    $ ns_reveal_name('popola')
    ns_popola "Тогда ты мог бы предупредить заранее."
    ns_semyon "Но тогда проверка потеряла бы смысл."
    "Попола улыбнулась и вернулась к записи."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Когда мы закончили с покрывалами, она повернула тетрадь ко мне."
    $ ns_reveal_name('popola')
    ns_popola "Посмотри, пожалуйста."
    ns_popola "Ничего не пропустили?"
    "Я сверил названия стопок с записями."
    ns_semyon "Вроде всё."
    "Она закрыла тетрадь."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо."
    ns_popola "Так действительно оказалось удобнее."
    "Девола, услышав наши слова, подняла последнее пересчитанное полотенце."
    $ ns_reveal_name('devola')
    ns_devola "А теперь предлагаю закрепить успех и больше никогда ничего не пересчитывать."
    "Попола протянула руку за полотенцем."
    $ ns_reveal_name('popola')
    ns_popola "До следующей поставки."
    $ ns_reveal_name('devola')
    ns_devola "Вот умеешь же ты испортить момент."
    "Я откинулся на спинку стула."
    "Пожалуй, впервые в этом лагере общественно полезная деятельность началась без прямого указания вожатой."
    jump ns_ed_1_01840
label ns_ed_1_01781:
    pass
    $ ns_edition_flags['day1_linen_help'] = 1
    ns_semyon "Может, сначала освободим стол?"
    ns_semyon "А то у вас здесь всё друг на друге лежит."
    "Девола осмотрела рабочую поверхность."
    $ ns_reveal_name('devola')
    ns_devola "Вот!"
    ns_devola "Я тоже считаю, что вещей слишком много."
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Ты сама принесла сюда вторую коробку."
    $ ns_reveal_name('devola')
    ns_devola "Исключительно из лучших побуждений."
    ns_semyon "Давайте уже проверенное уберём обратно в шкаф."
    ns_semyon "Тогда хотя бы путать его с остальным не будете."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    ns_popola "Только сначала сверим, что именно уже записано."
    "Попола повернула к нам раскрытую тетрадь и показала соответствующие строки."
    "Пока Попола проверяла записи, мы с Деволой начали убирать подтверждённые стопки."
    "Я взял несколько покрывал и подошёл к шкафу."
    ns_semyon "Куда эти?"
    "Девола открыла дверцу."
    $ ns_reveal_name('devola')
    ns_devola "На верхнюю полку."
    "Я поднял покрывала, но край одного из них зацепился за соседнюю стопку."
    "Девола придержала её рукой."
    $ ns_reveal_name('devola')
    ns_devola "Погоди."
    ns_devola "Сейчас всё свалится."
    "Я немного опустил покрывала, пока она поправляла лежавшее в шкафу бельё."
    $ ns_reveal_name('devola')
    ns_devola "Вот теперь давай."
    "Я уложил покрывала на освободившееся место."
    "Девола закрыла шкаф и посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "А ты, оказывается, полезный в хозяйстве."
    ns_semyon "Только никому не рассказывай."
    ns_semyon "Мне ещё всю смену здесь жить."
    $ ns_reveal_name('devola')
    ns_devola "Боишься, что разберут нарасхват?"
    ns_semyon "Именно."
    "Она усмехнулась."
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "За сохранение тайны возьму плату полотенцами."
    "Девола вернулась к столу и протянула мне очередную стопку."
    ns_semyon "Я так понимаю, это первый взнос?"
    $ ns_reveal_name('devola')
    ns_devola "Быстро учишься."
    "Мы продолжили работу."
    "Попола называла уже проверенные позиции, а мы переносили их в шкаф."
    "В какой-то момент Девола развернула очередную простыню и приложила её к себе."
    $ ns_reveal_name('devola')
    ns_devola "Семён, как думаешь, из этого получится приличное платье?"
    "Я посмотрел на простыню."
    ns_semyon "Если добавить пояс, можно изображать древнегреческую богиню."
    "Девола перекинула край простыни через плечо."
    $ ns_reveal_name('devola')
    ns_devola "Вот так?"
    ns_semyon "Почти."
    ns_semyon "Только выражение лица должно быть более величественным."
    "Она выпрямилась и демонстративно подняла подбородок."
    "Попола оторвалась от тетради."
    $ ns_reveal_name('popola')
    ns_popola "Девола, богиням тоже положено складывать бельё."
    "Девола посмотрела на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Даже богиням никакой свободы."
    "Она сняла простыню с плеча и протянула мне другой край."
    $ ns_reveal_name('devola')
    ns_devola "Держи."
    ns_devola "Раз уж стоишь рядом."
    "Мы сложили её вдвоём и убрали в шкаф."
    "Через несколько минут стол почти полностью освободился."
    "Попола пересчитала оставшиеся вещи и внесла последние записи."
    "Девола закрыла дверцу шкафа."
    $ ns_reveal_name('devola')
    ns_devola "Всё?"
    $ ns_reveal_name('popola')
    ns_popola "Всё."
    "Девола повернулась ко мне и довольно улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Спасибо, Семён."
    ns_devola "С тобой даже бельё разбирать веселее."
    ns_semyon "Наконец-то нашлось применение моим талантам."
    $ ns_reveal_name('devola')
    ns_devola "Не обольщайся."
    ns_devola "Мы ещё не видели, как ты моешь полы."
    "Вот ведь."
    "Чуть не выдал себя."
    jump ns_ed_1_01840
label ns_ed_1_01840:
    pass
    "Попола убрала тетрадь в ящик стола и посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Теперь осталось отнести старое бельё в хозяйственное помещение."
    "Девола кивнула в сторону оставленной на крыльце коробки."
    $ ns_reveal_name('devola')
    ns_devola "После обеда?"
    $ ns_reveal_name('popola')
    ns_popola "После обеда."
    "Девола довольно потянулась."
    $ ns_reveal_name('devola')
    ns_devola "Наконец-то."
    "Я забрал своё полотенце и уже собирался попрощаться, когда в дверь постучали."
    $ ns_reveal_name('popola')
    ns_popola "Войдите."
    "Дверь приоткрылась."
    "Внутрь заглянула 6O."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Привет!"
    ns_sixo "Вы заняты?"
    $ ns_reveal_name('popola')
    ns_popola "Уже нет."
    ns_popola "Что случилось?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ничего страшного!"
    ns_sixo "Я хотела спросить, у вас случайно нет старого полотенца, которое вам больше не нужно?"
    "Девола кивнула в сторону двери."
    "Затем перевела взгляд на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Попола, наши сокровища уже пользуются спросом."
    "Попола вышла на крыльцо и вернулась с полотенцем с прорехой."
    $ ns_reveal_name('popola')
    ns_popola "Такое подойдёт?"
    "6O взяла его и развернула."
    $ ns_reveal_name('sixo')
    ns_sixo "Да, отлично!"
    ns_sixo "Мне нужно постелить что-нибудь под цветочные горшки, пока я их пересаживаю."
    ns_sixo "А то потом весь стол в земле."
    "Она аккуратно сложила полотенце."
    "Только после этого девушка обратила внимание на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён!"
    ns_sixo "А ты чего здесь?"
    ns_semyon "Руки пришёл помыть."
    "Девола усмехнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "И совершенно случайно помог нам с бельём."
    "6O удивлённо посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда?"
    ns_semyon "Сам не заметил, как это произошло."
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот видишь, Попола."
    ns_devola "Нужно просто почаще приглашать людей руки помыть."
    "Попола покачала головой."
    $ ns_reveal_name('popola')
    ns_popola "Тогда они начнут обходить медпункт стороной."
    "6O прижала сложенное полотенце к груди."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо вам!"
    ns_sixo "Я тогда побегу, а то ещё не все цветы пересадила."
    $ ns_reveal_name('popola')
    ns_popola "Только не ставь горшки на край стола."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    "Она помахала нам рукой и вышла из медпункта."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Девола проводила её взглядом."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот ведь человек."
    ns_devola "Целый день с землёй возится и всё равно довольная."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ей нравится этим заниматься."
    $ ns_reveal_name('devola')
    ns_devola "Да я не жалуюсь."
    ns_devola "Мне её цветы тоже нравятся."
    ns_semyon "А вы сами чем занимаетесь, когда не работаете?"
    "Девола опёрлась рукой о край стола."
    $ ns_reveal_name('devola')
    ns_devola "Иногда играем."
    ns_semyon "Во что?"
    "Она удивлённо посмотрела на меня, а затем рассмеялась."
    $ ns_reveal_name('devola')
    ns_devola "Не во что, а на чём."
    ns_devola "На гитаре."
    ns_semyon "А-а."
    ns_semyon "Понятно."
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола хорошо играет."
    ns_popola "Иногда мы ещё поём вместе."
    "Девола повернулась к сестре."
    $ ns_reveal_name('devola')
    ns_devola "Вообще-то ты тоже хорошо поёшь."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо."
    "Медсёстры, которые в свободное время занимаются музыкой."
    "Интересное сочетание."
    ns_semyon "Было бы любопытно послушать."
    "Девола посмотрела на Пополу."
    $ ns_reveal_name('devola')
    ns_devola "Может, вечером возьмём гитару?"
    $ ns_reveal_name('popola')
    ns_popola "Если закончим с делами."
    $ ns_reveal_name('devola')
    ns_devola "Вот."
    ns_devola "Уже почти договорились."
    "Она снова посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Если услышишь вечером музыку, приходи."
    ns_devola "Только концертных билетов у нас нет."
    ns_semyon "Как-нибудь переживу."
    "Я перекинул полотенце через плечо."
    ns_semyon "Ладно, не буду больше отвлекать."
    ns_semyon "Спасибо, что пустили умыться."
    $ ns_reveal_name('popola')
    ns_popola "Обращайся."
    "Девола подняла руку, прощаясь со мной."
    $ ns_reveal_name('devola')
    ns_devola "До встречи, Семён!"
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Выйдя из медпункта, я посмотрел на полотенце."
    "Пошёл мыть руки, разобрал половину медицинского имущества и получил приглашение на концерт."
    "Продуктивное утро."
    jump ns_ed_1_01919
