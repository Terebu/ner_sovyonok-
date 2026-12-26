# -*- coding: utf-8 -*-
label ns_lit_d4_05b:
    $ save_name = "D4-05B · Шкаф без номера: чужая подпись"
    $ ns_v611_scene = "D4-05B"
    $ ns_d1_scene_name = "Шкаф без номера: чужая подпись"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 18460
    "Тесёмки оказались затянуты на совесть."
    # DOCX 3.0: абзац 18461
    "Стоило мне потянуть за один конец, как вся папка послушно поехала по столу."
    # DOCX 3.0: абзац 18462
    "Белая прижала картон ладонью."
    # DOCX 3.0: абзац 18463
    ns_white "Попробуйте потянуть с другой стороны."
    # DOCX 3.0: абзац 18464
    "Я подцепил петельку указательным пальцем правой руки и аккуратно выдернул её из узла."
    # DOCX 3.0: абзац 18465
    "Поддалась."
    # DOCX 3.0: абзац 18466
    "Внутри не оказалось ни таблиц, ни типографских бланков — один плотный лист бумаги, прихваченный к картону ржавой скрепкой."
    # DOCX 3.0: абзац 18467
    "Я уже собирался читать с первой строки, но глаз сразу зацепился за почерк."
    # DOCX 3.0: абзац 18468
    "Буква «т» выходила почти печатной, а у строчной «д» вместо аккуратного хвостика болталась кривая петля."
    # DOCX 3.0: абзац 18469
    "Я сам всю жизнь писал точно так же."
    # DOCX 3.0: абзац 18470
    "Придвинув папку поближе, я склонился над листом."
    # DOCX 18471: Вставка документа
    show expression Solid("#000000") as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 18472
    "«Запись №3 (22.08.85): Автобус снова высадил у ворот в полдень. Вместо Слави встретила чужая, домики те же, а лица не те. За лесом стена и пустые окна. Если останусь до седьмого дня — проверю, куда ведёт дорога за поворотом. Главное не потерять билет. — А. Соколов»."
    # DOCX 18473: Конец вставки документа
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 18474
    "Я дочитал до подписи и сразу прыгнул глазами обратно к имени Слави."
    # DOCX 3.0: абзац 18475
    "Кто бы это ни написал, он откуда-то знал, кого именно должен был увидеть у автобуса."
    # DOCX 3.0: абзац 18476
    "Когда Девятка потянулся развернуть папку к себе, я машинально прижал лист пальцем."
    # DOCX 3.0: абзац 18477
    "«Главное не потерять билет»."
    # DOCX 3.0: абзац 18478
    "Свободная рука сама дёрнулась к карману шорт."
    # DOCX 3.0: абзац 18479
    "Пусто."
    # DOCX 3.0: абзац 18480
    "Да остынь ты, Семён."
    # DOCX 3.0: абзац 18481
    "Сам же с утра убрал книгу с билетом подальше от окна."
    # DOCX 3.0: абзац 18482
    "Я задержал палец под самой нижней строчкой."
    # DOCX 3.0: абзац 18483
    ns_semyon "У меня в домике тоже лежит старый автобусный билет."
    # DOCX 3.0: абзац 18483
    ns_semyon "Я им книгу закладываю."
    # DOCX 3.0: абзац 18484
    ns_white "Он был при тебе ещё в день приезда?"
    # DOCX 3.0: абзац 18485
    ns_semyon "Ещё до посадки."
    # DOCX 3.0: абзац 18485
    ns_semyon "Едва на площади не посеял."
    # DOCX 3.0: абзац 18486
    "Белая подтянула к себе листок с датами и сделала короткую пометку на полях."
    # DOCX 3.0: абзац 18487
    ns_white "Не выбрасывай его, пожалуйста."
    # DOCX 3.0: абзац 18487
    ns_white "Пока мы даже не понимаем, про какой именно рейс он писал."
    # DOCX 3.0: абзац 18488
    "Девятка всё ещё терпеливо ждал, когда я отпущу страницу."
    # DOCX 3.0: абзац 18489
    ns_nines "Семён?"
    # DOCX 3.0: абзац 18490
    ns_semyon "Погоди секунду."
    # DOCX 3.0: абзац 18491
    ns_semyon "Девятка, дай-ка карандаш."
    # DOCX 3.0: абзац 18492
    "Он протянул мне карандаш, которым записывал даты."
    # DOCX 3.0: абзац 18493
    ns_semyon "И блокнот."
    # DOCX 3.0: абзац 18493
    ns_semyon "Можно на чистом листе пару слов черкнуть?"
    # DOCX 3.0: абзац 18494
    ns_nines "Конечно."
    # DOCX 3.0: абзац 18495
    "Он перелистнул несколько страниц и положил раскрытый блокнот передо мной."
    # DOCX 3.0: абзац 18496
    "Я вывел слово «домики»."
    # DOCX 3.0: абзац 18497
    "Ниже дописал — «стена»."
    # DOCX 3.0: абзац 18498
    "Не пытаясь подстраиваться под чужую руку, добавил «билет» и отложил карандаш."
    # DOCX 3.0: абзац 18499
    "Девятка подвинул блокнот вплотную к архивному листу."
    # DOCX 3.0: абзац 18500
    ns_nines "Ого."
    # DOCX 3.0: абзац 18501
    "Белая наклонилась над столом."
    # DOCX 3.0: абзац 18502
    ns_white "И правда очень похоже."
    # DOCX 3.0: абзац 18503
    "Я ткнул пальцем в собственную строчку."
    # DOCX 3.0: абзац 18504
    ns_semyon "Вот смотри."
    # DOCX 3.0: абзац 18504
    ns_semyon "Я всегда так рисую «т»."
    # DOCX 3.0: абзац 18504
    ns_semyon "А эту дурацкую петлю у «д» мне ещё в начальной школе пытались выбить."
    # DOCX 3.0: абзац 18505
    "Девятка придирчиво сравнил оба листа."
    # DOCX 3.0: абзац 18506
    ns_nines "Даже наклон строк почти один в один."
    # DOCX 3.0: абзац 18507
    ns_semyon "Да я и без лупы вижу."
    # DOCX 3.0: абзац 18508
    "Девятка потянулся к чехлу с прибором, лежавшему рядом со схемой."
    # DOCX 3.0: абзац 18509
    ns_nines "Можно я сниму оба образца?"
    # DOCX 3.0: абзац 18510
    ns_white "Только не повредите подлинник."
    # DOCX 3.0: абзац 18511
    ns_nines "Разумеется."
    # DOCX 3.0: абзац 18511
    ns_nines "Сам лист я трогать не стану."
    # DOCX 18512: Звук: расстёгиваемая молния чехла
    # DOCX 3.0: абзац 18513
    "Он вынул прибор, включил питание и переключил режим."
    # DOCX 18514: Звук: короткий электронный сигнал
    # DOCX 3.0: абзац 18515
    "Девятка навёл камеру прибора на старый документ."
    # DOCX 3.0: абзац 18516
    "Когда ржавая скрепка поймала блик, он сместил корпус ближе к окну, пока на дисплее чётко не проступил край нижней строки."
    # DOCX 3.0: абзац 18517
    "Следом точно так же снял страницу из своего блокнота."
    # DOCX 3.0: абзац 18518
    "На экране рядом легли два уменьшенных снимка."
    # DOCX 3.0: абзац 18519
    "Девятка приблизил отдельные слова и сопоставил одинаковые буквы."
    # DOCX 3.0: абзац 18520
    ns_nines "Глянь: у него петля точно так же наползает на букву снизу."
    # DOCX 3.0: абзац 18520
    ns_nines "И обе строчки уходят под одним углом."
    # DOCX 3.0: абзац 18521
    ns_semyon "И что из этого следует?"
    # DOCX 3.0: абзац 18522
    ns_nines "Пока только то, что почерки поразительно похожи."
    # DOCX 3.0: абзац 18522
    ns_nines "Для серьёзной экспертизы нужно куда больше текста."
    # DOCX 3.0: абзац 18523
    "Я снова глянул на подпись в конце листа."
    # DOCX 3.0: абзац 18524
    ns_semyon "Только я Персунов."
    # DOCX 3.0: абзац 18524
    ns_semyon "Семён Персунов."
    # DOCX 3.0: абзац 18524
    ns_semyon "Никакой не Соколов."
    # DOCX 3.0: абзац 18525
    ns_white "Мы в курсе, Семён."
    # DOCX 3.0: абзац 18526
    ns_semyon "Я просто на всякий случай уточнил."
    # DOCX 3.0: абзац 18527
    "Девятка отставил прибор и раскрыл блокнот на странице с архивными датами."
    # DOCX 3.0: абзац 18528
    ns_nines "А что, если всё действительно завязано на повторении?"
    # DOCX 3.0: абзац 18529
    ns_semyon "В каком смысле?"
    # DOCX 3.0: абзац 18530
    ns_nines "Допустим, здесь работает петля."
    # DOCX 3.0: абзац 18530
    ns_nines "Человек снова и снова попадает в лагерь, события частично повторяются, но каждый раз с небольшими сдвигами."
    # DOCX 3.0: абзац 18531
    "Он указал карандашом на три даты."
    # DOCX 3.0: абзац 18532
    ns_nines "Или повторяется не сам человек, а оставленный им след."
    # DOCX 3.0: абзац 18532
    ns_nines "Тогда и совпадение почерков легко объяснить."
    # DOCX 3.0: абзац 18533
    ns_semyon "Выходит, этот Соколов мог угодить сюда по той же схеме, что и я?"
    # DOCX 3.0: абзац 18534
    ns_nines "Да."
    # DOCX 3.0: абзац 18534
    ns_nines "И если сложить все три даты вместе, получается…"
    # DOCX 3.0: абзац 18535
    "Белая опустила ладонь прямо на раскрытый блокнот."
    # DOCX 3.0: абзац 18536
    ns_white "Не торопитесь."
    # DOCX 3.0: абзац 18537
    "Девятка поднял голову."
    # DOCX 3.0: абзац 18538
    ns_white "Пока это всего лишь рабочая гипотеза."
    # DOCX 3.0: абзац 18538
    ns_white "Не больше."
    # DOCX 3.0: абзац 18539
    "Она подвинула к нам первую папку."
    # DOCX 3.0: абзац 18540
    ns_white "Бумаги подтверждают, что повторные заезды уже случались."
    # DOCX 3.0: абзац 18540
    ns_white "Архивные ленты показывают, что наблюдение шло задолго до нашей смены."
    # DOCX 3.0: абзац 18540
    ns_white "Но ни один из этих листов не доказывает, что во всех трёх случаях речь идёт об одном и том же человеке."
    # DOCX 3.0: абзац 18541
    "Девятка опустил карандаш."
    # DOCX 3.0: абзац 18542
    ns_nines "Да."
    # DOCX 3.0: абзац 18542
    ns_nines "Вы правы."
    # DOCX 3.0: абзац 18543
    "Я указал на последнюю фразу третьей записки."
    # DOCX 3.0: абзац 18544
    ns_semyon "А неизвестно, дошёл ли он всё-таки до дороги за поворотом?"
    # DOCX 3.0: абзац 18545
    "Белая осторожно поддела край листа, не вытаскивая его из-под скрепки."
    # DOCX 3.0: абзац 18546
    "Под ним виднелся голый серый картон."
    # DOCX 3.0: абзац 18547
    ns_white "Продолжения нет."
    # DOCX 3.0: абзац 18548
    ns_semyon "И отметки, что он уехал?"
    # DOCX 3.0: абзац 18549
    ns_white "Тоже нет."
    # DOCX 3.0: абзац 18550
    "Я откинулся на спинку стула."
    # DOCX 3.0: абзац 18551
    "Выходило, Соколов собирался дотянуть до седьмого дня и проверить дорогу за лесным поворотом."
    # DOCX 3.0: абзац 18552
    "А чем закончилась эта затея — не знал никто."
    # DOCX 3.0: абзац 18553
    "Девятка сохранил снимки в памяти прибора и черкнул в блокноте пару строк про сходство почерков."
    # DOCX 3.0: абзац 18554
    ns_nines "Надо будет сравнить их потом спокойнее и подробнее."
    # DOCX 3.0: абзац 18555
    ns_semyon "Только не переименовывай меня заранее в Соколова."
    # DOCX 3.0: абзац 18556
    ns_nines "Не стану."
    # DOCX 3.0: абзац 18557
    "Он улыбнулся и дописал строчку."
    # DOCX 18558: Пауза
    # DOCX 3.0: абзац 18559
    "Белая аккуратно поправила лист под скрепкой и закрыла третью папку."
    # DOCX 3.0: абзац 18560
    "Я помог ей завязать тесёмку, придержав свободный конец правой рукой."
    # DOCX 3.0: абзац 18561
    "Она собрала все три папки и убрала их на полку зелёного шкафа."
    # DOCX 18562: Звук: щелчок дверцы шкафа
    # DOCX 3.0: абзац 18563
    "Белая провернула маленький латунный ключ, дёрнула ручку для проверки и сунула связку в карман."
    # DOCX 3.0: абзац 18564
    "Девятка тем временем выключил прибор и застегнул чехол."
    # DOCX 3.0: абзац 18565
    "Я решил, что на этом наша экскурсия по архивам закончена, но Белая вернулась к столу и взяла чистый лист бумаги."
    # DOCX 3.0: абзац 18566
    "Она выписала в столбик три даты, в двух словах пометила содержание каждой папки и замерла над нижней строкой."
    # DOCX 3.0: абзац 18567
    "Карандаш несколько секунд висел над бумагой."
    # DOCX 3.0: абзац 18568
    ns_semyon "А остальным вы про это расскажете?"
    # DOCX 3.0: абзац 18569
    "Белая положила карандаш на стол."
    # DOCX 3.0: абзац 18570
    ns_white "Не уверена, что прямо сейчас стоит вываливать содержимое этих папок на весь лагерь."
    # DOCX 3.0: абзац 18571
    ns_semyon "Почему?"
    # DOCX 3.0: абзац 18572
    ns_white "Представьте, что начнётся, если мы покажем всем последнюю записку и расскажем про совпадение почерков."
    # DOCX 3.0: абзац 18572
    ns_white "Даже мы втроём пока не понимаем, что это значит."
    # DOCX 3.0: абзац 18573
    "Она коснулась пальцами листа со сводкой."
    # DOCX 3.0: абзац 18574
    ns_white "Кто-нибудь тут же решит, что Семён уже не первый раз приезжает сюда под чужими фамилиями."
    # DOCX 3.0: абзац 18574
    ns_white "Другие начнут паниковать, что из лагеря вообще нельзя уехать."
    # DOCX 3.0: абзац 18574
    ns_white "И всё это — на голых догадках."
    # DOCX 3.0: абзац 18575
    "Девятка захлопнул блокнот, но в карман убирать не стал."
    # DOCX 3.0: абзац 18576
    ns_nines "Но мы же сами сегодня утром пообещали всем, что будем разбирать новые данные вместе."
    # DOCX 3.0: абзац 18577
    "Белая повернулась к нему."
    # DOCX 3.0: абзац 18578
    ns_nines "Если сейчас снова всё придержим при себе, выйдет, что мы первыми нарушили собственное слово."
    # DOCX 3.0: абзац 18579
    "Она промолчала."
    # DOCX 3.0: абзац 18580
    "Я покосился на запертый зелёный шкаф."
    # DOCX 3.0: абзац 18581
    "Утром у эстрады я сам рвался выложить всё начистоту."
    # DOCX 3.0: абзац 18582
    "А сейчас впервые поймал себя на мысли, как соблазнительно было бы промолчать хоть про часть находок."
    # DOCX 3.0: абзац 18583
    "Особенно когда в деле всплыл неизвестный, который выводил буквы почти моей рукой."
    # DOCX 3.0: абзац 18584
    ns_semyon "Может, сперва соберём узкий круг?"
    # DOCX 3.0: абзац 18584
    ns_semyon "А потом уже вместе решим, что именно выносить на всех."
    # DOCX 3.0: абзац 18585
    "Белая немного поразмыслила и придвинула к себе лист со сводкой."
    # DOCX 3.0: абзац 18586
    ns_white "Хорошо."
    # DOCX 3.0: абзац 18586
    ns_white "Соберём небольшой совет."
    # DOCX 3.0: абзац 18587
    "Она дописала пару строк и подняла глаза."
    # DOCX 3.0: абзац 18588
    ns_white "Позовём 2B, A2 и 21O."
    # DOCX 3.0: абзац 18588
    ns_white "Вместе с нами выйдет шесть человек."
    # DOCX 3.0: абзац 18588
    ns_white "Обсудим находки и решим, что говорить остальным."
    # DOCX 3.0: абзац 18589
    ns_nines "Когда?"
    # DOCX 3.0: абзац 18590
    "Белая взглянула на часы."
    # DOCX 3.0: абзац 18591
    ns_white "Через двадцать минут, за клубами."
    # DOCX 3.0: абзац 18591
    ns_white "До обеда должны управиться."
    # DOCX 3.0: абзац 18592
    "Девятка убрал блокнот в карман и подхватил чехол с прибором."
    # DOCX 3.0: абзац 18593
    ns_nines "Тогда я пойду предупрежу остальных."
    # DOCX 3.0: абзац 18594
    ns_white "Спасибо."
    # DOCX 3.0: абзац 18594
    ns_white "Я пока допишу сводку."
    # DOCX 3.0: абзац 18594
    ns_white "Оригиналы останутся здесь."
    # DOCX 3.0: абзац 18595
    "Я поднялся со стула и поправил рукав возле бинта."
    # DOCX 3.0: абзац 18596
    "Девятка подошёл к двери и распахнул её."
    # DOCX 3.0: абзац 18597
    "Я шагнул следом, но на самом пороге всё равно обернулся на зелёный шкаф."
    # DOCX 18598: Скрыть спрайт: Белая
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
    # DOCX 18599: Фон: ext_house_of_mt_day — крыльцо домика Белой, день (стандартный фон БЛ)
    $ ns_d1_time = "УТРО"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_house_of_mt_day', 'ext_house_of_mt_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_house_of_mt_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_house_of_mt_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 18600: Амбиент: пение птиц, шелест листвы
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 18601
    "Девятка уже ждал меня на крыльце."
    # DOCX 3.0: абзац 18602
    "Я переступил порог."
    # DOCX 3.0: абзац 18603
    "Девятка дождался, пока я спущусь по ступенькам, а у меня перед глазами всё ещё маячила кривая петля буквы «д», зацепившая нижнюю строчку."
    # DOCX 3.0: абзац 18604
    "Главное — не потерять билет."
    # DOCX 18605: JUMP V6D4_COUNCIL
    jump ns_lit_d4_06a
