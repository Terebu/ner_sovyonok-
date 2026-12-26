# -*- coding: utf-8 -*-
label ns_lit_d5_popgb:
    $ save_name = "D5-POPGB · Травы, чай и старый плед"
    $ ns_v611_scene = "D5-POPGB"
    $ ns_d1_scene_name = "Травы, чай и старый плед"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    window hide
    menu:
        "Подвинуться ближе и лечь рядом, глядя на сосны: «Тогда давай проверим, как это работает":
            # DOCX 3.0: абзац 34630
            "Я глянул на свободный край пледа рядом с Пополой и перебрался поближе."
            # DOCX 3.0: абзац 34631
            ns_semyon "Тогда давай проверим, как это работает."
            # DOCX 3.0: абзац 34632
            "Опираясь на здоровую правую руку, я осторожно лёг на спину и вытянул ноги."
            # DOCX 3.0: абзац 34632
            "Попола проследила за мной, улыбнулась и тоже опустилась рядом."
            # DOCX 3.0: абзац 34632
            "Над нами сомкнулись высокие сосновые кроны."
            # DOCX 3.0: абзац 34632
            "Между тёмными ветвями проглядывало чистое голубое небо, а солнечные пятна медленно ползли по рыжим стволам."
            # DOCX 34633: AMB ветер в сосновых кронах
            $ ns_play_ambience('ambience_forest_day')
            # DOCX 3.0: абзац 34634
            "Ветер прошёлся по хвое."
            # DOCX 3.0: абзац 34634
            "Несколько верхних веток качнулись, на миг перекрывая голубой просвет."
            # DOCX 3.0: абзац 34635
            ns_semyon "А ведь и правда неплохо."
            # DOCX 3.0: абзац 34636
            ns_popola "Я же говорила."
            # DOCX 3.0: абзац 34637
            ns_semyon "Только один вопрос."
            # DOCX 3.0: абзац 34637
            ns_semyon "На сосны надо смотреть по какой-то специальной инструкции?"
            # DOCX 3.0: абзац 34638
            "Попола повернула ко мне голову."
            # DOCX 3.0: абзац 34639
            ns_popola "Нет, Семён."
            # DOCX 3.0: абзац 34639
            ns_popola "Сегодня можно даже не проверять, правильно ли ты на них смотришь."
            # DOCX 3.0: абзац 34640
            "Я снова перевёл взгляд вверх."
            # DOCX 3.0: абзац 34641
            ns_semyon "Тогда точно работает."
            # DOCX 3.0: абзац 34642
            "Попола тихонько рассмеялась и тоже уставилась в небо."
            # DOCX 3.0: абзац 34642
            "Какое-то время мы просто лежали молча."
            # DOCX 3.0: абзац 34642
            "Впервые за весь день никуда не хотелось дёргаться."
            # DOCX 3.0: абзац 34642
            "Даже мысль о скором обеде пока не заставляла вскакивать с места."
            # DOCX 3.0: абзац 34642
            "Попола повернулась на бок и опёрлась локтем о плед."
            # DOCX 3.0: абзац 34643
            ns_popola "Ну что, испытание закончили?"
            # DOCX 3.0: абзац 34644
            "Я повернул к ней голову."
            # DOCX 3.0: абзац 34645
            ns_semyon "Сосны проверку прошли."
            # DOCX 3.0: абзац 34646
            "Она улыбнулась и села."
            # DOCX 3.0: абзац 34646
            "Я опёрся правой ладонью о ткань, приподнялся и устроился рядом."
            # DOCX 34647: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
        "Пошутить, что с таким чаем и книгой можно вообще забыть про ужин":
            # DOCX 3.0: абзац 34649
            "На дальнем углу пледа лежала книга."
            # DOCX 3.0: абзац 34649
            "Рядом стоял термос."
            # DOCX 3.0: абзац 34650
            ns_semyon "Знаешь, с таким чаем и книгой можно вообще забыть про ужин."
            # DOCX 3.0: абзац 34651
            "Попола проследила за моим взглядом."
            # DOCX 3.0: абзац 34652
            ns_popola "А ты собирался почитать?"
            # DOCX 3.0: абзац 34653
            ns_semyon "А почему бы и нет?"
            # DOCX 3.0: абзац 34653
            ns_semyon "Ты так убедительно расписывала длинные романы."
            # DOCX 3.0: абзац 34654
            "Я протянул здоровую правую руку и взял книгу с края пледа."
            # DOCX 3.0: абзац 34654
            "Раскрыл её где-то посередине и пробежал глазами несколько строчек."
            # DOCX 3.0: абзац 34654
            "Попола наблюдала за мной с тихой улыбкой."
            # DOCX 3.0: абзац 34655
            ns_popola "Ну как?"
            # DOCX 3.0: абзац 34656
            "Я перевернул страницу."
            # DOCX 3.0: абзац 34657
            ns_semyon "Пока непонятно."
            # DOCX 3.0: абзац 34657
            ns_semyon "Похоже, я пропустил завязку."
            # DOCX 3.0: абзац 34658
            ns_popola "Всего-то половину книги."
            # DOCX 3.0: абзац 34659
            ns_semyon "Пустяки."
            # DOCX 3.0: абзац 34659
            ns_semyon "Главное, что до финала ещё далеко."
            # DOCX 3.0: абзац 34660
            "Она рассмеялась."
            # DOCX 3.0: абзац 34660
            "Я пролистал ещё пару страниц, захлопнул книгу и вернул её на место рядом с блокнотом."
            # DOCX 3.0: абзац 34661
            ns_semyon "Ладно."
            # DOCX 3.0: абзац 34661
            ns_semyon "Пожалуй, оставлю чтение человеку, который в курсе, с чего история вообще начиналась."
            # DOCX 3.0: абзац 34662
            ns_popola "Зато ты хотя бы немного передохнул."
            # DOCX 3.0: абзац 34663
            "Я оглядел тихий затенённый сад."
            # DOCX 3.0: абзац 34664
            ns_semyon "А ведь и правда."
            # DOCX 3.0: абзац 34665
            "Я вытянул ноги и снова откинулся спиной на ствол сосны."
            # DOCX 3.0: абзац 34665
            "Попола устроилась поудобнее, и мы ещё немного посидели под шум ветра."
    window auto
    # DOCX 3.0: абзац 34667
    "Попола взглянула на чашку с травяным настоем, стоявшую на земле у самого пледа."
    # DOCX 3.0: абзац 34668
    ns_popola "Похоже, чай уже заварился."
    # DOCX 3.0: абзац 34669
    "Она аккуратно подняла крышку-чашку левой рукой и поднесла к лицу."
    # DOCX 3.0: абзац 34669
    "Сначала вдохнула пар, потом сделала маленький глоток."
    # DOCX 3.0: абзац 34670
    ns_popola "Вот теперь можно пить."
    # DOCX 3.0: абзац 34671
    "Она протянула чашку мне."
    # DOCX 3.0: абзац 34671
    "Я перехватил её правой рукой и осторожно пригубил."
    # DOCX 3.0: абзац 34671
    "Настой ещё держал тепло."
    # DOCX 3.0: абзац 34671
    "Вкус оказался непривычным, с лёгкой терпкостью, а после глотка оставался чистый травяной запах."
    # DOCX 3.0: абзац 34672
    ns_semyon "Вкусно."
    # DOCX 3.0: абзац 34672
    ns_semyon "Правда, я так и не угадал, что ты туда намешала."
    # DOCX 3.0: абзац 34673
    ns_popola "Ничего мудрёного."
    # DOCX 3.0: абзац 34673
    ns_popola "Просто травы, которые я заранее собрала."
    # DOCX 3.0: абзац 34674
    "Я вернул ей чашку."
    # DOCX 3.0: абзац 34675
    ns_semyon "Значит, всё-таки подготовилась к нашему дню без расписания."
    # DOCX 3.0: абзац 34676
    "Попола покосилась на термос."
    # DOCX 3.0: абзац 34677
    ns_popola "Я ведь не обещала совсем разучиться планировать."
    # DOCX 3.0: абзац 34678
    ns_semyon "А я уж было поверил."
    # DOCX 3.0: абзац 34679
    "Она улыбнулась и допила остаток чая."
    # DOCX 3.0: абзац 34679
    "Ещё какое-то время мы болтали о самых обычных мелочах."
    # DOCX 3.0: абзац 34679
    "Попола рассказала, что любит этот садик именно за тишину."
    # DOCX 3.0: абзац 34679
    "Я признался, что за все смены даже не подозревал о таком закутке за медпунктом."
    # DOCX 3.0: абзац 34680
    ns_popola "Здесь хорошо, когда хочется ненадолго спрятаться от суеты."
    # DOCX 3.0: абзац 34681
    ns_semyon "Главное, чтобы тебя потом не бросились искать по всему лагерю."
    # DOCX 3.0: абзац 34682
    ns_popola "Сегодня Девола знает, что я отдыхаю."
    # DOCX 3.0: абзац 34683
    "Она посмотрела прямо на меня."
    # DOCX 3.0: абзац 34684
    ns_popola "И, кажется, впервые за долгое время мне не приходится придумывать для этого оправдание."
    # DOCX 3.0: абзац 34685
    "Я кивнул."
    # DOCX 3.0: абзац 34686
    ns_semyon "Отличный повод этим воспользоваться."
    # DOCX 3.0: абзац 34687
    "Солнце тем временем ушло дальше за сосны."
    # DOCX 3.0: абзац 34687
    "Широкая тень накрыла уже почти весь плед, и в воздухе стало ощутимо прохладнее."
    # DOCX 3.0: абзац 34687
    "Попола подняла взгляд к верхушкам деревьев."
    # DOCX 3.0: абзац 34688
    ns_popola "Даже не заметила, куда делось время."
    # DOCX 3.0: абзац 34689
    ns_semyon "А мы вроде и не собирались его считать."
    # DOCX 3.0: абзац 34690
    "Попола посмотрела на меня и улыбнулась."
    # DOCX 3.0: абзац 34691
    ns_popola "Верно."
    # DOCX 3.0: абзац 34692
    "Она немного помолчала, потом снова повернулась ко мне."
    # DOCX 3.0: абзац 34693
    ns_popola "Семён, а ты вечером занят?"
    # DOCX 3.0: абзац 34694
    "Я прикинул свои планы — точнее, их полное отсутствие."
    # DOCX 3.0: абзац 34695
    ns_semyon "Пока свободен."
    # DOCX 3.0: абзац 34695
    ns_semyon "А что?"
    # DOCX 3.0: абзац 34696
    ns_popola "Может, заглянешь ко мне на крыльцо медпункта?"
    # DOCX 3.0: абзац 34696
    ns_popola "Посидим ещё немного, если захочешь."
    # DOCX 3.0: абзац 34697
    ns_semyon "Можно."
    # DOCX 3.0: абзац 34697
    ns_semyon "Только сразу договариваемся: никаких медицинских процедур."
    # DOCX 3.0: абзац 34698
    "Попола рассмеялась."
    # DOCX 3.0: абзац 34699
    ns_popola "Договорились."
    # DOCX 3.0: абзац 34699
    ns_popola "Никаких процедур."
    # DOCX 3.0: абзац 34700
    "Я глянул на сумку и термос."
    # DOCX 3.0: абзац 34701
    ns_semyon "Ну что, будем сворачиваться?"
    # DOCX 3.0: абзац 34702
    ns_popola "Да, пожалуй."
    # DOCX 3.0: абзац 34702
    ns_popola "Скоро уже обед."
    # DOCX 3.0: абзац 34703
    "Она поставила пустую крышку-чашку на землю и взяла книгу."
    # DOCX 3.0: абзац 34703
    "Я подал ей блокнот, лежавший с краю."
    # DOCX 3.0: абзац 34703
    "Попола раскрыла сумку и убрала внутрь сначала книгу, потом блокнот."
    # DOCX 3.0: абзац 34703
    "Затем проверила, плотно ли закручена пробка термоса, навинтила обратно крышку-чашку и опустила термос следом."
    # DOCX 3.0: абзац 34703
    "Застегнув сумку, она поднялась с пледа."
    # DOCX 3.0: абзац 34703
    "Я тоже встал, опираясь на здоровую правую руку."
    # DOCX 3.0: абзац 34703
    "Попола взялась за дальний край ткани."
    # DOCX 3.0: абзац 34704
    ns_popola "Поможешь сложить?"
    # DOCX 3.0: абзац 34705
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 34706
    "Я подхватил противоположный угол правой рукой."
    # DOCX 3.0: абзац 34706
    "Мы приподняли плед над землёй, стряхнули с него несколько сухих хвоинок и сложили пополам."
    # DOCX 3.0: абзац 34706
    "Попола перехватила края, а я помог свернуть его ещё раз."
    # DOCX 3.0: абзац 34706
    "Она отнесла плед к ограде и повесила обратно на прежнюю перекладину."
    # DOCX 3.0: абзац 34707
    ns_popola "Вот теперь порядок."
    # DOCX 3.0: абзац 34708
    "Она подхватила сумку и закинула ремень на плечо."
    # DOCX 3.0: абзац 34708
    "Мы направились к садовой калитке."
    # DOCX 34709: SFX скрип садовой калитки
    # DOCX 3.0: абзац 34710
    "Попола открыла створку и вышла первой."
    # DOCX 3.0: абзац 34710
    "Я шагнул следом, прикрыл калитку и опустил щеколду на место."
    # DOCX 34711: BG дорожка за медпунктом, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_aidpost_day', 'ext_aidpost_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_aidpost_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_aidpost_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 34711: AMB дневные звуки лагеря
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 34712
    "Мы пошли вдоль стены медпункта."
    # DOCX 3.0: абзац 34712
    "Впереди тропинка раздваивалась: одна ветка вела обратно к площади, другая — к крыльцу."
    # DOCX 3.0: абзац 34712
    "Попола остановилась у знакомого поворота, поправила ремень сумки и кивнула на узкую дорожку, огибавшую сосны."
    # DOCX 3.0: абзац 34713
    ns_popola "Через этот поворот тише."
    # DOCX 3.0: абзац 34713
    ns_popola "Пойдём со мной?"
    # DOCX 3.0: абзац 34714
    "Я свернул за ней."
    # DOCX 34715: HIDE Попола
    hide ns_d1_popola
    if renpy.showing('ns_d1_twob'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twob as ns_d1_twob at Transform(xpos=(.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twob as ns_d1_twob at ns_middle((.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_nines'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_nines as ns_d1_nines at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_nines as ns_d1_nines at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_a2'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_a2 as ns_d1_a2 at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_a2 as ns_d1_a2 at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_sixo'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_sixo as ns_d1_sixo at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_sixo as ns_d1_sixo at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_twentyone'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twentyone as ns_d1_twentyone at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twentyone as ns_d1_twentyone at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_white'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_white as ns_d1_white at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_white as ns_d1_white at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_devola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_devola as ns_d1_devola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_devola as ns_d1_devola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_popola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_popola as ns_d1_popola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_popola as ns_d1_popola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 34715: JUMP V6D5_POP_SEAM
    jump ns_lit_d5_popseam
