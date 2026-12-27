# -*- coding: utf-8 -*-
label ns_lit_d4_a2w:
    $ save_name = "D4-A2W · Ночная вахта: караул без приказов"
    $ ns_v611_scene = "D4-A2W"
    $ ns_d1_scene_name = "Ночная вахта: караул без приказов"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 22792: BG столовая, вид снаружи, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_dining_hall_away_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_dining_hall_away_sunset')
    show ns_d1_bg v611_ext_dining_hall_away_sunset zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22792: AMB голоса пионеров, звон посуды из открытых окон
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 22793
    "Когда мы вернулись с опушки, в окнах столовой уже горел тёплый свет."
    # DOCX 22794: BG интерьер столовой, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_dining_hall_sunset', 'int_dining_hall_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_dining_hall_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_dining_hall_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 22795
    "За ужином у раздаточного окна я приметил миску с яблоками."
    # DOCX 3.0: абзац 22795
    "Большинство пионеров к этому часу уже разошлось, так что я спросил у поварихи, можно ли прихватить ещё парочку."
    # DOCX 3.0: абзац 22796
    "Получив добро, я рассовал по яблоку в каждый карман шорт."
    # DOCX 3.0: абзац 22797
    "Пригодятся."
    # DOCX 3.0: абзац 22797
    "Учитывая мои сегодняшние успехи в карточных баталиях, хотя бы с яблоками не должно было возникнуть перебоев."
    # DOCX 22798: Пауза
    # DOCX 22799: BG калитка хозяйственного двора, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_utility_yard_gate_night', 'ext_ns_utility_yard_gate_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_ns_utility_yard_gate_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_utility_yard_gate_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22799: AMB стрекот сверчков, шелест травы
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 22799: MUSIC reflection_on_water, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 22800
    "У калитки A2 затормозила и вытащила из кармана потрёпанный фонарик."
    # DOCX 3.0: абзац 22801
    "Она пару раз щёлкнула выключателем, прежде чем за стеклом вспыхнул тусклый жёлтый свет."
    # DOCX 3.0: абзац 22802
    ns_semyon "Куда собралась?"
    # DOCX 3.0: абзац 22803
    "A2 повела лучом вдоль забора."
    # DOCX 3.0: абзац 22804
    ns_a2 "Хочу проверить край до канавы."
    # DOCX 3.0: абзац 22805
    "Я глянул на уходившую в темноту дорожку."
    # DOCX 3.0: абзац 22806
    ns_semyon "Мы вроде сегодня договаривались по одному туда не ходить."
    # DOCX 3.0: абзац 22807
    "Она повернулась ко мне."
    # DOCX 3.0: абзац 22808
    ns_a2 "Надзирателем решил подработать?"
    # DOCX 3.0: абзац 22809
    ns_semyon "Нет."
    # DOCX 3.0: абзац 22809
    ns_semyon "Компанию составить."
    # DOCX 3.0: абзац 22810
    ns_a2 "Не боишься?"
    # DOCX 3.0: абзац 22811
    ns_semyon "Если попадётся особо агрессивный ёж, рассчитываю на твою огневую поддержку."
    # DOCX 3.0: абзац 22812
    "Она фыркнула и толкнула калитку."
    # DOCX 3.0: абзац 22813
    ns_a2 "Ладно."
    # DOCX 3.0: абзац 22813
    ns_a2 "Только под ноги смотри."
    # DOCX 3.0: абзац 22814
    "Я шагнул следом."
    # DOCX 3.0: абзац 22814
    "По этой стороне забора до самой канавы ещё можно было идти вдвоём."
    # DOCX 22815: BG тропинка вдоль забора хозяйственного двора, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_ns_path_along_utility_fence_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_path_along_utility_fence_night')
    show ns_d1_bg v611_ext_ns_path_along_utility_fence_night zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22815: AMB шелест полыни, стрекот ночных насекомых, редкие порывы ветра
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 22816
    "Вдоль штакетника густо росла высокая полынь."
    # DOCX 3.0: абзац 22816
    "Когда я задел её ботинком, к запаху сырой земли сразу примешался резкий горьковатый аромат."
    # DOCX 3.0: абзац 22817
    "A2 светила на тропинку впереди, то и дело скользя лучом по основанию забора."
    # DOCX 3.0: абзац 22818
    "У самой канавы она остановилась."
    # DOCX 3.0: абзац 22819
    "Дальше начинался участок, к которому Белая просила не подходить."
    # DOCX 3.0: абзац 22820
    "На нашей стороне канавы лежал широкий деревянный чурбак — видимо, остался после расчистки кустов."
    # DOCX 3.0: абзац 22821
    "Я толкнул его носком ботинка, проверяя устойчивость."
    # DOCX 3.0: абзац 22822
    "Не качался."
    # DOCX 3.0: абзац 22823
    "Вполне сносное место для передышки, если удастся уговорить спутницу хотя бы на пару минут присесть."
    # DOCX 3.0: абзац 22824
    "A2 тем временем прошла пару шагов вперёд и встала справа от меня."
    # DOCX 3.0: абзац 22825
    "Теперь между мной и тёмной стороной канавы стояла именно она."
    if ns_edition_flags.get('v6_council_vote', '') == "strict":
        # DOCX 3.0: абзац 22827
        "A2 провела лучом фонарика по ближайшим столбам ограды."
        # DOCX 3.0: абзац 22828
        ns_a2 "Правильно сегодня решили с охраной."
        # DOCX 3.0: абзац 22829
        ns_semyon "Про пары и график?"
        # DOCX 3.0: абзац 22830
        ns_a2 "Ага."
        # DOCX 3.0: абзац 22830
        ns_a2 "Хоть будем знать, кто где шляется."
        # DOCX 3.0: абзац 22831
        "Я глянул на дорожку, терявшуюся вдоль забора."
        # DOCX 3.0: абзац 22832
        ns_semyon "Причём необязательно нарочно идти искать приключения."
        # DOCX 3.0: абзац 22832
        ns_semyon "Кто-нибудь пойдёт прогуляться, увидит что-нибудь любопытное за поворотом и даже не подумает предупредить остальных."
        # DOCX 3.0: абзац 22833
        ns_a2 "Вот именно."
        # DOCX 3.0: абзац 22833
        ns_a2 "А потом ищи его по всему лагерю."
        # DOCX 3.0: абзац 22834
        ns_semyon "Поэтому лучше сразу обговорить границы."
        # DOCX 3.0: абзац 22834
        ns_semyon "Не дожидаясь, пока кто-нибудь случайно забредёт не туда."
        # DOCX 3.0: абзац 22835
        "Она кивнула."
        # DOCX 3.0: абзац 22836
        ns_a2 "Только надеюсь, вся эта история не сведётся к бесконечному рисованию расписаний."
        # DOCX 3.0: абзац 22837
        ns_semyon "Ну, пока 21O рисует графики, у нас есть редкий шанс спокойно постоять у канавы."
        # DOCX 3.0: абзац 22838
        ns_a2 "Тоже мне удовольствие."
        # DOCX 3.0: абзац 22839
        ns_semyon "Зато бесплатно."
        # DOCX 3.0: абзац 22840
        "Она усмехнулась."
    elif ns_edition_flags.get('v6_council_vote', '') == "open":
        # DOCX 3.0: абзац 22842
        "A2 скользнула лучом фонарика по высокой траве у канавы."
        # DOCX 3.0: абзац 22843
        ns_a2 "Смело ты сегодня решил насчёт архива."
        # DOCX 3.0: абзац 22844
        ns_semyon "Думаешь, зря?"
        # DOCX 3.0: абзац 22845
        ns_a2 "Не знаю."
        # DOCX 3.0: абзац 22845
        ns_a2 "Теперь пол-лагеря может начать дёргаться от каждого шороха."
        # DOCX 3.0: абзац 22846
        "Она направила свет на куст, ветки которого качнуло ветром."
        # DOCX 3.0: абзац 22847
        ns_semyon "Возможно."
        # DOCX 3.0: абзац 22847
        ns_semyon "Но лично я предпочту знать, чего именно стоит бояться."
        # DOCX 3.0: абзац 22848
        ns_a2 "Даже если спокойнее от этого не станет?"
        # DOCX 3.0: абзац 22849
        ns_semyon "Да."
        # DOCX 3.0: абзац 22849
        ns_semyon "По крайней мере, не придётся додумывать всё самому."
        # DOCX 3.0: абзац 22850
        "Она на пару мгновений щёлкнула выключателем, прислушалась в темноте и снова зажгла фонарик."
        # DOCX 3.0: абзац 22851
        ns_a2 "Ладно."
        # DOCX 3.0: абзац 22851
        ns_a2 "Посмотрим, чем кончится."
        # DOCX 3.0: абзац 22852
        ns_semyon "Главное, чтобы обычный хруст в кустах не стал поводом поднимать поисковый отряд."
        # DOCX 3.0: абзац 22853
        ns_a2 "Если там твой ёж — справимся вдвоём."
        # DOCX 3.0: абзац 22854
        "Я рассмеялся."
    else:
        # DOCX 3.0: абзац 22856
        "A2 замерла возле очередного столбика."
        # DOCX 3.0: абзац 22857
        ns_a2 "Всё равно не нравится мне эта затея Белой."
        # DOCX 3.0: абзац 22857
        ns_a2 "Откладывать разговор до утра."
        # DOCX 3.0: абзац 22858
        ns_semyon "Мы же не собираемся до рассвета сидеть сложа руки."
        # DOCX 3.0: абзац 22859
        ns_a2 "А если за ночь что-нибудь случится?"
        # DOCX 3.0: абзац 22860
        ns_semyon "Тогда сразу предупредим остальных."
        # DOCX 3.0: абзац 22860
        ns_semyon "Мы ведь так договорились."
        # DOCX 3.0: абзац 22861
        "Она глянула на меня."
        # DOCX 3.0: абзац 22862
        ns_semyon "Зато до утра успеем проверить сигнал и ещё раз пройтись по записям."
        # DOCX 3.0: абзац 22862
        ns_semyon "Чтобы не вываливать на людей то, чего мы сами пока не понимаем."
        # DOCX 3.0: абзац 22863
        ns_a2 "Если правда проверим."
        # DOCX 3.0: абзац 22864
        ns_semyon "Ну, мы с тобой уже у канавы."
        # DOCX 3.0: абзац 22864
        ns_semyon "Начало положено."
        # DOCX 3.0: абзац 22865
        "Она окинула взглядом тёмную полосу земли за забором."
        # DOCX 3.0: абзац 22866
        ns_a2 "Поглядим, выйдет ли из этого толк."
    # DOCX 22868: Общая ветка
    # DOCX 22869: Пауза
    # DOCX 3.0: абзац 22870
    "За время нашего дежурства ветер пару раз стихал, и тогда особенно чётко было слышно, как в траве стрекочут кузнечики."
    # DOCX 3.0: абзац 22871
    "Я переступил с ноги на ногу, чтобы не застаиваться на месте."
    # DOCX 3.0: абзац 22872
    "Яблоко в правом кармане ощутимо упёрлось в бедро."
    # DOCX 3.0: абзац 22873
    ns_semyon "Кстати, едва не забыл."
    # DOCX 3.0: абзац 22874
    "Я вытащил его и протянул A2."
    # DOCX 3.0: абзац 22875
    "Она опустила фонарик."
    # DOCX 3.0: абзац 22876
    ns_a2 "Опять яблоки?"
    # DOCX 3.0: абзац 22877
    ns_semyon "Сегодня моя очередь отвечать за продовольствие."
    # DOCX 3.0: абзац 22878
    "Она взяла яблоко свободной рукой."
    # DOCX 3.0: абзац 22879
    ns_a2 "Спасибо."
    # DOCX 3.0: абзац 22880
    "Я достал второе, протёр о рубашку и откусил."
    # DOCX 3.0: абзац 22881
    "В этот раз яблоки попались куда слаще дневных."
    # DOCX 3.0: абзац 22882
    "A2 по-прежнему стояла у канавы, сжимая своё яблоко в пальцах."
    # DOCX 3.0: абзац 22883
    ns_semyon "Слушай, давай я немного погляжу за дорожкой, а ты присядешь?"
    # DOCX 3.0: абзац 22884
    ns_a2 "Обойдусь."
    # DOCX 3.0: абзац 22885
    ns_semyon "Я же не предлагаю расходиться."
    # DOCX 3.0: абзац 22885
    ns_semyon "Вон чурбак, буквально в трёх шагах."
    # DOCX 3.0: абзац 22885
    ns_semyon "Будем друг друга прекрасно видеть."
    # DOCX 3.0: абзац 22886
    "Она посмотрела на чурбак, но с места не сдвинулась."
    # DOCX 3.0: абзац 22887
    ns_a2 "Раньше тоже бывало, кто-нибудь предлагал подменить на пару минут."
    # DOCX 3.0: абзац 22888
    "Я перестал жевать."
    # DOCX 3.0: абзац 22889
    ns_a2 "Иногда потом возвращаться на пост было уже некому."
    # DOCX 3.0: абзац 22890
    "Она сказала это совершенно ровным, будничным тоном и снова повела фонариком вдоль канавы."
    # DOCX 3.0: абзац 22891
    "Я перевёл взгляд на чурбак."
    # DOCX 3.0: абзац 22892
    "До него и правда было всего несколько шагов."
    # DOCX 3.0: абзац 22892
    "Оттуда отлично просматривалась и дорожка, и почти весь отрезок ограды, у которого мы встали."
    # DOCX 3.0: абзац 22893
    ns_semyon "Но я ведь никуда не ухожу."
    # DOCX 3.0: абзац 22894
    "A2 повернулась ко мне."
    # DOCX 3.0: абзац 22895
    ns_semyon "Давай просто присядем на пять минут."
    # DOCX 3.0: абзац 22895
    ns_semyon "Вдвоём."
    # DOCX 3.0: абзац 22895
    ns_semyon "Заметим что-нибудь — вместе встанем."
    # DOCX 3.0: абзац 22896
    "Она перевела взгляд с меня на широкий чурбак."
    if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "romance":
        # DOCX 3.0: абзац 22898
        "A2 посветила на чурбак, смахнула подошвой сухие листья и пристроила фонарик на сухой край лучом к канаве."
        # DOCX 3.0: абзац 22898
        "Потом села сама и свободной рукой потянула меня за правый рукав."
        # DOCX 3.0: абзац 22899
        ns_a2 "Иди сюда."
        # DOCX 3.0: абзац 22900
        "Я уселся рядом, опустив левое предплечье на колено."
        # DOCX 3.0: абзац 22901
        "Проследил за краем светового пятна: в нём чётко виднелась ближняя стенка канавы."
        # DOCX 3.0: абзац 22902
        ns_a2 "Видишь?"
        # DOCX 3.0: абзац 22903
        ns_semyon "Вижу."
        # DOCX 3.0: абзац 22904
        ns_a2 "Отсюда тоже нормально просматривается."
        # DOCX 3.0: абзац 22905
        ns_semyon "О чём я тебе и говорил."
        # DOCX 3.0: абзац 22906
        ns_a2 "Не начинай."
        # DOCX 3.0: абзац 22907
        "Я улыбнулся и снова принялся за яблоко."
        # DOCX 3.0: абзац 22908
        "Она развернула фонарик так, чтобы луч падал пониже, и наконец откусила от своего."
        # DOCX 3.0: абзац 22909
        "Через минуту A2 немного подвинулась ближе."
        # DOCX 3.0: абзац 22909
        "Её плечо коснулось моего правого плеча."
        # DOCX 3.0: абзац 22910
        "Я остался сидеть не шевелясь."
        # DOCX 3.0: абзац 22911
        ns_a2 "Неплохое яблоко."
        # DOCX 3.0: абзац 22912
        ns_semyon "А ты ещё сомневалась в моих талантах добытчика."
        # DOCX 3.0: абзац 22913
        ns_a2 "Не обольщайся."
        # DOCX 3.0: абзац 22913
        ns_a2 "Завтра посмотрим, как проявишь себя в саду."
        # DOCX 3.0: абзац 22914
        ns_semyon "Уже чувствую, что меня ждёт очередной турнир."
        # DOCX 3.0: абзац 22915
        "Она усмехнулась."
        # DOCX 3.0: абзац 22916
        "Мы доели яблоки."
        # DOCX 3.0: абзац 22916
        "Я завернул свой огрызок в бумажную салфетку, оставшуюся после ужина, и предложил убрать туда же её."
        # DOCX 3.0: абзац 22917
        "Свёрток я сунул обратно в карман."
        # DOCX 3.0: абзац 22918
        "A2 подняла фонарик, но вставать не спешила."
        # DOCX 3.0: абзац 22919
        "Мы так и сидели рядом, поглядывая на дорожку и дожидаясь смены."
    else:
        # DOCX 3.0: абзац 22921
        "A2 глянула на чурбак."
        # DOCX 3.0: абзац 22922
        ns_a2 "Ладно."
        # DOCX 3.0: абзац 22922
        ns_a2 "Пять минут."
        # DOCX 3.0: абзац 22923
        "Она протянула мне фонарик рукояткой вперёд."
        # DOCX 3.0: абзац 22924
        ns_a2 "Держи."
        # DOCX 3.0: абзац 22924
        ns_a2 "Только за канаву постоянно не свети."
        # DOCX 3.0: абзац 22924
        ns_a2 "Потом в темноте вообще ничего не увидишь."
        # DOCX 3.0: абзац 22925
        "Я забрал фонарик правой рукой."
        # DOCX 3.0: абзац 22926
        ns_semyon "Понял."
        # DOCX 3.0: абзац 22927
        "Она села на чурбак и принялась за яблоко."
        # DOCX 3.0: абзац 22928
        "Я остался стоять рядом, направляя луч на тропинку перед нами."
        # DOCX 3.0: абзац 22929
        ns_a2 "Сам-то чего не садишься?"
        # DOCX 3.0: абзац 22930
        ns_semyon "Хотел дать тебе передышку от моей выдающейся компании."
        # DOCX 3.0: абзац 22931
        ns_a2 "Не выйдет."
        # DOCX 3.0: абзац 22931
        ns_a2 "Ты всё равно болтаешь."
        # DOCX 3.0: абзац 22932
        ns_semyon "Справедливое замечание."
        # DOCX 3.0: абзац 22933
        "Я пристроился на свободный край чурбака, предварительно положив фонарик на ровный спил."
        # DOCX 3.0: абзац 22934
        "Пока он освещал землю у наших ног, я доел своё яблоко."
        # DOCX 3.0: абзац 22935
        "A2 протянула мне второй огрызок, и я завернул оба в бумажную салфетку, прихваченную со стола после ужина."
        # DOCX 3.0: абзац 22936
        "Спрятав свёрток в карман, я снова взял фонарик."
        # DOCX 3.0: абзац 22937
        "Через несколько минут A2 поднялась и протянула руку."
        # DOCX 3.0: абзац 22938
        ns_a2 "Давай обратно."
        # DOCX 3.0: абзац 22938
        ns_a2 "Пройдёмся по оставшемуся куску."
        # DOCX 3.0: абзац 22939
        "Я отдал ей фонарик и встал следом."
        # DOCX 3.0: абзац 22940
        "Мы прошли вдоль забора до последнего столбика перед канавой, убедились, что вокруг тихо, и вернулись к чурбаку."
    # DOCX 22942: Общая ветка
    # DOCX 22943: Пауза
    # DOCX 22944: SFX приближающиеся шаги
    # DOCX 3.0: абзац 22945
    "Со стороны хозяйственного двора донёсся хруст сухих веток."
    # DOCX 3.0: абзац 22946
    "A2 сразу навела фонарик на тропинку."
    # DOCX 3.0: абзац 22947
    ns_pioneer "Свои!"
    # DOCX 3.0: абзац 22947
    ns_pioneer "Мы на смену!"
    # DOCX 3.0: абзац 22948
    "Вскоре из темноты вышли двое пионеров."
    # DOCX 3.0: абзац 22949
    "A2 шагнула им навстречу."
    # DOCX 3.0: абзац 22950
    ns_a2 "У забора тихо."
    # DOCX 3.0: абзац 22950
    ns_a2 "Дошли до канавы, дальше не совались."
    # DOCX 3.0: абзац 22951
    "Один из сменщиков глянул в сторону ограды."
    # DOCX 3.0: абзац 22952
    ns_pioneer "Понятно."
    # DOCX 3.0: абзац 22952
    ns_pioneer "Белая велела оставаться на этой стороне."
    # DOCX 3.0: абзац 22953
    ns_a2 "Вот и оставайтесь."
    # DOCX 3.0: абзац 22953
    ns_a2 "Заметите что-нибудь — возвращайтесь в лагерь вместе."
    # DOCX 3.0: абзац 22954
    ns_pioneer "Хорошо."
    # DOCX 3.0: абзац 22955
    "Я похлопал по карману с завёрнутыми огрызками, а A2 проверила, на месте ли фонарик."
    # DOCX 3.0: абзац 22956
    "Оставлять после себя следы ночного пикника под забором точно не стоило."
    # DOCX 3.0: абзац 22957
    "Мы попрощались со сменной парой и двинулись обратно."
    # DOCX 22958: BG калитка хозяйственного двора, ночь
    $ ns_d1_time = "НОЧЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_utility_yard_gate_night', 'ext_ns_utility_yard_gate_night')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_ns_utility_yard_gate_night'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_utility_yard_gate_night')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22958: AMB стрекот сверчков, шелест травы
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 22959
    "У самой калитки я заметил урну."
    # DOCX 3.0: абзац 22960
    "Вытащил из кармана свёрнутую салфетку с огрызками, бросил внутрь и догнал A2."
    # DOCX 3.0: абзац 22961
    "Она уже погасила фонарик — дальше тропинку освещали лагерные столбы."
    # DOCX 3.0: абзац 22962
    ns_semyon "Ну что, караул с яблоками официально закрыт?"
    # DOCX 3.0: абзац 22963
    ns_a2 "Ага."
    # DOCX 3.0: абзац 22964
    "Она сунула фонарик в карман."
    # DOCX 3.0: абзац 22965
    ns_a2 "Иди спать."
    # DOCX 3.0: абзац 22965
    ns_a2 "Завтра опять будешь ныть, что не выспался."
    # DOCX 3.0: абзац 22966
    ns_semyon "А ты, значит, не будешь?"
    # DOCX 3.0: абзац 22967
    ns_a2 "Я хотя бы не ною."
    # DOCX 3.0: абзац 22968
    ns_semyon "Только ворчишь."
    # DOCX 3.0: абзац 22969
    "Она усмехнулась."
    # DOCX 3.0: абзац 22970
    ns_a2 "Иди уже."
    # DOCX 3.0: абзац 22971
    "Мы дошли до развилки между жилыми домиками и разошлись."
    # DOCX 22972: HIDE A2
    hide ns_d1_a2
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
    # DOCX 3.0: абзац 22973
    "Я свернул к своему домику, нащупывая в кармане ключ."
    # DOCX 22974: JUMP V6D4_NIGHT
    jump ns_lit_d4_nighta
