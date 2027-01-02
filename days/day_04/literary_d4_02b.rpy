# -*- coding: utf-8 -*-
label ns_lit_d4_02b:
    $ save_name = "D4-02B · Кто-то уже смотрел: данные и договорённость"
    $ ns_v611_scene = "D4-02B"
    $ ns_d1_scene_name = "Кто-то уже смотрел: данные и договорённость"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 17439: Звук: щелчок кнопки включения
    # DOCX 3.0: абзац 17441
    "Экран ожил тусклым светом, и по нему побежали несколько строчек мелкого текста."
    # DOCX 3.0: абзац 17442
    "Я не смог с ходу разобрать ни одного символа."
    # DOCX 3.0: абзац 17443
    "Девятка некоторое время перебирал пункты меню, сверяясь с техническими обозначениями на дисплее."
    if (('saved' if ns_edition_flags.get('day3_save_record', -1) == 0 else 'lost')) == "saved":
        # DOCX 3.0: абзац 17445
        ns_nines "Вот."
        # DOCX 3.0: абзац 17445
        ns_nines "Нашёл."
        # DOCX 3.0: абзац 17447
        ns_nines "Сейчас попробую открыть то, что мы вчера успели сохранить."
        # DOCX 17448: Звук: короткий треск помех
        # DOCX 3.0: абзац 17449
        "На дисплее вспыхнула картинка, перечёркнутая горизонтальными полосами ряби."
        # DOCX 3.0: абзац 17450
        "Несколько секунд изображение дёргалось и срывалось, то и дело пропадая почти полностью."
        # DOCX 3.0: абзац 17451
        "Сквозь серые помехи наконец проступили лагерные ворота."
        # DOCX 17452: Новый CG (нет в оригинальном БЛ): cg_x_record — зернистый кадр с экрана прибора в полосах помех: лагерные ворота «Совёнка», край жёлтого автобуса «Икарус» и размытая фигура Семёна с сумкой на плече, снятая со стороны деревьев
        play sound "mods/Nier sovyonok/audio/sfx/gate_static.ogg"
        show ns_lit_interference as ns_ed_frame zorder 100
        with Dissolve(.18)
        # DOCX 3.0: абзац 17453
        ns_semyon "Погоди…"
        # DOCX 3.0: абзац 17454
        "Возле ворот виднелся бок жёлтого «Икаруса», а ближе к камере стоял человек с сумкой на плече."
        # DOCX 3.0: абзац 17455
        "Картинка была слишком мутной, чтобы разглядеть черты лица, но вот сумку я узнал моментально."
        # DOCX 3.0: абзац 17456
        "Знакомый потёртый ремень, который вечно норовил соскользнуть с плеча."
        # DOCX 3.0: абзац 17457
        "Я даже вспомнил, как раздражённо поправлял его в первый день, когда только вылез у ворот."
        # DOCX 3.0: абзац 17458
        ns_semyon "Да это же я."
        # DOCX 3.0: абзац 17459
        "Девятка придвинул прибор поближе ко мне."
        # DOCX 3.0: абзац 17462
        "Кадр поплыл в сторону."
        # DOCX 3.0: абзац 17463
        "Между объективом и воротами мелькнули ветки, а потом автобус почти целиком скрылся за широким стволом дерева."
        # DOCX 3.0: абзац 17464
        "В узком просвете между листьями мелькнул край дорожки."
        # DOCX 3.0: абзац 17465
        "Ещё пара сантиметров — и стало бы ясно, с какой именно точки снимали ворота."
        # DOCX 3.0: абзац 17466
        "Но тёмный ствол наглухо перекрыл весь кадр."
        # DOCX 17467: Звук: треск помех
        # DOCX 3.0: абзац 17468
        "Изображение рассыпалось на серые полосы и погасло."
        # DOCX 17469: CG OFF
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        $ renpy.with_statement(Dissolve(.65), always=True)
        # DOCX 17470: Фон: int_house_of_mt_day — интерьер домика Белой, утро (стандартный фон БЛ)
        $ ns_d1_time = "УТРО"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_house_of_mt_day', 'int_house_of_mt_day')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'int_house_of_mt_day'
        $ ns_v33_cg = None
        $ ns_room_ambience('int_house_of_mt_day')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 3.0: абзац 17471
        "Я несколько секунд смотрел на погасший экран."
        # DOCX 3.0: абзац 17472
        ns_semyon "Девятка, это ты снимал?"
        # DOCX 3.0: абзац 17473
        ns_nines "Я?"
        # DOCX 3.0: абзац 17474
        ns_semyon "Ну да."
        # DOCX 3.0: абзац 17474
        ns_semyon "В первый день."
        # DOCX 3.0: абзац 17474
        ns_semyon "Может, вы как-то следите за воротами?"
        # DOCX 3.0: абзац 17475
        "Он покачал головой."
        # DOCX 3.0: абзац 17476
        ns_nines "Когда ты приехал, я сидел у себя в домике."
        # DOCX 3.0: абзац 17476
        ns_nines "Мы вообще встретились намного позже."
        # DOCX 3.0: абзац 17477
        "Белая шагнула ближе к столу."
        # DOCX 3.0: абзац 17478
        ns_white "И подобной записи ни на одном из наших устройств не было."
        # DOCX 3.0: абзац 17480
        ns_semyon "Выходит, кто-то наблюдал за мной ещё до того, как я вообще переступил порог лагеря?"
        # DOCX 3.0: абзац 17481
        ns_white "Запись показывает, что ворота уже находились под чьим-то наблюдением."
        # DOCX 3.0: абзац 17481
        ns_white "Кто именно снимал и зачем — пока неизвестно."
        # DOCX 3.0: абзац 17482
        "Девятка раскрыл блокнот и быстро нашёл нужную страницу среди вчерашних записей."
        # DOCX 3.0: абзац 17483
        ns_nines "Подождите."
        # DOCX 3.0: абзац 17483
        ns_nines "Получается, это случилось ещё до того, как Семён принёс найденную деталь."
        # DOCX 3.0: абзац 17485
        ns_white "Семён, ты ведь нашёл её уже после прибытия?"
        # DOCX 3.0: абзац 17486
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 17486
        ns_semyon "Когда я вылезал из автобуса, при мне была только сумка."
        # DOCX 3.0: абзац 17488
        ns_white "Значит, наблюдение началось до находки."
        # DOCX 3.0: абзац 17488
        ns_white "Она не могла быть причиной появления этой записи."
        # DOCX 3.0: абзац 17489
        ns_semyon "А зачем эта железка тогда вообще всплыла?"
        # DOCX 3.0: абзац 17490
        ns_nines "Благодаря ей мы вовремя заметили часть изменений."
        # DOCX 3.0: абзац 17490
        ns_nines "Но это вовсе не означает, что она сама их вызвала."
        # DOCX 3.0: абзац 17492
        "А я всё время думал: не полез бы тогда за железкой, и жил бы спокойно."
        # DOCX 3.0: абзац 17492
        "Чего уж теперь на себя злиться."
        # DOCX 3.0: абзац 17494
        ns_semyon "Значит, всё закрутилось раньше."
        # DOCX 3.0: абзац 17495
        ns_white "Как минимум раньше твоей находки."
        # DOCX 3.0: абзац 17496
        "Девятка закрыл окно воспроизведения."
    else:
        # DOCX 3.0: абзац 17498
        "Девятка открыл журнал сигналов."
        # DOCX 3.0: абзац 17499
        "Вместо картинки на дисплее высветились сухие строчки обозначений, разделённые пустыми промежутками."
        # DOCX 3.0: абзац 17500
        ns_nines "Видеозаписи тут нет."
        # DOCX 3.0: абзац 17500
        ns_nines "Только несколько запросов, которые прибор успел поймать до того, как узел отключился."
        # DOCX 3.0: абзац 17502
        ns_nines "Вот эти коды удалось вытащить напрямую оттуда."
        # DOCX 3.0: абзац 17503
        "Потом Девятка раскрыл свой блокнот и пододвинул его ко мне."
        # DOCX 3.0: абзац 17504
        ns_nines "А это уже мои записи."
        # DOCX 3.0: абзац 17504
        ns_nines "Здесь я отмечал, в каком порядке приходили сигналы и какие из них повторялись."
        # DOCX 3.0: абзац 17506
        "Одни обозначения шли подряд по нескольку раз, а напротив других Девятка наставил жирных вопросительных знаков."
        # DOCX 3.0: абзац 17507
        ns_semyon "Выходит, увидеть, что там творилось до нашего прихода, мы уже не сможем?"
        # DOCX 3.0: абзац 17508
        ns_nines "Нет."
        # DOCX 3.0: абзац 17508
        ns_nines "Для этого нужно было дождаться копирования записи."
        # DOCX 3.0: абзац 17510
        "Вчера я предпочёл не рисковать остальными ради файла."
        # DOCX 3.0: абзац 17511
        ns_semyon "Ладно."
        # DOCX 3.0: абзац 17511
        ns_semyon "А что мы всё-таки имеем на руках?"
        # DOCX 3.0: абзац 17512
        "Девятка снова сверился с экраном и перелистнул несколько страниц блокнота назад."
        # DOCX 3.0: абзац 17513
        ns_nines "Вот."
        # DOCX 3.0: абзац 17513
        ns_nines "Посмотри на этот запрос."
        # DOCX 3.0: абзац 17514
        "Он ткнул в одну из строк на дисплее, а потом нашёл точно такое же обозначение в своих более ранних заметках."
        # DOCX 3.0: абзац 17515
        ns_nines "Точно такой же запрос я уже ловил раньше."
        # DOCX 3.0: абзац 17516
        "Белая наклонилась над блокнотом."
        # DOCX 3.0: абзац 17517
        ns_white "Когда именно?"
        # DOCX 3.0: абзац 17518
        ns_nines "Ещё до того, как Семён принёс найденную деталь."
        # DOCX 3.0: абзац 17518
        ns_nines "Я тогда пытался разобраться, откуда лезут помехи в лагерном громкоговорителе."
        # DOCX 3.0: абзац 17519
        ns_semyon "И уже тогда было ясно, что это не обычные наводки?"
        # DOCX 3.0: абзац 17520
        ns_nines "Нет."
        # DOCX 3.0: абзац 17520
        ns_nines "Поэтому я и выписал код отдельно — никак не получалось вычислить источник."
        # DOCX 3.0: абзац 17521
        "Белая сравнила строчки в блокноте с данными на экране."
        # DOCX 3.0: абзац 17522
        ns_white "Ты можешь определить, когда этот сигнал появился впервые?"
        # DOCX 3.0: абзац 17524
        ns_nines "Только момент, когда я сам на него наткнулся."
        # DOCX 3.0: абзац 17524
        ns_nines "До этого я ничего похожего целенаправленно не искал."
        # DOCX 3.0: абзац 17526
        ns_semyon "Постойте."
        # DOCX 3.0: абзац 17526
        ns_semyon "Если сигнал гулял по лагерю ещё до того, как я подобрал ту железку, значит, дело вообще не в ней?"
        # DOCX 3.0: абзац 17527
        ns_white "По крайней мере, она точно не могла быть причиной появления этого сигнала."
        # DOCX 3.0: абзац 17528
        ns_nines "Зато после того, как ты её принёс, мы хотя бы поняли, на что вообще стоит смотреть."
        # DOCX 3.0: абзац 17529
        ns_semyon "Выходит, она просто помогла вам заметить то, что уже шло полным ходом?"
        # DOCX 3.0: абзац 17532
        "Получалось, пока я безмятежно ходил по лагерю и занимался своими делами, Девятка уже бился над чем-то, что сперва принял за обычные помехи в динамике."
        # DOCX 3.0: абзац 17533
        "И никто не знал, сколько это тянулось до того, как он вообще обратил на них внимание."
    # DOCX 17535: Общая ветка
    # DOCX 3.0: абзац 17536
    "Белая вернулась к схеме лагеря."
    # DOCX 3.0: абзац 17537
    "Она развернула лист и указала на основную аллею, ведущую от эстрады к жилым домикам."
    # DOCX 3.0: абзац 17538
    ns_white "Семён, помнишь, где именно находился, когда вчера услышал шум воды?"
    # DOCX 3.0: абзац 17540
    "На бумаге расстояния между домиками казались куда скромнее, чем когда идёшь там пешком."
    # DOCX 3.0: абзац 17541
    "Пришлось с минуту повертеть взглядом по линиям, прежде чем я опознал нужную дорожку."
    # DOCX 3.0: абзац 17542
    ns_semyon "Вот отсюда я шёл."
    # DOCX 3.0: абзац 17543
    "Я провёл пальцем вдоль основной аллеи и остановился возле развилки."
    # DOCX 3.0: абзац 17544
    ns_semyon "Кажется, здесь я впервые услышал шум воды."
    # DOCX 3.0: абзац 17544
    ns_semyon "Но точное место не назову."
    # DOCX 3.0: абзац 17545
    ns_white "Что было перед глазами в тот момент?"
    # DOCX 3.0: абзац 17547
    ns_semyon "Я вытряхнул камешек из кеда и снова вышел на асфальт."
    # DOCX 3.0: абзац 17547
    ns_semyon "Впереди ещё горел фонарь возле развилки."
    # DOCX 3.0: абзац 17548
    "Она протянула мне карандаш."
    # DOCX 3.0: абзац 17549
    ns_white "Поставь точку в этом месте."
    # DOCX 3.0: абзац 17550
    "Правой рукой я отметил место на аллее возле развилки."
    # DOCX 3.0: абзац 17551
    "Девятка наклонился над листом."
    # DOCX 3.0: абзац 17552
    ns_nines "Хм."
    # DOCX 3.0: абзац 17552
    ns_nines "У меня вышло немного дальше."
    # DOCX 3.0: абзац 17553
    "Он указал на карандашную отметку, которую Белая нанесла ещё до нашего прихода."
    # DOCX 3.0: абзац 17554
    ns_semyon "Насколько дальше?"
    # DOCX 3.0: абзац 17555
    "Девятка показал промежуток между двумя точками."
    # DOCX 3.0: абзац 17556
    "На бумаге их разделяло всего несколько миллиметров."
    # DOCX 3.0: абзац 17557
    ns_nines "Примерно тут."
    # DOCX 3.0: абзац 17557
    ns_nines "Но я опирался на собственные замеры и наблюдения."
    # DOCX 3.0: абзац 17559
    ns_semyon "Может, поставить одну общую посередине?"
    # DOCX 3.0: абзац 17560
    "Она покачала головой."
    # DOCX 3.0: абзац 17561
    ns_white "Не нужно."
    # DOCX 3.0: абзац 17561
    ns_white "Ты отметил место, где услышал звук, а Девятка ориентировался на другие признаки."
    # DOCX 3.0: абзац 17561
    ns_white "Не факт, что речь об одной и той же точке."
    # DOCX 3.0: абзац 17562
    "Я положил карандаш обратно на стол."
    # DOCX 3.0: абзац 17564
    ns_semyon "И что нам с этим делать?"
    # DOCX 3.0: абзац 17564
    ns_semyon "Обходить этот участок десятой дорогой?"
    # DOCX 3.0: абзац 17565
    ns_white "Закрытый участок пока обходим."
    # DOCX 3.0: абзац 17565
    ns_white "И не рассчитываем, что за его пределами ничего подобного не случится."
    # DOCX 3.0: абзац 17566
    "Она провела пальцем по соседним дорожкам."
    # DOCX 3.0: абзац 17567
    ns_white "Если сбой проявится в другом месте, каждый должен заранее понимать, как действовать."
    # DOCX 3.0: абзац 17569
    ns_semyon "Например, если кто-то услышит такой же шум воды, как я вчера?"
    # DOCX 3.0: абзац 17570
    ns_white "Или голос."
    # DOCX 3.0: абзац 17571
    "Девятка оторвался от блокнота."
    # DOCX 3.0: абзац 17572
    ns_nines "Особенно если покажется, что этот голос зовёт кого-нибудь по имени."
    # DOCX 3.0: абзац 17573
    ns_semyon "Даже если голос покажется знакомым?"
    # DOCX 3.0: абзац 17574
    ns_white "Тем более в этом случае."
    # DOCX 3.0: абзац 17574
    ns_white "Первым делом нужно предупредить тех, кто рядом."
    # DOCX 3.0: абзац 17574
    ns_white "Ходить проверять источник в одиночку запрещено."
    # DOCX 3.0: абзац 17577
    "А ведь на моём месте спокойно мог оказаться кто угодно."
    # DOCX 3.0: абзац 17578
    ns_semyon "Надо ещё отдельно сказать, чтобы за забытыми вещами никто не бегал в одиночку."
    # DOCX 3.0: абзац 17580
    ns_semyon "Ну, представь: человек перепугался, рванул прочь, а через минуту вспомнил, что выронил сумку или книгу."
    # DOCX 3.0: абзац 17580
    ns_semyon "И пойдёт быстренько забрать, пока не стемнело."
    # DOCX 3.0: абзац 17581
    ns_nines "И никто даже не узнает, куда он делся."
    # DOCX 3.0: абзац 17583
    ns_white "Верно."
    # DOCX 3.0: абзац 17583
    ns_white "Обязательно проговорим это отдельно."
    # DOCX 3.0: абзац 17584
    "Она взяла карандаш и набросала несколько коротких пунктов на чистом листке."
    # DOCX 3.0: абзац 17585
    "С улицы через открытое окно влетел смех."
    # DOCX 3.0: абзац 17586
    "По дорожке пробежала компания пионеров, и вскоре топот стих вдали."
    # DOCX 3.0: абзац 17588
    "Ребята бегали по тем же самым дорожкам, по которым вчера спокойно гулял я."
    # DOCX 3.0: абзац 17589
    "Кто-нибудь запросто мог свернуть за угол просто от нечего делать или чтобы срезать путь до своего домика."
    # DOCX 3.0: абзац 17590
    ns_semyon "Слушайте, а когда вы собираетесь рассказать остальным?"
    # DOCX 3.0: абзац 17592
    ns_white "Лучше собрать всех прямо сегодня утром и спокойно объяснить правила безопасности."
    # DOCX 3.0: абзац 17593
    ns_semyon "А можно я сам расскажу, что со мной вчера стряслось?"
    # DOCX 3.0: абзац 17595
    ns_nines "Ты уверен?"
    # DOCX 3.0: абзац 17596
    ns_semyon "Да."
    # DOCX 3.0: абзац 17596
    ns_semyon "Я же там сам побывал."
    # DOCX 3.0: абзац 17596
    ns_semyon "Если посыпятся вопросы, постараюсь ответить как есть."
    # DOCX 3.0: абзац 17598
    ns_semyon "Только хотелось бы, чтобы вы оба стояли рядом."
    # DOCX 3.0: абзац 17598
    ns_semyon "Если начну путаться или не смогу что-то толком объяснить — подхватите."
    # DOCX 3.0: абзац 17600
    ns_white "Хорошо."
    # DOCX 3.0: абзац 17600
    ns_white "Начнёшь ты, а мы дополним всё, что потребуется."
    # DOCX 3.0: абзац 17602
    ns_nines "Конечно, поможем."
    # DOCX 3.0: абзац 17603
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 17604
    "Он повернулся к прибору, закрыл открытые окна и нажал кнопку выключения."
    # DOCX 17605: Звук: короткий сигнал отключения прибора
    # DOCX 3.0: абзац 17606
    "Дисплей погас."
    # DOCX 3.0: абзац 17607
    "Девятка убрал прибор в чехол, захлопнул блокнот и сунул его обратно в нагрудный карман."
    # DOCX 3.0: абзац 17608
    "Белая сдвинула остальные бумаги в сторону, чтобы сложить схему и взять её с собой."
    # DOCX 3.0: абзац 17609
    "Я поднялся со стула, оперевшись правой ладонью о край стола, и поправил рукав возле бинта."
    # DOCX 3.0: абзац 17610
    ns_white "Ну что, Семён, готов?"
    # DOCX 3.0: абзац 17612
    ns_semyon "Пожалуй, да."
    # DOCX 3.0: абзац 17613
    "Оставалось только сообразить, с какой фразы вообще начинать такой разговор."
    # DOCX 17614: Скрыть спрайт: Белая
    hide ns_d1_white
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
    # DOCX 17615: Скрыть спрайт: 9S
    hide ns_d1_nines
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
    # DOCX 17616: JUMP V6D4_01
    jump ns_lit_d4_03a
