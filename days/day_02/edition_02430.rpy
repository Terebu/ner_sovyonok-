# -*- coding: utf-8 -*-
label ns_ed_2_02430:
    pass
    $ save_name = "D2R2-03G — Пока свободны руки"
    $ ns_d1_scene_name = "D2R2-03G — Пока свободны руки"
    $ ns_v611_scene = "D2R2-03G"
    # Музыкальный акцент: Личная встреча с Деволой до вечернего исполнения.
    play music "mods/Nier sovyonok/audio/ost/forget_me_not.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["forget_me_not"])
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
    $ ns_edition_flags['day2_day2_meeting'] = 6
    $ ns_edition_route = 6
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX служебная ремарка, абзац 7619: Фон: ext_houses_day — аллея жилых домиков днём, солнечный свет (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 7620: Музыка: лёгкая, тёплая дневная тема БЛ
    # DOCX 3.0: абзац 7621
    "После обеда я решил дойти до домика сестёр."
    # DOCX 3.0: абзац 7622
    "Девола говорила, что немного передохнёт, а потом понесёт гитару к эстраде."
    # DOCX 3.0: абзац 7622
    "Если она уже собралась выходить, можно заодно составить ей компанию по дороге."
    # DOCX 3.0: абзац 7623
    "Вчера вечером я примерно запомнил, в какую сторону они с Пополой свернули после концерта, так что искать домик долго не пришлось."
    # DOCX 3.0: абзац 7624
    "Вокруг держалась обычная послеобеденная тишина: где-то за соснами лениво переговаривались пионеры, по соседней дорожке прошуршали чьи-то шаги."
    # DOCX 3.0: абзац 7625
    "Солнце уже прилично прогрело землю, и от сосновых стволов тянуло густым смолистым запахом."
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 7626
    "Миновав пару домиков, я заметил знакомую рыжую макушку."
    show ns_ed_cg ed2_d2_07_devola_path as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 7627: Спрайт: Девола — в пионерской форме, на крыльце домика с гитарным чехлом на плече и небольшой сумкой в руках
    # DOCX 3.0: абзац 7628
    "Девола как раз выбиралась на крыльцо с гитарным чехлом за спиной и небольшой сумкой в руках."
    # DOCX 3.0: абзац 7629
    "Придерживая дверь ногой, она пыталась выудить из кармана ключ, но ремень чехла в этот самый момент коварно пополз с плеча."
    # DOCX 3.0: абзац 7630
    "Она перехватила его локтем, и тогда сумка намертво застряла между ней и дверным косяком."
    # DOCX 3.0: абзац 7631
    "Я подошёл к крыльцу."
    # DOCX 3.0: абзац 7632
    ns_semyon "Добрый день."
    # DOCX 3.0: абзац 7632
    ns_semyon "Подсобить с транспортировкой музыкального инвентаря?"
    # DOCX 3.0: абзац 7633
    "Девола подняла голову и сразу просияла."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7634
    ns_devola "О!"
    # DOCX 3.0: абзац 7634
    ns_devola "Как вовремя ты нарисовался!"
    # DOCX 3.0: абзац 7635
    "Я придержал дверь и забрал у неё сумку."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_surprised',):
        show ns_ed_devola pioneer_idle_surprised as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7637
    ns_semyon "Что берём?"
    # DOCX 3.0: абзац 7637
    ns_semyon "Гитару, или я пока ограничусь сумкой?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7639
    ns_devola "Давай лучше гитару."
    # DOCX 3.0: абзац 7639
    ns_devola "Только осторожно, ладно?"
    # DOCX 3.0: абзац 7640
    "Я вернул ей сумку и бережно принял чехол обеими руками."
    # DOCX 3.0: абзац 7641
    ns_semyon "Как собственную донесу."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7642
    ns_devola "У тебя есть гитара?"
    # DOCX 3.0: абзац 7643
    ns_semyon "Нет."
    # DOCX 3.0: абзац 7644
    "Она пару мгновений молча смотрела на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7645
    ns_devola "Звучит невероятно обнадёживающе."
    # DOCX 3.0: абзац 7646
    "Я рассмеялся и перекинул ремень через плечо."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7647
    "Освободив руки, Девола спокойно достала ключ и заперла дверь на замок."
    # DOCX 3.0: абзац 7648
    "Поправила сумку, спустилась по ступенькам и критически осмотрела, как на мне сидит чехол."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7649
    ns_devola "Подтяни ремень повыше."
    # DOCX 3.0: абзац 7649
    ns_devola "Иначе по ногам на каждом шаге бить будет."
    # DOCX 3.0: абзац 7650
    "Я сделал пару пробных шагов."
    # DOCX 3.0: абзац 7651
    "Тяжёлый край чехла и правда неприятно ткнулся в бедро."
    # DOCX 3.0: абзац 7652
    "Пришлось снять чехол, перестегнуть пряжку и снова закинуть ремень на плечо."
    # DOCX 3.0: абзац 7653
    ns_semyon "Так лучше?"
    # DOCX 3.0: абзац 7654
    "Девола прищурилась, оценивая посадку."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7655
    ns_devola "Ага."
    # DOCX 3.0: абзац 7655
    ns_devola "Всё, официально зачислен в помощники."
    # DOCX 3.0: абзац 7656
    ns_semyon "Надеюсь, должность хотя бы с оплатой."
    # DOCX 3.0: абзац 7657
    "Она задумчиво посмотрела на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7658
    ns_devola "А вчерашнего концерта тебе мало?"
    # DOCX 3.0: абзац 7659
    ns_semyon "Ладно, уговорила."
    # DOCX 3.0: абзац 7659
    ns_semyon "Засчитаем как аванс."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7660
    "Мы зашагали по дорожке в сторону эстрады."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX служебная ремарка, абзац 7661: Фон: ext_path_day — лесная дорожка лагеря днём (стандартный фон БЛ)
    # DOCX 3.0: абзац 7662
    "Я придерживал чехол рукой, чтобы он не мотался из стороны в сторону при ходьбе."
    # DOCX 3.0: абзац 7663
    "Тёмная ткань быстро нагрелась на солнце, металлические пряжки ловили блики, а при каждом шаге внутри еле слышно отзывались струны."
    # DOCX 3.0: абзац 7665
    ns_semyon "А у тебя там что?"
    # DOCX 3.0: абзац 7666
    "Она приподняла сумку за ручки."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7667
    ns_devola "Тетрадь с песнями, запасные струны и всякая мелочёвка."
    # DOCX 3.0: абзац 7667
    ns_devola "Хочу сегодня спокойно перебрать репертуар."
    # DOCX 3.0: абзац 7668
    ns_semyon "Вы же вроде уже выбрали две песни?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7669
    ns_devola "Для вечернего выхода — да."
    # DOCX 3.0: абзац 7669
    ns_devola "Но не играть же весь день по кругу только их."
    # DOCX 3.0: абзац 7670
    "Она расстегнула молнию и показала край довольно пухлой общей тетради."
    # DOCX 3.0: абзац 7671
    "Между страницами веером торчали сложенные листочки и закладки."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7672
    ns_devola "Тут ещё много всего."
    # DOCX 3.0: абзац 7672
    ns_devola "Пару вещей я давно хочу нормально разобрать, да всё руки не доходят."
    # DOCX 3.0: абзац 7673
    ns_semyon "Судя по толщине, ты скорее коллекционируешь песни, чем учишь их."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7674
    "Девола негромко рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7675
    ns_devola "Ой, музыкант у нас выискался."
    # DOCX 3.0: абзац 7675
    ns_devola "Часть я, между прочим, выучила!"
    # DOCX 3.0: абзац 7676
    "Она застегнула сумку обратно."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7677
    ns_devola "Просто у меня вечно так: начинаю разбирать одну песню, по пути вспоминаю другую, перескакиваю на неё… В итоге первую так и бросаю на полпути."
    # DOCX 3.0: абзац 7678
    ns_semyon "Да..."
    # DOCX 3.0: абзац 7678
    ns_semyon "Знакомо, на самом деле."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7679
    ns_devola "Ты тоже играешь?"
    # DOCX 3.0: абзац 7680
    ns_semyon "Нет."
    # DOCX 3.0: абзац 7680
    ns_semyon "Просто профессионально умею начать три дела сразу и ни одного не дотащить до финала."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_teasing_sly_smile',):
        show ns_ed_devola pioneer_teasing_sly_smile as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7681
    "Девола усмехнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7682
    ns_devola "Тогда нам с тобой строго противопоказано браться за что-то общее."
    # DOCX 3.0: абзац 7683
    "Я приподнял гитарный чехол на плече."
    # DOCX 3.0: абзац 7684
    ns_semyon "Ну, пока хотя бы до эстрады дойти получается."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7685
    ns_devola "Уже прогресс."
    # DOCX 3.0: абзац 7686
    "Мы пошли дальше."
    # DOCX 3.0: абзац 7687
    "У поворота пришлось прижаться к краю дорожки, пропуская шумную компанию пионеров."
    # DOCX 3.0: абзац 7688
    "Я развернулся боком, чтобы ненароком не приложить никого гитарным грифом."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7690
    ns_devola "Слушай, ты правда вообще никогда не пробовал играть?"
    # DOCX 3.0: абзац 7691
    ns_semyon "Когда-то пробовал."
    # DOCX 3.0: абзац 7691
    ns_semyon "Даже три аккорда осилил."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7692
    ns_devola "И почему завязал?"
    # DOCX 3.0: абзац 7693
    "Я глянул на свои пальцы."
    # DOCX 3.0: абзац 7694
    ns_semyon "Пальцы болели, звук кошмарный."
    # DOCX 3.0: абзац 7694
    ns_semyon "Послушал себя и решил, что гитарист из меня так себе."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7695
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7696
    ns_devola "У меня поначалу пальцы тоже отваливались."
    # DOCX 3.0: абзац 7697
    "Она повернула левую руку ладонью ко мне, показывая плотные кончики пальцев."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7698
    ns_devola "Потом привыкаешь, и вообще не замечаешь."
    # DOCX 3.0: абзац 7699
    "Я наклонился, разглядывая её руку."
    # DOCX 3.0: абзац 7700
    ns_semyon "И долго привыкала?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7701
    ns_devola "Даже не помню."
    # DOCX 3.0: абзац 7701
    ns_devola "Я тогда больше думала о том, как протащить песню от начала до конца без сбоев, а не про пальцы."
    # DOCX 3.0: абзац 7702
    "Она опустила руку и задумчиво посмотрела на сосны вдоль дорожки."
    # DOCX 3.0: абзац 7703
    "Какое-то время мы шли молча."
    # DOCX 3.0: абзац 7704
    "Девола, похоже, и правда вспомнила, с чего начинала — когда она снова заговорила, голос стал заметно тише и спокойнее."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7705
    ns_devola "Больше всего хотелось научиться играть так, чтобы можно было спокойно петь одновременно."
    # DOCX 3.0: абзац 7705
    ns_devola "А в самом начале стоило мне открыть рот, как я напрочь забывала, какой аккорд идёт дальше."
    # DOCX 3.0: абзац 7706
    ns_semyon "Зато сейчас выходит вполне прилично."
    # DOCX 3.0: абзац 7707
    "Девола резко повернула ко мне голову."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7708
    ns_devola "«Вполне прилично»?"
    # DOCX 3.0: абзац 7709
    "Я посмотрел на её прищур."
    # DOCX 3.0: абзац 7710
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 7710
    ns_semyon "Очень хорошо."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7711
    ns_devola "Вот это уже другой разговор."
    # DOCX 3.0: абзац 7712
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 7714
    "Понятно, с музыкальной критикой здесь надо держать ухо востро."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7716
    "Через пару десятков шагов ремень снова сполз с плеча."
    # DOCX 3.0: абзац 7717
    "Я притормозил, закинул его обратно и перехватил чехол поудобнее."
    # DOCX 3.0: абзац 7718
    "Заметив, что я отстал, Девола тоже остановилась."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7719
    ns_devola "Тяжёлая?"
    # DOCX 3.0: абзац 7720
    ns_semyon "Нет, просто непривычно."
    # DOCX 3.0: абзац 7720
    ns_semyon "Обычно у меня за плечом болтается что-то менее ценное."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7721
    ns_devola "Например?"
    # DOCX 3.0: абзац 7722
    ns_semyon "Обычная сумка."
    # DOCX 3.0: абзац 7722
    ns_semyon "Её хотя бы не страшно случайно приложить об угол."
    # DOCX 3.0: абзац 7723
    "Девола посмотрела на гитарный чехол."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7724
    ns_devola "Если плечо устанет — скажи."
    # DOCX 3.0: абзац 7724
    ns_devola "Я сама понесу."
    # DOCX 3.0: абзац 7725
    ns_semyon "Да всё нормально."
    # DOCX 3.0: абзац 7725
    ns_semyon "Тут уже рукой подать."
    # DOCX 3.0: абзац 7726
    "Мы двинулись дальше."
    # DOCX 3.0: абзац 7727
    "Вскоре между деревьями показалась крыша эстрады."
    # DOCX 3.0: абзац 7728
    "Девола глянула в ту сторону и немного сбавила шаг."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7729
    ns_devola "Слушай, Семён."
    # DOCX 3.0: абзац 7730
    ns_semyon "М?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7731
    ns_devola "Ты вчера правда просто музыку пришёл послушать?"
    # DOCX 3.0: абзац 7732
    "Вопрос прозвучал неожиданно серьёзно."
    # DOCX 3.0: абзац 7733
    ns_semyon "Ну да."
    # DOCX 3.0: абзац 7733
    ns_semyon "Услышал гитару, вспомнил, что ты днём звала, вот и дошёл."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7734
    ns_devola "Так потом мог спокойно уйти."
    # DOCX 3.0: абзац 7734
    ns_devola "Мы же с Пополой больше ничего не просили."
    # DOCX 3.0: абзац 7735
    "После проверки акустики меня действительно никто не задерживал."
    # DOCX 3.0: абзац 7736
    ns_semyon "А зачем уходить, если мне понравилось?"
    # DOCX 3.0: абзац 7737
    "Девола пару мгновений помолчала."
    # DOCX 3.0: абзац 7738
    "Потом посмотрела на меня с очень тёплой, без всякой подколки улыбкой."
    $ ns_reveal_name('devola')
    # DOCX служебная ремарка, абзац 7739: Спрайт: Девола — мягкая, искренняя улыбка
    # DOCX 3.0: абзац 7740
    ns_devola "Вот это мне как раз и понравилось."
    # DOCX 3.0: абзац 7741
    ns_semyon "Что именно?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7742
    ns_devola "Что остался."
    # DOCX 3.0: абзац 7742
    ns_devola "Не просто помог, кинул дежурное «молодцы, здорово поёте» и побежал дальше."
    # DOCX 3.0: абзац 7742
    ns_devola "А реально сидел и слушал."
    # DOCX 3.0: абзац 7743
    "Она легонько качнула сумкой в руке."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7744
    ns_devola "Попола тоже обрадовалась."
    # DOCX 3.0: абзац 7744
    ns_devola "Мы ведь обычно сами для себя поём."
    # DOCX 3.0: абзац 7750
    ns_semyon "Если честно, я вчера вообще не собирался так поздно засиживаться."
    # DOCX 3.0: абзац 7750
    ns_semyon "Просто уходить не хотелось."
    # DOCX 3.0: абзац 7751
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7752
    ns_devola "Значит, мы с Пополой не зря ещё пару песен докинули."
    # DOCX 3.0: абзац 7753
    ns_semyon "Точно не зря."
    # DOCX 3.0: абзац 7754
    "Она ускорила шаг."
    hide ns_ed_frame
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 7755: Переход: выход к эстраде
    # DOCX служебная ремарка, абзац 7756: Фон: ext_stage_big_day — лагерная эстрада днём, солнечный свет (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 7757: Звук: голоса и хлопки репетирующих на сцене пионеров
    # DOCX 3.0: абзац 7758
    "Когда мы подошли к эстраде, на досках сцены ещё шли чьи-то занятия."
    # DOCX 3.0: абзац 7760
    "Девола остановилась у крайнего ряда скамеек и посмотрела на часы."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7761
    ns_devola "Рановато мы пришли."
    # DOCX 3.0: абзац 7762
    ns_semyon "Попола ещё на волейболе?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7763
    ns_devola "Наверняка."
    # DOCX 3.0: абзац 7763
    ns_devola "Они только после обеда собирались начать."
    # DOCX 3.0: абзац 7764
    "Она окинула взглядом площадку."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7765
    ns_devola "Ладно, найду пока тихий угол, где можно спокойно посидеть."
    # DOCX 3.0: абзац 7766
    "Девола свернула к скамейке в тени, немного в стороне от сцены."
    # DOCX 3.0: абзац 7767
    "Я пошёл за ней."
    # DOCX 3.0: абзац 7768
    "Поставив сумку на край, она проверила, нет ли на досках песка, и смахнула ладонью пару хвоинок."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7769
    ns_devola "Вот сюда клади."
    # DOCX 3.0: абзац 7770
    "Я снял чехол с плеча и аккуратно уложил гитару вдоль скамейки."
    # DOCX 3.0: абзац 7771
    "Девола тут же подобрала ремень, чтобы не волочился по земле, и немного сдвинула чехол ближе к себе, освобождая место."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7772
    ns_devola "Всё."
    # DOCX 3.0: абзац 7772
    ns_devola "Груз доставлен в целости и сохранности."
    # DOCX 3.0: абзац 7773
    "Я покрутил освободившимся плечом."
    # DOCX 3.0: абзац 7774
    ns_semyon "Спасибо за оказанное доверие."
    # DOCX 3.0: абзац 7775
    "Девола открыла сумку, вытащила свою толстую тетрадь и принялась листать страницы."
    # DOCX 3.0: абзац 7776
    "Я сел рядом и заглянул в записи."
    # DOCX 3.0: абзац 7777
    "Часть строк была перечёркнута, сбоку теснились мелкие карандашные пометки."
    # DOCX 3.0: абзац 7778
    ns_semyon "И это всё песни?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7779
    ns_devola "В основном."
    # DOCX 3.0: абзац 7779
    ns_devola "Вот, глянь…"
    # DOCX 3.0: абзац 7780
    "Она остановилась на одном из разворотов."
    # DOCX 3.0: абзац 7781
    "Над несколькими строчками текста шли аккорды, а ниже оставался приличный чистый кусок страницы."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7782
    ns_devola "Эту давно хочу довести до ума."
    # DOCX 3.0: абзац 7782
    ns_devola "Только никак не определюсь со вступлением."
    # DOCX 3.0: абзац 7783
    "Она пробежала глазами строки и вполголоса напела короткий отрывок мелодии."
    # DOCX 3.0: абзац 7784
    "Потом оборвала себя и снова уткнулась в тетрадь."
    # DOCX 3.0: абзац 7785
    ns_devola "Не-а."
    # DOCX 3.0: абзац 7785
    ns_devola "Здесь лучше иначе повернуть."
    # DOCX 3.0: абзац 7786
    "Она выудила из сумки карандаш и поправила одну из пометок."
    # DOCX 3.0: абзац 7787
    "Я дождался, пока она закончит."
    # DOCX 3.0: абзац 7788
    ns_semyon "Это вы сегодня на вечере сыграете?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7789
    ns_devola "Нет."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7789
    ns_devola "Эту я пока сама для себя разбираю."
    # DOCX 3.0: абзац 7790
    "Она подняла на меня взгляд."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7791
    ns_devola "Хочется попробовать что-то другое."
    # DOCX 3.0: абзац 7791
    ns_devola "Не совсем такое, как мы обычно с Пополой поём."
    # DOCX 3.0: абзац 7792
    ns_semyon "А какое именно?"
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_serious',):
        show ns_ed_devola pioneer_idle_serious as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7793
    "Девола на миг задумалась."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7794
    ns_devola "Да я пока сама толком не сформулирую."
    # DOCX 3.0: абзац 7794
    ns_devola "Сначала надо услышать, как оно вообще зазвучит."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7796
    ns_devola "Если доведу до нормального вида — сыграю тебе как-нибудь."
    # DOCX 3.0: абзац 7796
    ns_devola "После репетиции или в другой день, когда оба будем свободны."
    # DOCX 3.0: абзац 7797
    ns_semyon "Давай."
    # DOCX 3.0: абзац 7797
    ns_semyon "Будет интересно послушать."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 7798
    # LIT31: redundant observation omitted.
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7799
    ns_devola "Только сразу предупреждаю: она ещё сырая."
    # DOCX 3.0: абзац 7800
    ns_semyon "Не страшно."
    # DOCX 3.0: абзац 7800
    ns_semyon "Вчера вы один припев два раза подряд прогнали, и я не жаловался."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7801
    ns_devola "Значит, появился отличный повод наконец её закончить."
    # DOCX 3.0: абзац 7802
    "Она заложила нужную страницу обрывком листка и захлопнула тетрадь."
    # DOCX 3.0: абзац 7803
    "Я глянул на часы."
    # DOCX 3.0: абзац 7804
    "До трёх оставалось всего несколько минут."
    # DOCX 3.0: абзац 7805
    "Со стороны аллеи уже доносились голоса подходящих пионеров."
    # DOCX 3.0: абзац 7806
    ns_semyon "Ну вот, скоро тут начнётся великое переселение скамеек."
    # DOCX 3.0: абзац 7807
    "Девола глянула на гитару рядом с собой."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7808
    ns_devola "Тогда хорошо, что мы сразу устроились в стороне от сцены."
    # DOCX 3.0: абзац 7809
    "Она поставила сумку вплотную к чехлу."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7810
    ns_devola "Я пока здесь посижу."
    # DOCX 3.0: абзац 7810
    ns_devola "Покопаюсь в записях, а как Попола подойдёт, решим, где репетировать."
    # DOCX 3.0: абзац 7813
    ns_semyon "Значит, музыкальное имущество сдано под роспись."
    # DOCX 3.0: абзац 7813
    ns_semyon "Моя миссия выполнена."
    # DOCX 3.0: абзац 7814
    "Девола подняла голову."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7815
    ns_devola "Спасибо, Семён."
    # DOCX 3.0: абзац 7815
    ns_devola "И за гитару, и за то, что прошёлся со мной."
    # DOCX 3.0: абзац 7816
    ns_semyon "Всегда пожалуйста."
    # DOCX 3.0: абзац 7817
    "Я встал со скамейки."
    # DOCX 3.0: абзац 7818
    "Девола раскрыла тетрадь на заложенной странице."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 7821
    "Она принялась что-то дописывать карандашом."
    # DOCX 3.0: абзац 7822
    "Я отошёл к соседнему ряду скамеек, где хватало свободного места, чтобы спокойно дождаться остальных."
    # DOCX 3.0: абзац 7823
    "Уселся с краю, вытянул ноги и стал смотреть на сцену."
    # DOCX 3.0: абзац 7824
    "Наконец-то можно было на пару минут просто выдохнуть."
    # DOCX 3.0: абзац 7825
    "Из-за спины донеслось тихое, неторопливое напевание."
    # DOCX 3.0: абзац 7826
    "Я обернулся."
    # DOCX 3.0: абзац 7827
    "Девола, склонившись над тетрадью, вполголоса пробовала новый вариант мелодии."
    # DOCX 3.0: абзац 7828
    "Я послушал пару мгновений, улыбнулся и снова повернулся к площадке."
    # DOCX 3.0: абзац 7829
    "Мешать ей сейчас точно не хотелось."
    jump ns_ed_2_02859
