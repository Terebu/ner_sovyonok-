# -*- coding: utf-8 -*-
label ns_lit_d4_devb:
    $ save_name = "D4-DEVB · Без вёсел и без репетиций"
    $ ns_v611_scene = "D4-DEVB"
    $ ns_d1_scene_name = "Без вёсел и без репетиций"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 24744
    "Девола опустила ладонь на струны."
    # DOCX 3.0: абзац 24745
    ns_devola "Ну что?"
    # DOCX 3.0: абзац 24745
    ns_devola "Что ты услышал?"
    window hide
    menu:
        "Сказать, что рядом с ней и этой музыкой впервые за день не хочется оглядываться":
            # DOCX 24747: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 24748
            "За моей спиной тихо скрипнула привязанная к причалу лодка, но я даже не обернулся."
            # DOCX 3.0: абзац 24749
            ns_semyon "Знаешь, пока ты играла, мне впервые за весь день совершенно не хотелось оглядываться по сторонам."
            # DOCX 3.0: абзац 24750
            ns_devola "Даже когда доски скрипели?"
            # DOCX 3.0: абзац 24751
            ns_semyon "Даже тогда."
            # DOCX 3.0: абзац 24751
            # LIT31: redundant observation omitted.
            # DOCX 3.0: абзац 24752
            "Она провела пальцем по краю деки."
            # DOCX 3.0: абзац 24753
            ns_devola "А я ведь боялась, что середина вышла слишком тревожной."
            # DOCX 3.0: абзац 24754
            ns_semyon "Не сказал бы."
            # DOCX 3.0: абзац 24754
            ns_semyon "Как раз после неё особенно хорошо ложится возвращение к первой теме."
            # DOCX 3.0: абзац 24755
            "Девола снова коснулась струн, негромко повторив финальный аккорд."
            # DOCX 24756: SFX мягкий гитарный аккорд
            # DOCX 3.0: абзац 24757
            ns_devola "Значит, так и оставим."
            # DOCX 3.0: абзац 24759
            ns_devola "Если мой единственный слушатель не потребует правок."
            # DOCX 3.0: абзац 24760
            ns_semyon "Слушатель полностью доволен."
            # DOCX 3.0: абзац 24762
            ns_devola "Тогда посидим ещё немного."
        "Поддеть её в ответ, что минорный поворот её выдал с головой":
            # DOCX 24763: SET v6_closeness = 1
            $ ns_edition_flags['v6_closeness'] = 1
            # DOCX 3.0: абзац 24765
            ns_semyon "А вот этот минорный поворот тебя сдал с потрохами."
            # DOCX 3.0: абзац 24766
            ns_devola "В каком смысле?"
            # DOCX 3.0: абзац 24767
            ns_semyon "Начинается всё легко и беззаботно."
            # DOCX 3.0: абзац 24767
            ns_semyon "А потом выясняется, что музыкант всё-таки о чём-то крепко задумался."
            # DOCX 3.0: абзац 24769
            ns_devola "Уже научился ставить диагнозы по аккордам?"
            # DOCX 3.0: абзац 24770
            ns_semyon "Исключительно в художественных целях."
            # DOCX 3.0: абзац 24771
            "Девола рассмеялась и переставила пальцы на ладах."
            # DOCX 24772: SFX короткая последовательность гитарных аккордов
            # DOCX 3.0: абзац 24773
            "На этот раз она прогнала тот же отрезок, но без ухода в минор."
            # DOCX 3.0: абзац 24774
            ns_devola "А так?"
            # DOCX 3.0: абзац 24776
            ns_semyon "Слишком бодро."
            # DOCX 3.0: абзац 24776
            ns_semyon "Как музыка для утренней зарядки по радио."
            # DOCX 3.0: абзац 24777
            "Она тут же ударила по струнам нарочито маршевым ритмом."
            # DOCX 3.0: абзац 24778
            ns_devola "Раз, два!"
            # DOCX 3.0: абзац 24778
            ns_devola "Руки выше!"
            # DOCX 3.0: абзац 24779
            ns_semyon "Нет уж!"
            # DOCX 3.0: абзац 24779
            ns_semyon "Возвращай старый вариант."
            # DOCX 3.0: абзац 24780
            "Она приглушила струны и расхохоталась."
            # DOCX 3.0: абзац 24781
            ns_devola "Вот видишь."
            # DOCX 3.0: абзац 24781
            ns_devola "А ещё говорил, что я себя выдала."
            # DOCX 3.0: абзац 24782
            ns_semyon "Так я и не говорил, что это минус."
            # DOCX 3.0: абзац 24784
            ns_devola "Ладно."
            # DOCX 3.0: абзац 24784
            ns_devola "Минор оставляем."
        "Попросить сыграть ещё раз и признаться, что рад побыть здесь вдвоём":
            # DOCX 24785: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 24787
            ns_semyon "А сыграешь ещё раз?"
            # DOCX 3.0: абзац 24788
            ns_devola "Хочешь внимательнее разобрать середину?"
            # DOCX 3.0: абзац 24789
            ns_semyon "Не только."
            # DOCX 3.0: абзац 24789
            ns_semyon "Просто рад, что мы сейчас здесь вдвоём."
            # DOCX 3.0: абзац 24789
            ns_semyon "Не хочется, чтобы музыка уже кончилась."
            # DOCX 3.0: абзац 24790
            "Она улыбнулась."
            # DOCX 3.0: абзац 24791
            ns_devola "Хорошо."
            # DOCX 3.0: абзац 24791
            ns_devola "Для такого слушателя можно и на бис."
            # DOCX 24793: SFX повторное исполнение гитарной мелодии
            # DOCX 3.0: абзац 24794
            "Знакомый минорный поворот теперь не сбивал с толку."
            # DOCX 3.0: абзац 24794
            "Я слушал молча, пока не затих последний аккорд."
            # DOCX 3.0: абзац 24795
            ns_semyon "Вот так и оставляй."
            # DOCX 3.0: абзац 24797
            ns_devola "Вместе с минором?"
            # DOCX 3.0: абзац 24798
            ns_semyon "Особенно с ним."
            # DOCX 3.0: абзац 24799
            ns_devola "Хорошо."
            # DOCX 3.0: абзац 24799
            ns_devola "Убедил."
    window auto
    # DOCX 24801: Пауза
    # DOCX 3.0: абзац 24802
    "С верхней тропинки донеслись голоса."
    # DOCX 3.0: абзац 24802
    "Между соснами мелькнули 6O и 2B: первая оживлённо жестикулировала, вторая шла рядом."
    # DOCX 3.0: абзац 24803
    ns_devola "Семён, можно один вопрос?"
    # DOCX 3.0: абзац 24804
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 24806
    ns_devola "Только без обтекаемых фраз."
    # DOCX 3.0: абзац 24806
    ns_devola "Ты не жалеешь, что узнал правду о нас?"
    # DOCX 3.0: абзац 24808
    ns_semyon "С чего такой вопрос?"
    # DOCX 3.0: абзац 24809
    ns_devola "Ну, ещё пару дней назад ты мог спокойно прийти на причал, послушать гитару и вообще не забивать себе голову тем, кто на ней играет."
    # DOCX 3.0: абзац 24811
    ns_devola "А теперь знаешь куда больше."
    # DOCX 3.0: абзац 24812
    "На лаке возле струн белели мелкие царапины."
    # DOCX 3.0: абзац 24812
    "Одна из них во время игры оказывалась прямо под её большим пальцем."
    # DOCX 3.0: абзац 24813
    ns_semyon "Знаешь, сегодня я сидел рядом и пытался понять, зачем ты сломала мелодию в середине."
    # DOCX 3.0: абзац 24814
    ns_devola "И понял?"
    # DOCX 3.0: абзац 24815
    ns_semyon "Не до конца."
    # DOCX 3.0: абзац 24815
    ns_semyon "Но мне было интересно, что ты хотела этим сказать — а не как у тебя устроены пальцы и откуда ты умеешь играть."
    # DOCX 3.0: абзац 24817
    ns_semyon "Так что нет."
    # DOCX 3.0: абзац 24817
    ns_semyon "Не жалею."
    # DOCX 3.0: абзац 24818
    "Девола тихо задела струну."
    # DOCX 24819: SFX одиночная гитарная нота
    # DOCX 3.0: абзац 24820
    ns_devola "Хорошо."
    # DOCX 3.0: абзац 24822
    ns_devola "Удивительно, как быстро привыкаешь к ощущению, что никому ничего не должна."
    # DOCX 3.0: абзац 24823
    ns_semyon "Это ты о чём?"
    # DOCX 3.0: абзац 24824
    ns_devola "Вот сейчас я играла просто потому, что захотелось."
    # DOCX 3.0: абзац 24824
    ns_devola "Не ради концерта и не потому, что нужно занять ребят."
    # DOCX 3.0: абзац 24826
    ns_devola "И даже слушатель пришёл по доброй воле."
    # DOCX 3.0: абзац 24827
    ns_semyon "Между прочим, весьма придирчивый слушатель."
    # DOCX 24830: Пауза
    # DOCX 3.0: абзац 24831
    "Усилился ветер; качнувшаяся лодка стукнулась бортом о столб."
    # DOCX 3.0: абзац 24832
    ns_devola "Кстати, после ужина собираюсь заглянуть к старому кострищу."
    # DOCX 3.0: абзац 24832
    ns_devola "Не составишь компанию?"
    # DOCX 3.0: абзац 24833
    ns_semyon "Будет второе отделение концерта?"
    # DOCX 3.0: абзац 24834
    ns_devola "Возможно."
    # DOCX 3.0: абзац 24834
    ns_devola "Гитару прихвачу."
    # DOCX 3.0: абзац 24835
    ns_semyon "А вёсла?"
    # DOCX 3.0: абзац 24836
    ns_devola "Без вёсел."
    # DOCX 3.0: абзац 24837
    ns_semyon "Репетиция?"
    # DOCX 3.0: абзац 24838
    ns_devola "И без репетиции."
    # DOCX 3.0: абзац 24839
    ns_semyon "Тогда приду."
    # DOCX 3.0: абзац 24842
    "Девола подтянула чехол."
    # DOCX 24843: SFX шорох ткани и звук расстёгиваемой молнии
    # DOCX 3.0: абзац 24844
    "Она убрала гитару в чехол, расправила подкладку у грифа и застегнула молнию."
    # DOCX 3.0: абзац 24844
    "Я попробовал подняться, но ноги затекли."
    # DOCX 3.0: абзац 24844
    "Девола протянула ладонь."
    # DOCX 3.0: абзац 24845
    ns_devola "Давай вытяну."
    # DOCX 3.0: абзац 24845
    ns_devola "Только здоровую руку."
    # DOCX 3.0: абзац 24846
    "Я ухватился правой рукой и поднялся."
    # DOCX 3.0: абзац 24847
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 24848
    ns_devola "Не за что."
    # DOCX 3.0: абзац 24848
    ns_devola "А то пришлось бы сочинять балладу о пионере, которого забыли на причале."
    # DOCX 3.0: абзац 24849
    ns_semyon "Надеюсь, хоть в мажоре."
    # DOCX 3.0: абзац 24850
    ns_devola "Это уж как пойдёт."
    # DOCX 3.0: абзац 24851
    "Она отпустила мою ладонь, подхватила чехол и закинула ремень на плечо."
    # DOCX 3.0: абзац 24851
    "Мы пошли к берегу; у скрипучей доски я заранее перешагнул на соседнюю."
    # DOCX 3.0: абзац 24851
    "Девола это поймала."
    # DOCX 3.0: абзац 24852
    ns_devola "А как же наш дуэт?"
    # DOCX 3.0: абзац 24853
    ns_semyon "Прибережём до лучших времён."
    # DOCX 24855: BG дорожка возле лодочной станции, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_day', 'ext_boathouse_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 24855: AMB плеск воды, шелест камыша, пение птиц
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 24856
    "Мы поднялись к верхней тропинке."
    # DOCX 3.0: абзац 24857
    ns_devola "Ну, до вечера."
    # DOCX 3.0: абзац 24858
    ns_semyon "До вечера."
    # DOCX 3.0: абзац 24859
    "Она зашагала к жилым домикам, а я свернул к площади."
    # DOCX 24860: HIDE Девола
    hide ns_d1_devola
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
    # DOCX 24860: MUSIC STOP
    stop music fadeout 2.0
    # DOCX 24860: JUMP V6D4_DEV_EVE
    jump ns_lit_d4_deve1
