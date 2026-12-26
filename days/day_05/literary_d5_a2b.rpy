# -*- coding: utf-8 -*-
label ns_lit_d5_a2b:
    $ save_name = "D5-A2B · Яблочный сад и честная игра"
    $ ns_v611_scene = "D5-A2B"
    $ ns_d1_scene_name = "Яблочный сад и честная игра"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 29884
    ns_semyon "В подкидного?"
    # DOCX 3.0: абзац 29884
    ns_semyon "Сегодня постараюсь не выдавать себя глазами."
    # DOCX 3.0: абзац 29885
    ns_a2 "Поглядим, на сколько ходов тебя хватит."
    # DOCX 3.0: абзац 29886
    "Она доела свою половину яблока и положила огрызок на самый край скамейки."
    # DOCX 3.0: абзац 29886
    "Я откусил ещё кусок и потянулся к колоде, но остановился, заметив, что A2 смотрит мимо меня — куда-то в просвет между деревьями."
    # DOCX 3.0: абзац 29887
    ns_semyon "Что там?"
    # DOCX 3.0: абзац 29888
    ns_a2 "Да ничего."
    # DOCX 3.0: абзац 29889
    "Она вернула взгляд на карты."
    # DOCX 3.0: абзац 29890
    ns_a2 "Просто вспомнила утреннюю коробку Девятки."
    # DOCX 3.0: абзац 29891
    ns_semyon "Стабилизатор?"
    # DOCX 3.0: абзац 29892
    ns_a2 "Ага."
    # DOCX 3.0: абзац 29892
    ns_a2 "Столько суеты ради того, чтобы здесь всё хотя бы не развалилось."
    # DOCX 3.0: абзац 29893
    "Она сняла верхнюю карту, покрутила её между пальцами и положила обратно."
    # DOCX 3.0: абзац 29894
    ns_a2 "До конца смены ещё два дня."
    # DOCX 3.0: абзац 29894
    ns_a2 "А если эта коробка снова сдохнет, можем и их не дотянуть."
    # DOCX 3.0: абзац 29895
    ns_semyon "Девятка вроде не говорил, что она обязательно откажет."
    # DOCX 3.0: абзац 29896
    ns_a2 "Не говорил."
    # DOCX 3.0: абзац 29896
    ns_a2 "Но и гарантий никто не давал."
    # DOCX 3.0: абзац 29897
    "Она перевела взгляд на яблоню, под которой мы только что возились."
    # DOCX 3.0: абзац 29898
    ns_a2 "Обидно было бы, если всё это просто исчезнет."
    # DOCX 3.0: абзац 29899
    "Я убрал руку от колоды."
    window hide
    menu:
        "— Значит, тем больше смысла прожить их нормально, а не сидеть в окопе":
            # DOCX 29900: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 29901
            ns_semyon "Значит, тем больше смысла прожить их нормально, а не сидеть в окопе."
            # DOCX 3.0: абзац 29902
            "A2 повернула ко мне голову."
            # DOCX 3.0: абзац 29903
            ns_a2 "Предлагаешь вообще ни о чём не париться?"
            # DOCX 3.0: абзац 29904
            ns_semyon "Нет."
            # DOCX 3.0: абзац 29904
            ns_semyon "Понадобится помощь — пойдём и поможем."
            # DOCX 3.0: абзац 29904
            ns_semyon "Но прямо сейчас мы сидим в яблоневом саду, и единственная реальная угроза для меня — в очередной раз продуть тебе в карты."
            # DOCX 3.0: абзац 29905
            "Она глянула на колоду."
            # DOCX 3.0: абзац 29906
            ns_a2 "Вполне реальная."
            # DOCX 3.0: абзац 29907
            ns_semyon "Вот с ней и предлагаю разобраться."
            # DOCX 3.0: абзац 29908
            "A2 пару секунд помолчала, а потом подтолкнула карты ко мне."
            # DOCX 3.0: абзац 29909
            ns_a2 "Раздавай."
            # DOCX 3.0: абзац 29910
            "Я улыбнулся."
            # DOCX 3.0: абзац 29911
            ns_semyon "Значит, согласна?"
            # DOCX 3.0: абзац 29912
            ns_a2 "Ага."
            # DOCX 3.0: абзац 29912
            ns_a2 "Надоело заранее готовиться к беде, которая ещё даже не началась."
            # DOCX 3.0: абзац 29913
            "Она откинулась на спинку скамейки."
            # DOCX 3.0: абзац 29914
            ns_a2 "Только поблажек не жди."
            # DOCX 3.0: абзац 29915
            ns_semyon "Даже после падения с высоты собственного роста?"
            # DOCX 3.0: абзац 29916
            ns_a2 "Особенно после него."
            # DOCX 3.0: абзац 29917
            "Она рассмеялась, а я взялся раздавать карты."
        "— Если всё исчезнет, я хотя бы запомню, как ты сбила яблоко палкой и смеялась":
            # DOCX 29918: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 29919
            ns_semyon "Если всё исчезнет, я хотя бы запомню, как ты сбила яблоко палкой и смеялась."
            # DOCX 3.0: абзац 29920
            "A2 посмотрела на меня прищурившись."
            # DOCX 3.0: абзац 29921
            ns_a2 "Из всего сегодняшнего дня ты решил оставить в памяти именно это?"
            # DOCX 3.0: абзац 29922
            ns_semyon "Ну, ещё собственное падение."
            # DOCX 3.0: абзац 29922
            ns_semyon "Но его я бы предпочёл стереть."
            # DOCX 3.0: абзац 29923
            "Она усмехнулась."
            # DOCX 3.0: абзац 29924
            ns_a2 "Зря, вышло довольно зрелищно."
            # DOCX 3.0: абзац 29925
            ns_semyon "Вот видишь."
            # DOCX 3.0: абзац 29925
            ns_semyon "У каждого останется своя версия."
            # DOCX 3.0: абзац 29926
            "Она скользнула взглядом по ветке, с которой сбила плод."
            # DOCX 3.0: абзац 29927
            ns_a2 "А мне понравилось, что ты предложил играть по-честному."
            # DOCX 3.0: абзац 29928
            ns_semyon "Даже с учётом исхода?"
            # DOCX 3.0: абзац 29929
            ns_a2 "Даже с учётом исхода."
            # DOCX 3.0: абзац 29930
            "Она взяла колоду и протянула её мне."
            # DOCX 3.0: абзац 29931
            ns_a2 "Ладно."
            # DOCX 3.0: абзац 29931
            ns_a2 "Давай добавим к твоим воспоминаниям ещё одну партию."
            # DOCX 3.0: абзац 29932
            ns_semyon "Желательно победную."
            # DOCX 3.0: абзац 29933
            ns_a2 "А вот это уже как выйдет."
            # DOCX 3.0: абзац 29934
            "Она улыбнулась и расчистила место на досках для карт."
        "— Мы ещё не знаем, исчезнет ли оно. Шов держится, пока мы с ним разбираемся":
            # DOCX 3.0: абзац 29936
            ns_semyon "Мы ещё не знаем, исчезнет ли оно."
            # DOCX 3.0: абзац 29936
            ns_semyon "Шов держится, пока мы с ним разбираемся."
            # DOCX 3.0: абзац 29937
            "A2 наклонила голову."
            # DOCX 3.0: абзац 29938
            ns_a2 "Думаешь, Девятка и правда сумеет добить эту штуку до конца?"
            # DOCX 3.0: абзац 29939
            ns_semyon "Понятия не имею."
            # DOCX 3.0: абзац 29939
            ns_semyon "Но утром у него уже получилось её закрыть."
            # DOCX 3.0: абзац 29940
            "Она глянула на моё левое запястье."
            # DOCX 3.0: абзац 29941
            ns_a2 "Главное, чтобы следующие проверки обошлись без новых травм."
            # DOCX 3.0: абзац 29942
            ns_semyon "Поддерживаю."
            # DOCX 3.0: абзац 29942
            ns_semyon "Мне за глаза хватило знакомства с местными корнями."
            # DOCX 3.0: абзац 29943
            "A2 улыбнулась."
            # DOCX 3.0: абзац 29944
            ns_a2 "Тогда не будем гадать наперёд."
            # DOCX 3.0: абзац 29945
            "Она коротко стукнула пальцем по колоде."
            # DOCX 3.0: абзац 29946
            ns_a2 "Тут хотя бы всё понятно."
            # DOCX 3.0: абзац 29947
            ns_semyon "Кроме того, что именно пришло тебе в руку."
            # DOCX 3.0: абзац 29948
            ns_a2 "Вот это и выяснишь."
            # DOCX 3.0: абзац 29949
            "Я положил остаток яблока на чистый платок и принялся раздавать."
    window auto
    # DOCX 29950: Общая ветка
    # DOCX 29950: Пауза
    # DOCX 3.0: абзац 29951
    "A2 подняла свои карты и внимательно в них всмотрелась."
    # DOCX 3.0: абзац 29951
    "Я едва успел рассовать свои по мастям, когда со стороны садовой дорожки донёсся громкий оклик."
    # DOCX 3.0: абзац 29952
    ns_pioneer "Эй!"
    # DOCX 3.0: абзац 29952
    ns_pioneer "Есть кто свободный?"
    # DOCX 3.0: абзац 29952
    ns_pioneer "На хоздворе помощь нужна!"
    # DOCX 3.0: абзац 29953
    "A2 опустила карты на колено и обернулась на голос."
    # DOCX 3.0: абзац 29953
    "Из-за яблонь вынырнул запыхавшийся пионер и, заметив нас, затормозил у дорожки."
    # DOCX 3.0: абзац 29954
    ns_pioneer "О, вы тут!"
    # DOCX 3.0: абзац 29954
    ns_pioneer "Выручите ненадолго?"
    # DOCX 3.0: абзац 29954
    ns_pioneer "Рук совсем не хватает."
    # DOCX 3.0: абзац 29955
    "A2 перевела взгляд на меня."
    # DOCX 3.0: абзац 29956
    ns_a2 "Ну что?"
    # DOCX 3.0: абзац 29956
    ns_a2 "Отложим партию?"
    # DOCX 3.0: абзац 29957
    "Я глянул в свой веер карт."
    # DOCX 3.0: абзац 29958
    ns_semyon "С учётом того, что мне не зашло ни одного козыря, предложение более чем своевременное."
    # DOCX 3.0: абзац 29959
    "A2 рассмеялась."
    # DOCX 3.0: абзац 29960
    ns_a2 "Считай, отскочил."
    # DOCX 3.0: абзац 29961
    "Она повернулась к пионеру."
    # DOCX 3.0: абзац 29962
    ns_a2 "Сейчас подойдём."
    # DOCX 3.0: абзац 29963
    ns_pioneer "Спасибо!"
    # DOCX 3.0: абзац 29963
    ns_pioneer "Мы на хоздворе!"
    # DOCX 3.0: абзац 29964
    "Он развернулся и трусцой побежал обратно по тропе."
    # DOCX 3.0: абзац 29964
    "Я сложил свои карты в стопку и передал A2; она собрала колоду, ровно постучала ею по ладони и убрала в карман юбки."
    # DOCX 3.0: абзац 29964
    "Заметив мою недоеденную половинку яблока, она протянула чистый уголок платка."
    # DOCX 3.0: абзац 29965
    ns_a2 "Заверни."
    # DOCX 3.0: абзац 29965
    ns_a2 "Потом доешь."
    # DOCX 3.0: абзац 29966
    "Я аккуратно обернул яблоко и сунул в свободный карман шорт — в другом по-прежнему лежало целое яблоко с площади."
    # DOCX 3.0: абзац 29966
    "A2 прихватила свой огрызок со скамейки."
    # DOCX 3.0: абзац 29967
    ns_semyon "Теперь у меня стратегический запас продовольствия на случай затяжных хозработ."
    # DOCX 3.0: абзац 29968
    ns_a2 "Только не вздумай обедать вместо того, чтобы помогать."
    # DOCX 3.0: абзац 29969
    "Я поднялся, опёршись правой рукой на доски."
    # DOCX 3.0: абзац 29969
    "A2 дождалась меня у тропинки."
    # DOCX 3.0: абзац 29969
    "На обратном пути мы снова прошли мимо яблони, под которой я успел распластаться; на этот раз я заранее и подчеркнуто аккуратно перешагнул через торчащий корень."
    # DOCX 3.0: абзац 29970
    ns_a2 "Гляди-ка, со второго захода осилил."
    # DOCX 3.0: абзац 29971
    ns_semyon "Учусь на собственных ошибках."
    # DOCX 3.0: абзац 29972
    "Она улыбнулась и пошла вперёд."
    # DOCX 29973: BG лагерная дорожка от старого сада к хозяйственному двору, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29973: AMB ambience_camp_center_day
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 29974
    "У выхода из сада A2 закинула огрызок в урну."
    # DOCX 3.0: абзац 29974
    "Впереди уже гудели голоса ребят со стороны хозяйственных построек."
    # DOCX 29975: SFX отдалённый стук деревянных ящиков
    # DOCX 3.0: абзац 29976
    ns_semyon "Интересно, во что мы опять вписались?"
    # DOCX 3.0: абзац 29977
    ns_a2 "Сейчас увидим."
    # DOCX 3.0: абзац 29978
    "Она свернула на дорожку к хоздвору, и я поравнялся с ней."
    # DOCX 29979: HIDE A2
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
    # DOCX 29979: JUMP V6D5_A2_CHORE
    jump ns_lit_d5_a2ca
