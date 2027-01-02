# -*- coding: utf-8 -*-
label ns_ed_1_01648:
    pass
    $ save_name = "Сцена 2. Медпункт"
    $ ns_d1_scene_name = "Сцена 2. Медпункт"
    $ ns_v611_scene = "Сцена 2. Медпункт"
    # Музыкальный акцент: Неспешная совместная помощь в медпункте.
    play music "mods/Nier sovyonok/audio/ost/green_tea.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["green_tea"])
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
    # DOCX служебная ремарка, абзац 2604: Переход: dissolve
    # DOCX служебная ремарка, абзац 2605: Фон: ext_houses_day — солнечная дорожка от жилых домиков к умывальникам и медпункту, день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 2606: Музыка: лёгкая дневная тема лагеря
    # DOCX 3.0: абзац 2607
    "Я закинул полотенце на плечо и пошёл в сторону умывальников."
    # DOCX 3.0: абзац 2608
    "На улице уже заметно припекало: деревянные стены домиков прогрелись, пахло нагретой хвоей."
    # DOCX 3.0: абзац 2609
    "По дорожкам то и дело проходили пионеры, каждый со своими делами."
    # DOCX служебная ремарка, абзац 2610: Переход: dissolve
    # DOCX служебная ремарка, абзац 2611: Фон: ext_aidpost_day — крыльцо медпункта «Совёнка», солнечный день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 2612: Спрайт: на крыльце стоит Попола, придерживая открытую дверь и заглядывая внутрь
    # DOCX 3.0: абзац 2613
    "Проходя мимо медпункта, я заметил Пополу."
    # DOCX 3.0: абзац 2614
    "Она стояла на крыльце, придерживала открытую дверь и смотрела внутрь."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2615
    ns_popola "Немного левее."
    # DOCX 3.0: абзац 2615
    ns_popola "Иначе угол заденешь."
    # DOCX 3.0: абзац 2616
    "Изнутри донёсся приглушённый голос её сестры."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2617
    ns_devola "Я бы с радостью, если бы видела хоть что-нибудь перед носом."
    # DOCX служебная ремарка, абзац 2618: Спрайт: в дверном проёме появляется Девола с огромной картонной коробкой, закрывающей ей обзор
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 2619
    "В проёме показалась Девола с такой здоровой картонной коробкой, что из-за неё торчали только рыжие волосы и макушка."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2620
    ns_popola "Стой."
    # DOCX 3.0: абзац 2620
    ns_popola "Перед тобой ступенька."
    # DOCX 3.0: абзац 2621
    "Девола замерла на пороге."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2622
    ns_devola "Замечательно."
    # DOCX 3.0: абзац 2622
    ns_devola "А поставить её куда-нибудь можно, пока руки не отвалились?"
    # DOCX 3.0: абзац 2623
    "Попола оглядела узкое крыльцо, прикидывая, как перехватить коробку, не отпуская дверь."
    # DOCX 3.0: абзац 2624
    "Я подошёл ближе."
    # DOCX 3.0: абзац 2625
    ns_semyon "Давайте дверь подержу."
    # DOCX 3.0: абзац 2626
    "Попола обернулась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2627
    ns_popola "О, Семён."
    # DOCX 3.0: абзац 2627
    ns_popola "Доброе утро ещё раз."
    # DOCX 3.0: абзац 2628
    "Я взялся за ручку, освобождая ей проход."
    # DOCX 3.0: абзац 2629
    "Попола тут же шагнула к сестре и подхватила коробку с другой стороны."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2630
    ns_popola "Теперь осторожно."
    # DOCX 3.0: абзац 2630
    ns_popola "На счёт три."
    # DOCX 3.0: абзац 2631
    ns_devola "Готова."
    # DOCX 3.0: абзац 2632
    ns_popola "Раз."
    # DOCX 3.0: абзац 2632
    ns_popola "Два."
    # DOCX 3.0: абзац 2632
    ns_popola "Три!"
    # DOCX 3.0: абзац 2633
    "Они вместе приподняли коробку и аккуратно спустились со ступенек."
    # DOCX 3.0: абзац 2635
    "Попола первой спустилась на землю и помогла сестре поставить груз прямо у стены медпункта."
    # DOCX служебная ремарка, абзац 2636: Звук: глухой стук тяжёлой картонной коробки о землю
    # DOCX 3.0: абзац 2637
    "Девола выпрямилась и потрясла уставшими кистями."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2638
    ns_devola "Спасибо, Семён."
    # DOCX 3.0: абзац 2638
    ns_devola "А то я уже готовилась осваивать ходьбу по приборам."
    # DOCX 3.0: абзац 2639
    ns_semyon "Не за что."
    # DOCX 3.0: абзац 2639
    ns_semyon "Главное, что донесли без потерь."
    # DOCX 3.0: абзац 2640
    ns_devola "Пока что."
    # DOCX 3.0: абзац 2641
    "Она глянула на коробку и приподняла картонную крышку."
    # DOCX 3.0: абзац 2642
    ns_devola "Ну, любуйся."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2643
    "Я заглянул внутрь."
    # DOCX 3.0: абзац 2644
    "Стопки полотенец, простыней и старых сложенных покрывал."
    # DOCX 3.0: абзац 2645
    ns_semyon "Богато живёте."
    # DOCX 3.0: абзац 2646
    ns_devola "Ещё бы."
    # DOCX 3.0: абзац 2646
    ns_devola "Чистое золото."
    # DOCX 3.0: абзац 2647
    "Попола вытащила верхнюю простыню и внимательно проверила шов."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2648
    ns_popola "Разбираем бельё."
    # DOCX 3.0: абзац 2648
    ns_popola "Надо отделить то, чем ещё можно пользоваться, от того, что пора списать."
    # DOCX 3.0: абзац 2649
    "Девола вытащила из коробки полотенце и развернула его."
    # DOCX 3.0: абзац 2650
    "Прямо посередине зияла приличная дыра."
    # DOCX служебная ремарка, абзац 2651: Спрайт: Девола просовывает палец в дырку полотенца и весело ухмыляется
    # DOCX 3.0: абзац 2652
    "Девола без колебаний просунула в неё палец и подняла полотенце повыше."
    # DOCX 3.0: абзац 2653
    ns_devola "Вот, пожалуйста."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2653
    ns_devola "Отличный экземпляр."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2654
    ns_devola "Полотенце с улучшенной вентиляцией."
    # DOCX 3.0: абзац 2655
    "Попола спокойно глянула на сестру."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2656
    ns_popola "Отложи."
    # DOCX 3.0: абзац 2656
    ns_popola "На хозяйственные нужды ещё пригодится."
    # DOCX 3.0: абзац 2657
    "Девола сложила полотенце и кинула сверху на коробку."
    # DOCX 3.0: абзац 2658
    "Потом перевела взгляд на моё плечо с перекинутым полотенцем."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2659
    ns_devola "А ты сам куда собрался?"
    # DOCX 3.0: абзац 2660
    ns_semyon "К умывальникам."
    # DOCX 3.0: абзац 2660
    ns_semyon "После прогулки решил руки помыть."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2661
    ns_popola "Можешь у нас."
    # DOCX 3.0: абзац 2661
    ns_popola "Вода есть."
    # DOCX 3.0: абзац 2662
    ns_semyon "Удобно."
    # DOCX 3.0: абзац 2662
    ns_semyon "Тогда и правда не пойду лишний круг."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 2663
    "Попола приоткрыла дверь, пропуская меня внутрь."
    hide ns_ed_frame
    $ ns_background('int_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_medstation_inside_day')
    # DOCX служебная ремарка, абзац 2664: Переход: dissolve
    # DOCX служебная ремарка, абзац 2665: Фон: int_aidpost_day — помещение медпункта «Совёнка», светлые стены, шкафы, рабочий стол и раковина (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 2666: Музыка: спокойная уютная тема помещения
    # DOCX 3.0: абзац 2667
    "Внутри было заметно прохладнее, чем на улице."
    # DOCX 3.0: абзац 2668
    "Первым делом в нос ударил знакомый больничный запах."
    # DOCX 3.0: абзац 2669
    "Йод, мыло, слабая хлорка — всё то, что намертво въедается в стены любого медпункта."
    # DOCX 3.0: абзац 2670
    "Я машинально глянул на письменный стол."
    # DOCX 3.0: абзац 2671
    "Раньше за ним всегда сидела Виола."
    # DOCX 3.0: абзац 2672
    "У неё на столе вечно стояла кружка остывшего чая, рядом валялась пара журналов, и на любого вошедшего она смотрела так, будто уже прикидывает, какую бы прививку ему вколоть для профилактики."
    # DOCX 3.0: абзац 2673
    "На полках всё было разложено по местам, бинты лежали ровными рядами."
    # DOCX 3.0: абзац 2675
    "Странная штука: лица поменялись целиком, а запахи остались один в один."
    # DOCX 3.0: абзац 2677
    "А вот стол сейчас заняли стопки белья, раскрытая тетрадь и карандаш."
    # DOCX 3.0: абзац 2678
    "Попола указала на раковину в углу."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2679
    ns_popola "Мыло на краю."
    # DOCX 3.0: абзац 2679
    ns_popola "Только своё полотенце потом не забудь."
    # DOCX 3.0: абзац 2680
    ns_semyon "Хорошо."
    # DOCX служебная ремарка, абзац 2681: Звук: шум воды из крана
    # DOCX 3.0: абзац 2682
    "Я подошёл к раковине и открыл кран."
    # DOCX 3.0: абзац 2683
    "Пока смывал пыль с ладоней, Попола вернулась к столу."
    # DOCX 3.0: абзац 2684
    "С крыльца через открытую дверь донёсся голос Деволы."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2685
    ns_devola "Попола, тут ещё одна простыня с пятном."
    # DOCX 3.0: абзац 2685
    ns_devola "Глянешь?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2686
    ns_popola "Сейчас."
    # DOCX 3.0: абзац 2687
    "Я закрыл воду, насухо вытер руки своим полотенцем и повесил его на спинку свободного стула."
    # DOCX 3.0: абзац 2688
    "Попола подошла к двери, забрала у сестры простыню и разложила её на свободном краю стола, осматривая пятно."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2689
    ns_popola "Эту сначала в стирку."
    # DOCX 3.0: абзац 2689
    ns_popola "Пока в список не вноси."
    # DOCX служебная ремарка, абзац 2690: Спрайт: Девола заходит в медпункт и заглядывает в тетрадь на столе
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 2691
    "Девола вошла следом и сунула нос в тетрадь."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2692
    ns_devola "А вот эту стопку мы уже посчитали?"
    # DOCX 3.0: абзац 2693
    "Попола посмотрела туда, куда показала сестра."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2694
    ns_popola "Да."
    # DOCX 3.0: абзац 2694
    ns_popola "Если ты, конечно, не подложила туда ничего сверху."
    # DOCX 3.0: абзац 2695
    "Девола на мгновение замолчала."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2696
    ns_devola "Возможно, подложила."
    # DOCX 3.0: абзац 2697
    "Попола прикрыла глаза и тихо выдохнула."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2698
    ns_popola "Девола…"
    # DOCX 3.0: абзац 2699
    ns_devola "Ну а что?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2699
    ns_devola "Они же все белые и одинаковые!"
    # DOCX 3.0: абзац 2700
    "Я посмотрел на стол."
    # DOCX 3.0: абзац 2702
    "Проверенное бельё лежало вперемешку с непроверенным, и сёстры уже успели сбиться со счёта."
    # DOCX 3.0: абзац 2703
    "Я зашёл в самый разгар бухгалтерии."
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
    # DOCX служебная ремарка, абзац 2704: CHOICE
    # DOCX служебная ремарка, абзац 2705: OPTION «А зачем вы считаете их по несколько раз?»
    # DOCX служебная ремарка, абзац 2706: OPTION «Может, сначала освободим стол?»
    # DOCX служебная ремарка, абзац 2707: END
    # DOCX служебная ремарка, абзац 2708: Вариант 1. Зачем считать несколько раз?
    # DOCX 3.0: абзац 2709
    ns_semyon "Вы серьёзно до сих пор одни и те же простыни считаете?"
    # DOCX 3.0: абзац 2710
    "Девола повернулась ко мне."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2711
    ns_devola "Ага."
    # DOCX 3.0: абзац 2711
    ns_devola "Мы надеялись, что к третьему разу их станет больше."
    # DOCX 3.0: абзац 2712
    "Попола подвинула тетрадь ближе и слегка нахмурилась — явно терпеть не могла, когда в её записях возникала путаница."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2713
    ns_popola "Семён, во втором шкафу нашлось ещё бельё."
    # DOCX 3.0: абзац 2713
    ns_popola "Если посоветуешь что-нибудь дельное, я выслушаю."
    # DOCX 3.0: абзац 2714
    "Я подошёл к столу и заглянул в тетрадь."
    # DOCX 3.0: абзац 2715
    "На странице были расписаны виды белья и числа рядом — судя по всему, каждая считала свою часть, а теперь они пытались склеить это в один список."
    # DOCX 3.0: абзац 2716
    ns_semyon "Ну..."
    # DOCX 3.0: абзац 2716
    ns_semyon "А если каждую проверенную стопку записывать отдельно?"
    # DOCX 3.0: абзац 2716
    ns_semyon "В конце сложить, и всё."
    # DOCX 3.0: абзац 2717
    "Попола перевела взгляд с тетради на бельё."
    # DOCX 3.0: абзац 2718
    ns_popola "То есть не исправлять общую цифру каждый раз?"
    # DOCX 3.0: абзац 2719
    ns_semyon "Ну да."
    # DOCX 3.0: абзац 2719
    ns_semyon "Отдельно столбец для полотенец, отдельно для простыней, отдельно для покрывал."
    # DOCX 3.0: абзац 2720
    ns_semyon "Проверили стопку — записали число и отложили."
    # DOCX 3.0: абзац 2721
    "Я кивнул на край стола."
    # DOCX 3.0: абзац 2722
    ns_semyon "Если найдёте ещё одну, не придётся всё пересчитывать с нуля — просто допишете снизу и сложите."
    # DOCX 3.0: абзац 2723
    "Попола пару секунд смотрела на исчирканную страницу."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 2724
    "Потом перевернула лист и уверенно провела карандашом несколько вертикальных линий."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2725
    ns_popola "Подожди..."
    # DOCX 3.0: абзац 2725
    ns_popola "да."
    # DOCX 3.0: абзац 2725
    ns_popola "Так проще."
    # DOCX 3.0: абзац 2726
    "Она быстро подписала столбцы."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2727
    ns_popola "Разделим по видам и состоянию."
    # DOCX 3.0: абзац 2728
    "Девола заглянула ей через плечо."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2729
    ns_devola "А мне какая роль достаётся?"
    # DOCX 3.0: абзац 2730
    "Попола кивнула на стопку полотенец."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2731
    ns_popola "Проверяй и называй количество."
    # DOCX 3.0: абзац 2731
    ns_popola "Я всё занесу."
    # DOCX 3.0: абзац 2732
    "Девола перевела взгляд на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2733
    ns_devola "Поздравляю, Семён."
    # DOCX 3.0: абзац 2733
    ns_devola "Ты только что реформировал всю нашу систему здравоохранения."
    # DOCX 3.0: абзац 2734
    ns_semyon "Главное, чтобы пациенты не разбежались."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 2735: Спрайт: Девола смеётся и возвращается к полотенцам
    # DOCX 3.0: абзац 2736
    "Девола рассмеялась и взялась за полотенца."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2737
    "Попола подвинула ко мне свободный стул."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2738
    ns_popola "Раз уж у тебя столько хороших идей, поможешь с простынями?"
    # DOCX 3.0: абзац 2739
    "Я глянул на настенные часы."
    # DOCX 3.0: абзац 2740
    "До обеда времени ещё вагон."
    # DOCX 3.0: абзац 2741
    ns_semyon "Да мне, честно говоря, спешить особо некуда."
    # DOCX 3.0: абзац 2742
    "Я сел за стол и придвинул первую стопку."
    # DOCX 3.0: абзац 2743
    "Попола приготовила карандаш."
    # DOCX 3.0: абзац 2744
    ns_popola "Давай с простыней."
    # DOCX 3.0: абзац 2744
    ns_popola "Называй, сколько целых, а я запишу."
    # DOCX 3.0: абзац 2745
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 2746
    "Я взял верхнюю простыню, быстро проверил ткань и отложил в сторону."
    # DOCX 3.0: абзац 2747
    "Работа оказалась простая, но требовала не зевать — главное было не пропустить дырку или пятно."
    # DOCX 3.0: абзац 2748
    "Попола спокойно следила за счётом и аккуратно заносила цифры в нужные колонки."
    # DOCX 3.0: абзац 2749
    "Девола рядом перебирала полотенца, время от времени поднимая очередную стопку и выкрикивая число."
    # DOCX 3.0: абзац 2751
    "Наконец очередь дошла до покрывал."
    # DOCX 3.0: абзац 2752
    "Я пересчитал первую стопку."
    # DOCX 3.0: абзац 2753
    ns_semyon "Семь."
    # DOCX 3.0: абзац 2754
    "Попола внимательно посмотрела на край стола."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2755
    ns_popola "А самое нижнее?"
    # DOCX 3.0: абзац 2756
    "Я приподнял стопку — под ней действительно лежало ещё одно, почти полностью прикрытое складкой."
    # DOCX 3.0: абзац 2757
    ns_semyon "Восемь."
    # DOCX 3.0: абзац 2758
    "Попола спокойно поправила цифру."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2759
    ns_popola "Хорошо, что заметили."
    # DOCX 3.0: абзац 2761
    ns_semyon "Будем считать, что я проверял твою внимательность."
    # DOCX 3.0: абзац 2762
    "Она подняла на меня глаза и мягко улыбнулась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2763
    ns_popola "Тогда предупреждал бы заранее."
    # DOCX 3.0: абзац 2764
    ns_semyon "Какой же смысл в проверке, если про неё предупреждать?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2765
    "Попола тихо рассмеялась и вернулась к тетради."
    # DOCX 3.0: абзац 2766
    "Мы быстро добили остаток."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2767
    "Когда последнее покрывало перекочевало в сторону, Попола развернула тетрадь ко мне."
    # DOCX 3.0: абзац 2768
    ns_popola "Глянешь?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2768
    ns_popola "Ничего не упустили?"
    # DOCX 3.0: абзац 2769
    "Я пробежался глазами по столбцам: полотенца, простыни, покрывала — всё сходилось."
    # DOCX 3.0: абзац 2770
    ns_semyon "Вроде всё точно."
    # DOCX 3.0: абзац 2771
    "Она перепроверила итоговую строчку и закрыла тетрадь."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2772
    ns_popola "Спасибо, Семён."
    # DOCX 3.0: абзац 2772
    ns_popola "Так действительно оказалось гораздо проще."
    # DOCX 3.0: абзац 2773
    "Девола, услышав это, торжественно подняла последнее полотенце."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2774
    ns_devola "А теперь предлагаю отметить победу и больше никогда ничего не пересчитывать."
    # DOCX 3.0: абзац 2775
    "Попола протянула руку за полотенцем."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2776
    ns_popola "До следующей поставки."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2777
    ns_devola "Вот умеешь ты испортить торжественный момент."
    # Музыкальный акцент: Совместная работа завершена; оставить передышку и разговор без бесконечной темы.
    stop music fadeout 2.0
    # DOCX 3.0: абзац 2778
    "Я откинулся на спинку стула."
    # DOCX 3.0: абзац 2779
    "Кажется, впервые за все смены общественно полезный труд настиг меня без участия вожатой."
    # DOCX 3.0: абзац 2780
    "Никто не командовал, никто не грозил нарядами."
    # DOCX 3.0: абзац 2782
    "Причём с сёстрами работать оказалось неожиданно легко: Попола спокойно держит весь порядок в руках, а Девола не даёт всему превратиться в скучную казёнщину."
    jump ns_ed_1_01840
label ns_ed_1_01781:
    pass
    $ ns_edition_flags['day1_linen_help'] = 1
    # DOCX служебная ремарка, абзац 2785: Вариант 2. Освободить стол
    # DOCX 3.0: абзац 2786
    ns_semyon "Может, сначала разгрузим стол?"
    # DOCX 3.0: абзац 2786
    ns_semyon "А то у вас тут всё вперемешку."
    # DOCX 3.0: абзац 2787
    "Девола окинула взглядом заваленную столешницу."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2788
    ns_devola "Вот!"
    # DOCX 3.0: абзац 2788
    ns_devola "Я тоже говорю, что вещей слишком много."
    # DOCX 3.0: абзац 2789
    "Попола спокойно глянула на сестру."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2790
    ns_popola "Вторую коробку сюда притащила ты."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2791
    ns_devola "Исключительно из лучших побуждений."
    # DOCX 3.0: абзац 2793
    "Тетрадь и правда едва было видно из-под белья."
    # DOCX 3.0: абзац 2794
    ns_semyon "Давайте то, что вы уже проверили, сразу уберём в шкаф."
    # DOCX 3.0: абзац 2794
    ns_semyon "Тогда хотя бы путать не будете."
    # DOCX 3.0: абзац 2795
    "Попола прикинула на глаз и кивнула."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2796
    ns_popola "Разумно."
    # DOCX 3.0: абзац 2796
    ns_popola "Только сначала сверим по тетради, что именно уже учтено."
    # DOCX 3.0: абзац 2797
    "Она развернула тетрадь и показала строчки."
    # DOCX 3.0: абзац 2798
    "Мы с Деволой наклонились над столом."
    # DOCX 3.0: абзац 2799
    ns_popola "Вот эти покрывала проверены."
    # DOCX 3.0: абзац 2799
    ns_popola "Полотенца тоже."
    # DOCX 3.0: абзац 2799
    ns_popola "Простыни пока оставим отдельно."
    # DOCX 3.0: абзац 2800
    ns_semyon "Понял."
    # DOCX 3.0: абзац 2801
    "Пока Попола сверяла список, мы с Деволой принялись таскать готовые стопки к шкафу."
    # DOCX 3.0: абзац 2802
    "Я подхватил несколько покрывал."
    # DOCX 3.0: абзац 2803
    ns_semyon "Куда их?"
    play sound "sound/sfx/open_cupboard.ogg" noloop volume 0.28090534
    # DOCX 3.0: абзац 2804
    "Девола распахнула дверцу."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2805
    ns_devola "На верхнюю полку."
    # DOCX 3.0: абзац 2806
    "Я поднял стопку повыше, но край покрывала зацепил соседнюю кипу белья."
    # DOCX 3.0: абзац 2807
    "Та опасно поехала вниз."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2808
    ns_devola "Стой, сейчас всё рухнет!"
    # DOCX 3.0: абзац 2809
    "Я опустил руки, пока она придерживала бельё и выравнивала полку."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2810
    ns_devola "Вот теперь закидывай."
    # DOCX 3.0: абзац 2811
    "Я аккуратно уложил покрывала на место и убедился, что ничего не сползает."
    # DOCX 3.0: абзац 2812
    "Девола закрыла дверцу и с одобрением глянула на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2813
    ns_devola "А ты, оказывается, полезный в хозяйстве."
    # DOCX 3.0: абзац 2814
    ns_semyon "Только никому не говори."
    # DOCX 3.0: абзац 2814
    ns_semyon "Мне тут ещё целую неделю жить."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2815
    ns_devola "Боишься, что разберут на поручения?"
    # DOCX 3.0: абзац 2816
    ns_semyon "Вот именно."
    # DOCX служебная ремарка, абзац 2817: Спрайт: Девола — хитро усмехается
    # DOCX 3.0: абзац 2818
    "Она усмехнулась."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2819
    ns_devola "Ладно."
    # DOCX 3.0: абзац 2819
    ns_devola "За молчание возьму плату полотенцами."
    # DOCX 3.0: абзац 2820
    "Она вернулась к столу и вручила мне следующую стопку."
    # DOCX 3.0: абзац 2821
    ns_semyon "Это, я так понимаю, первый взнос?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2822
    ns_devola "Быстро схватываешь."
    # DOCX 3.0: абзац 2823
    "Я забрал полотенца и снова пошёл к шкафу."
    # DOCX 3.0: абзац 2824
    "Дальше дело пошло бодро: Попола называла проверенные позиции, мы раскладывали их по полкам, и стол на глазах освобождался."
    # DOCX 3.0: абзац 2825
    "В какой-то момент Девола развернула очередную простыню и приложила её к себе."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2826
    ns_devola "Семён, как думаешь, приличное платье выйдет?"
    # DOCX 3.0: абзац 2827
    "Я оценил конструкцию."
    # DOCX 3.0: абзац 2828
    ns_semyon "Если добавить пояс, можно смело изображать древнегреческую богиню."
    show ns_ed_cg ed1_3 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 2829
    "Девола лихо перекинула край простыни через плечо."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2830
    ns_devola "Вот так?"
    # DOCX 3.0: абзац 2831
    ns_semyon "Почти."
    # DOCX 3.0: абзац 2831
    ns_semyon "Только лицо надо сделать максимально величественным."
    # DOCX 3.0: абзац 2832
    "Она выпрямилась и задрала подбородок с таким пафосным видом, что я еле сдержал смех."
    # DOCX 3.0: абзац 2833
    "Попола оторвалась от тетради."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2834
    ns_popola "Девола, богиням тоже положено складывать бельё."
    # DOCX 3.0: абзац 2835
    "Девола с притворным вздохом глянула на сестру."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2836
    ns_devola "Даже богиням никакой свободы."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 2837
    "Она стянула простыню с плеча и протянула мне второй край."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2838
    ns_devola "Держи, раз уж рядом стоишь."
    # DOCX 3.0: абзац 2839
    "Я перехватил ткань."
    # DOCX 3.0: абзац 2840
    "Мы сложили простыню вдвоём, совместили края и убрали в шкаф."
    play sound "sound/sfx/close_cabinet.ogg" noloop volume 0.27514396
    # DOCX 3.0: абзац 2841
    "Через несколько минут стол почти полностью опустел."
    # DOCX 3.0: абзац 2842
    "Попола дописала последние цифры, а Девола закинула на полку последнюю стопку."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2843
    ns_devola "Всё?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2844
    ns_popola "Всё."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2845
    "Девола повернулась ко мне с довольной улыбкой."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2846
    ns_devola "Спасибо, Семён."
    # DOCX 3.0: абзац 2846
    ns_devola "С тобой даже с бельём возиться веселее."
    # DOCX 3.0: абзац 2847
    ns_semyon "Наконец-то мои скрытые таланты пригодились."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2848
    ns_devola "Не расслабляйся."
    # DOCX 3.0: абзац 2848
    ns_devola "Мы ещё не видели, как ты полы моешь."
    # DOCX 3.0: абзац 2849
    "Вот чёрт."
    # DOCX 3.0: абзац 2849
    "Едва не сдал сам себя."
    # DOCX 3.0: абзац 2852
    "Попола закрыла записи — на утро с разбором было покончено."
    # DOCX 3.0: абзац 2853
    "Девола вытерла руки о край юбки и окинула взглядом шкаф, довольная собой."
    jump ns_ed_1_01840
label ns_ed_1_01840:
    pass
    # DOCX служебная ремарка, абзац 2855: Общая сцена
    # DOCX служебная ремарка, абзац 2856: Фон: int_aidpost_day — помещение медпункта, день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 2857: Спрайт: Девола и Попола у стола (расслабленные, довольные)
    # DOCX 3.0: абзац 2858
    "Попола убрала тетрадь в ящик стола и посмотрела на сестру."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2859
    ns_popola "Осталось отнести старое бельё в хозблок."
    # DOCX 3.0: абзац 2860
    "Девола кивнула на дверь, за которой стояла коробка."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2861
    ns_devola "После обеда?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2862
    ns_popola "После обеда."
    # DOCX 3.0: абзац 2863
    "Девола с наслаждением потянулась."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2864
    ns_devola "Наконец-то."
    # DOCX 3.0: абзац 2865
    "Я забрал своё полотенце со спинки стула."
    play sound "sound/sfx/knock_door7_polite.ogg" noloop volume 0.65000000
    # DOCX служебная ремарка, абзац 2869: Звук: лёгкий стук в дверь медпункта
    # DOCX 3.0: абзац 2870
    "Я уже собирался прощаться, когда в дверь постучали."
    # DOCX 3.0: абзац 2871
    "Попола повернула голову."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2872
    ns_popola "Войдите."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX служебная ремарка, абзац 2873: Спрайт: дверь приоткрывается, заглядывает 6O (слегка смущённая, улыбается)
    # DOCX 3.0: абзац 2874
    "Дверь приоткрылась, и внутрь заглянула 6O."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.16)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2875
    ns_sixo "Привет!"
    # DOCX 3.0: абзац 2875
    ns_sixo "Вы заняты?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2876
    ns_popola "Уже нет."
    # DOCX 3.0: абзац 2876
    ns_popola "Что случилось?"
    # DOCX 3.0: абзац 2877
    "6O переступила порог неуверенно — явно боялась помешать."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2878
    ns_sixo "Да ничего страшного!"
    # DOCX 3.0: абзац 2878
    ns_sixo "Я хотела спросить, нет ли у вас какого-нибудь старого полотенца, которое уже не жалко?"
    # DOCX 3.0: абзац 2879
    "Девола глянула на неё, потом кивнула на дверь и перевела взгляд на сестру."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2880
    ns_devola "Попола, на наши сокровища уже появился спрос."
    # DOCX 3.0: абзац 2881
    "Попола вышла на крыльцо."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 2882
    "Снаружи что-то зашуршало, и через пару секунд она вернулась с тем дырявым полотенцем, которое Девола отложила раньше."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2883
    ns_popola "Такое подойдёт?"
    # DOCX 3.0: абзац 2884
    "6O взяла его и развернула, осматривая дырку."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2885
    ns_sixo "Да, идеально!"
    # DOCX 3.0: абзац 2885
    ns_sixo "Мне надо подстелить что-нибудь под цветочные горшки, пока пересаживаю."
    # DOCX 3.0: абзац 2885
    ns_sixo "А то потом весь стол в земле."
    # DOCX 3.0: абзац 2886
    "Она аккуратно сложила ткань."
    # DOCX 3.0: абзац 2887
    "И только после этого заметила меня."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2888
    ns_sixo "Семён!"
    # DOCX 3.0: абзац 2888
    ns_sixo "А ты чего тут делаешь?"
    # DOCX 3.0: абзац 2889
    ns_semyon "Руки зашёл помыть."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_teasing_sly_smile',):
        show ns_ed_devola pioneer_teasing_sly_smile as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2890
    "Девола усмехнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2891
    ns_devola "И совершенно случайно разобрал с нами половину шкафа."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_idle_surprised',):
        show ns_ed_sixo pioneer_idle_surprised as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2892
    "6O удивлённо глянула на меня."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2893
    ns_sixo "Правда?"
    # DOCX 3.0: абзац 2894
    ns_semyon "Сам не успел понять, как так вышло."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2895
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2896
    ns_devola "Вот видишь, Попола."
    # DOCX 3.0: абзац 2896
    ns_devola "Надо просто чаще пускать народ к раковине."
    # DOCX 3.0: абзац 2897
    "Попола покачала головой."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2898
    ns_popola "Тогда они начнут обходить медпункт за три километра."
    # DOCX 3.0: абзац 2899
    "6O прижала полотенце к груди."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2900
    ns_sixo "Спасибо большое!"
    # DOCX 3.0: абзац 2900
    ns_sixo "Побегу обратно, а то ещё не всё пересадила."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2901
    ns_popola "Только горшки на самый край стола не ставь."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 2902
    ns_sixo "Хорошо!"
    # DOCX служебная ремарка, абзац 2903: Спрайт: 6O машет рукой и выходит из медпункта
    # DOCX 3.0: абзац 2904
    "Она помахала нам и выскочила за дверь."
    hide ns_d1_sixo
    hide ns_d1_popola
    hide ns_d1_devola
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 2906
    "Девола облокотилась о край стола и тоже глянула на закрывшуюся дверь."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2907
    ns_devola "Вот ведь энергия у человека."
    # DOCX 3.0: абзац 2907
    ns_devola "Целый день в земле копается и всё равно сияет."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2908
    ns_popola "Ей просто нравится."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2909
    ns_devola "Да я не спорю."
    # DOCX 3.0: абзац 2909
    ns_devola "Мне её цветы тоже нравятся."
    # DOCX 3.0: абзац 2912
    ns_semyon "А вы сами чем занимаетесь, когда не на дежурстве?"
    # DOCX 3.0: абзац 2913
    "Девола опёрлась рукой о стол."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2914
    ns_devola "Иногда играем."
    # DOCX 3.0: абзац 2915
    ns_semyon "Во что?"
    # DOCX 3.0: абзац 2916
    "Она удивлённо моргнула, потом рассмеялась."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2917
    ns_devola "Не во что, а на чём."
    # DOCX 3.0: абзац 2917
    ns_devola "На гитаре."
    # DOCX 3.0: абзац 2918
    ns_semyon "А-а."
    # DOCX 3.0: абзац 2918
    ns_semyon "Понял."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2919
    # LIT31: redundant observation omitted.
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2920
    ns_popola "Девола здорово играет."
    # DOCX 3.0: абзац 2920
    ns_popola "Иногда мы ещё поём вдвоём."
    # DOCX 3.0: абзац 2921
    "Девола тут же повернулась к сестре."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2922
    ns_devola "Вообще-то ты тоже отлично поёшь."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2923
    ns_popola "Спасибо."
    # DOCX 3.0: абзац 2924
    "Медсёстры, которые по вечерам играют на гитаре и поют."
    # DOCX 3.0: абзац 2924
    "Неожиданное сочетание."
    # DOCX 3.0: абзац 2925
    ns_semyon "Любопытно было бы послушать."
    # DOCX 3.0: абзац 2926
    "Девола переглянулась с Пополой."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2927
    ns_devola "Может, вечером достанем гитару?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2928
    ns_popola "Если успеем со всеми делами."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2929
    ns_devola "Вот."
    # DOCX 3.0: абзац 2929
    ns_devola "Почти договорились."
    # DOCX 3.0: абзац 2930
    "Она снова повернулась ко мне."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2931
    ns_devola "Если услышишь вечером музыку — подходи."
    # DOCX 3.0: абзац 2931
    ns_devola "Правда, билетов и буфета не обещаем."
    # DOCX 3.0: абзац 2932
    ns_semyon "Как-нибудь переживу."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2933
    "Я перекинул полотенце через плечо."
    # DOCX 3.0: абзац 2934
    ns_semyon "Ладно, не буду больше мешать."
    # DOCX 3.0: абзац 2934
    ns_semyon "Спасибо, что пустили умыться."
    # DOCX 3.0: абзац 2935
    ns_popola "Заходи, если что."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 2936
    "Девола махнула рукой."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 2937
    ns_devola "До встречи, Семён!"
    # DOCX 3.0: абзац 2938
    ns_semyon "До встречи."
    # DOCX служебная ремарка, абзац 2939: Переход: dissolve
    # DOCX служебная ремарка, абзац 2940: Фон: ext_aidpost_day — крыльцо медпункта, солнечный день (стандартный фон БЛ)
    # DOCX 3.0: абзац 2941
    "Я вышел на крыльцо."
    # DOCX 3.0: абзац 2942
    "Солнце всё так же жарило дорожку, от земли тянуло сухим летним теплом."
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 2944
    "Отлично сходил."
    # DOCX 3.0: абзац 2944
    "Рубашку хоть не заставили стирать."
    jump ns_ed_1_01919
