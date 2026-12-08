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
    "Я перекинул полотенце через плечо и направился к умывальникам."
    "На улице заметно потеплело."
    "Солнце уже поднялось достаточно высоко, и деревянные стены ближайших построек успели прогреться."
    "По дорожкам то и дело проходили пионеры, занятые своими делами."
    "Проходя мимо медпункта, я заметил Пополу."
    "Она стояла на крыльце, придерживая открытую дверь, и смотрела внутрь помещения."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Немного левее."
    ns_popola "Иначе угол заденешь."
    "Из-за двери послышался голос её сестры."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Я бы с удовольствием, если бы видела, куда иду."
    "Через несколько секунд в дверном проёме показалась Девола с большой картонной коробкой в руках."
    "Коробка была настолько широкой, что практически полностью закрывала ей обзор."
    $ ns_reveal_name('popola')
    ns_popola "Стой."
    ns_popola "Перед тобой ступенька."
    "Девола остановилась."
    $ ns_reveal_name('devola')
    ns_devola "Прекрасно."
    ns_devola "А поставить её куда-нибудь можно?"
    "Попола посмотрела на крыльцо, затем на коробку, пытаясь найти подходящее место."
    "Я подошёл ближе."
    ns_semyon "Давайте подержу дверь."
    "Попола обернулась."
    $ ns_reveal_name('popola')
    ns_popola "О, Семён."
    ns_popola "Доброе утро ещё раз."
    "Я взялся за дверную ручку, освобождая ей проход."
    "Попола тут же подошла к сестре и подхватила коробку с другой стороны."
    $ ns_reveal_name('popola')
    ns_popola "Теперь осторожно."
    ns_popola "На счёт три."
    ns_devola "Я готова."
    ns_popola "Раз."
    ns_popola "Два."
    ns_popola "Три!"
    "Они одновременно приподняли коробку и начали спускаться с крыльца."
    "Я придерживал дверь, наблюдая, чтобы они не задели косяк."
    "Попола первой спустилась на землю, затем помогла сестре поставить коробку возле стены медпункта."
    "Девола выпрямилась и размяла пальцы."
    $ ns_reveal_name('devola')
    ns_devola "Спасибо, Семён."
    ns_devola "А то я уже собиралась осваивать передвижение вслепую."
    ns_semyon "Не за что."
    ns_semyon "Главное, что груз доставлен без происшествий."
    ns_devola "Пока что."
    "Она посмотрела на коробку, затем приподняла крышку."
    ns_devola "Ну, полюбуйся."
    $ ns_reveal_name('devola')
    "Я заглянул внутрь."
    "Полотенца, простыни, несколько сложенных покрывал."
    ns_semyon "Богато живёте."
    ns_devola "Ещё бы."
    ns_devola "Настоящие сокровища."
    "Попола достала верхнюю простыню и осмотрела её край."
    show ns_ed_cg ed1_3 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Разбираем бельё."
    ns_popola "Нужно отделить пригодное от того, которое пора заменить."
    "Девола тем временем вытащила полотенце и развернула его."
    "Посреди ткани обнаружилась довольно большая прореха."
    "Девола просунула в неё палец."
    $ ns_reveal_name('devola')
    ns_devola "Вот, например, прекрасный образец."
    "Она подняла полотенце, демонстрируя находку."
    $ ns_reveal_name('devola')
    ns_devola "Полотенце с дополнительной вентиляцией."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Отложи."
    ns_popola "Его ещё можно использовать для хозяйственных нужд."
    "Девола сложила полотенце и положила поверх коробки."
    "Затем её взгляд остановился на полотенце, перекинутом через моё плечо."
    $ ns_reveal_name('devola')
    ns_devola "А ты куда собрался?"
    ns_semyon "К умывальникам."
    ns_semyon "После прогулки решил руки помыть."
    $ ns_reveal_name('popola')
    ns_popola "Можешь у нас."
    ns_popola "Вода есть."
    ns_semyon "Удобно."
    ns_semyon "Тогда не придётся идти дальше."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    "Попола открыла дверь и пропустила меня внутрь."
    hide ns_ed_frame
    $ ns_background('int_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_medstation_inside_day')
    "В помещении оказалось заметно прохладнее, чем на улице."
    "Первое, что я почувствовал, — запах медикаментов."
    "Йод, чистящие средства, немного хлорки и тот особенный запах, который, казалось, намертво въелся в стены медицинских помещений."
    "Я машинально посмотрел в сторону стола."
    "За ним раньше сидела Виола."
    "Разумеется, теперь её здесь не было."
    "Всё-таки странное чувство."
    "Даже запахи иногда оказываются знакомыми."
    "Помещение выглядело чистым и аккуратным."
    "Светлые стены, расставленные по местам шкафы, рабочий стол."
    "На нём уже лежали несколько стопок сложенного белья, тетрадь и карандаш."
    "Попола указала мне на место, где можно было вымыть руки."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Мыло рядом."
    ns_popola "Только своё полотенце потом не забудь."
    ns_semyon "Хорошо."
    "Я подошёл к раковине и открыл воду."
    "Пока смывал с рук пыль, Попола вернулась к столу."
    "Через открытую дверь донёсся голос Деволы."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Попола, тут ещё одна простыня с пятном."
    ns_devola "Посмотришь?"
    $ ns_reveal_name('popola')
    ns_popola "Сейчас."
    "Я закончил мыть руки, взял своё полотенце и тщательно вытер ладони."
    "Затем повесил его на спинку свободного стула."
    "Попола тем временем подошла к двери и забрала у сестры простыню."
    "Развернув её на свободном краю стола, она внимательно осмотрела пятно."
    $ ns_reveal_name('popola')
    ns_popola "Эту сначала постираем."
    ns_popola "Пока не записывай."
    "Девола вошла следом и заглянула в тетрадь."
    $ ns_reveal_name('devola')
    ns_devola "А эту стопку мы уже считали?"
    "Попола посмотрела на указанное место."
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Если ты не добавляла туда ничего нового."
    "Девола ненадолго замолчала."
    $ ns_reveal_name('devola')
    ns_devola "Возможно, добавляла."
    "Попола прикрыла глаза на пару секунд."
    $ ns_reveal_name('popola')
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    ns_devola "Ну, они же одинаковые!"
    "Я посмотрел на несколько практически неразличимых стопок."
    "На столе лежали полотенца, простыни и покрывала."
    "Некоторые уже были проверены, другие ещё предстояло осмотреть."
    "Между ними лежала раскрытая тетрадь с записями, в которых, судя по всему, уже успели запутаться обе сестры."
    "Кажется, я вовремя зашёл."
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
    "Попола придвинула тетрадь поближе."
    $ ns_reveal_name('popola')
    ns_popola "Мы начали с одного шкафа, потом нашли ещё бельё в другом."
    ns_popola "Теперь нужно объединить записи."
    "Я подошёл к столу и посмотрел на раскрытые страницы."
    "Там были перечислены различные виды белья и указано количество."
    "Судя по всему, каждая из сестёр вела подсчёт отдельно, а теперь им предстояло свести результаты воедино."
    ns_semyon "А если просто записывать каждую стопку отдельно, а потом сложить результаты?"
    "Попола посмотрела сначала на записи, затем на бельё."
    ns_popola "То есть не объединять всё сразу?"
    ns_semyon "Именно."
    ns_semyon "Например, отдельно полотенца, отдельно простыни, отдельно покрывала."
    ns_semyon "Каждую проверенную стопку записываете один раз, а в конце складываете полученные числа."
    "Я указал на несколько стопок возле края стола."
    ns_semyon "Тогда, если найдёте ещё одну, не придётся пересчитывать всё остальное."
    ns_semyon "Просто добавите её количество к общей сумме."
    "Попола некоторое время рассматривала тетрадь."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    "Затем перевернула страницу и провела карандашом несколько вертикальных линий."
    $ ns_reveal_name('popola')
    ns_popola "Можно."
    ns_popola "По крайней мере, не придётся пересчитывать всё заново после каждого пополнения."
    "Она разделила страницу на несколько столбцов."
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
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась и вернулась к белью."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола тем временем подвинула ко мне свободный стул."
    $ ns_reveal_name('popola')
    ns_popola "Если никуда не торопишься, можешь помочь пересчитать простыни."
    "Я посмотрел на часы."
    "До обеда ещё оставалось время."
    ns_semyon "Да мне, собственно, особо некуда."
    "Я сел возле стола и придвинул к себе первую стопку."
    "Попола разложила перед собой тетрадь, приготовила карандаш и указала, с чего начинать."
    ns_popola "Давай сначала простыни."
    ns_popola "Я буду записывать, а ты называй количество."
    ns_semyon "Хорошо."
    "Я взял верхнюю простыню, развернул её и проверил состояние ткани."
    "Ничего подозрительного не обнаружилось."
    "Отложил её в сторону и перешёл к следующей."
    "Работа оказалась несложной, хотя и требовала внимания."
    "Нужно было не просто пересчитать вещи, но и убедиться, что среди пригодного белья не оказалось того, которое следовало заменить или отправить в стирку."
    "Попола внимательно следила за моей работой и вносила результаты в соответствующие столбцы."
    "Девола тем временем занималась полотенцами."
    "Время от времени она поднимала очередную стопку и называла количество."
    "Попола записывала."
    "Потом мы переходили к следующей."
    "Через некоторое время дело дошло до покрывал."
    "Я взял первую стопку и начал пересчитывать."
    ns_semyon "Семь."
    "Попола посмотрела на оставшуюся часть."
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
    "На её лице появилась лёгкая улыбка."
    $ ns_reveal_name('popola')
    ns_popola "Тогда ты мог бы предупредить заранее."
    ns_semyon "Но тогда проверка потеряла бы смысл."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола тихо рассмеялась и вернулась к записям."
    "Мы продолжили работу."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Когда с покрывалами было покончено, Попола повернула тетрадь ко мне."
    $ ns_reveal_name('popola')
    ns_popola "Посмотри, пожалуйста."
    ns_popola "Ничего не пропустили?"
    "Я ещё раз сверил названия стопок с записями."
    "Количество полотенец, простыней и покрывал совпадало с тем, что мы насчитали."
    ns_semyon "Вроде всё."
    "Она проверила последнюю строчку и закрыла тетрадь."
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
    # Музыкальный акцент: Совместная работа завершена; оставить передышку и разговор без бесконечной темы.
    stop music fadeout 2.0
    "Я откинулся на спинку стула."
    "Пожалуй, впервые в этом лагере общественно полезная деятельность началась без прямого указания вожатой."
    "И ведь никто даже не заставлял."
    "Просто увидел, что у людей возникла небольшая проблема, предложил решение и в итоге оказался за столом с тетрадью и кучей белья."
    "Впрочем, результат получился вполне неплохим."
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
    "Я посмотрел на стол."
    "Действительно, свободного места почти не осталось."
    "Несколько стопок лежали рядом с раскрытой тетрадью, а некоторые вещи уже успели перемешаться."
    ns_semyon "Давайте уже проверенное уберём обратно в шкаф."
    ns_semyon "Тогда хотя бы путать его с остальным не будете."
    "Попола немного подумала."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    ns_popola "Только сначала сверим, что именно уже записано."
    "Она повернула к нам раскрытую тетрадь и показала соответствующие строки."
    "Мы с Деволой наклонились над столом."
    "Попола провела пальцем по записям, проверяя, какие стопки уже были учтены."
    ns_popola "Вот эти покрывала проверены."
    ns_popola "Полотенца тоже."
    ns_popola "Простыни пока оставим отдельно."
    ns_semyon "Понял."
    "Пока Попола сверяла записи, мы с Деволой начали убирать подтверждённые стопки."
    "Я взял несколько покрывал и подошёл к шкафу."
    ns_semyon "Куда эти?"
    play sound "sound/sfx/open_cupboard.ogg" noloop volume 0.28090534
    "Девола открыла дверцу."
    $ ns_reveal_name('devola')
    ns_devola "На верхнюю полку."
    "Я поднял покрывала повыше, но край одного из них зацепился за соседнюю стопку."
    "Та опасно накренилась."
    $ ns_reveal_name('devola')
    ns_devola "Погоди."
    ns_devola "Сейчас всё свалится."
    "Я немного опустил покрывала, пока она придерживала лежавшее в шкафу бельё и поправляла стопку."
    $ ns_reveal_name('devola')
    ns_devola "Вот теперь давай."
    "Я осторожно уложил покрывала на освободившееся место."
    "Затем отпустил их, убедившись, что они не собираются выскользнуть обратно."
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
    "Я принял бельё и вернулся к шкафу."
    "Мы продолжили работу."
    "Попола называла уже проверенные позиции, а мы переносили их на освободившиеся полки."
    "Постепенно стол становился свободнее."
    "В какой-то момент Девола развернула очередную простыню и приложила её к себе."
    $ ns_reveal_name('devola')
    ns_devola "Семён, как думаешь, из этого получится приличное платье?"
    "Я посмотрел на простыню, затем на девушку."
    ns_semyon "Если добавить пояс, можно изображать древнегреческую богиню."
    "Девола перекинула край простыни через плечо."
    $ ns_reveal_name('devola')
    ns_devola "Вот так?"
    ns_semyon "Почти."
    ns_semyon "Только выражение лица должно быть более величественным."
    "Она выпрямилась и демонстративно подняла подбородок."
    "На несколько секунд Девола действительно приняла настолько торжественный вид, что я едва удержался от смеха."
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
    "Я взялся за ткань."
    "Мы сложили простыню вдвоём, стараясь совместить края, после чего убрали её в шкаф."
    play sound "sound/sfx/close_cabinet.ogg" noloop volume 0.27514396
    "Девола закрыла дверцу."
    "Через несколько минут стол почти полностью освободился."
    "Попола пересчитала оставшиеся вещи и внесла последние записи."
    "Девола тем временем убрала последнюю стопку на полку."
    $ ns_reveal_name('devola')
    ns_devola "Всё?"
    $ ns_reveal_name('popola')
    ns_popola "Всё."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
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
    "Я посмотрел на почти пустой стол."
    "По крайней мере, теперь можно было спокойно положить на него тетрадь, не опасаясь, что она окажется погребена под очередной стопкой полотенец."
    "Попола убрала записи и посмотрела на шкаф."
    "Пожалуй, на сегодня с этой частью работы было закончено."
    "Общая сцена"
    jump ns_ed_1_01840
label ns_ed_1_01840:
    pass
    "Попола убрала тетрадь в ящик стола и посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Теперь осталось отнести старое бельё в хозяйственное помещение."
    "Девола кивнула в сторону коробки, оставленной на крыльце."
    $ ns_reveal_name('devola')
    ns_devola "После обеда?"
    $ ns_reveal_name('popola')
    ns_popola "После обеда."
    "Девола довольно потянулась."
    $ ns_reveal_name('devola')
    ns_devola "Наконец-то."
    "Я поднялся со стула и забрал своё полотенце."
    "Пожалуй, пора было возвращаться к первоначальному плану."
    "Я пришёл сюда помыть руки, а в итоге успел поучаствовать в разборе медицинского имущества."
    "Впрочем, жаловаться было не на что."
    "Попола убрала оставшиеся записи, а Девола ещё раз проверила, всё ли бельё оказалось на своих местах."
    play sound "sound/sfx/knock_door7_polite.ogg" noloop volume 0.65000000
    "Я уже собирался попрощаться, когда в дверь постучали."
    "Попола повернула голову."
    $ ns_reveal_name('popola')
    ns_popola "Войдите."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    "Дверь приоткрылась."
    "Внутрь заглянула знакомая беловолосая девушка."
    "Это была 6O."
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
    "6O немного заглянула в помещение, словно проверяя, не помешала ли она чему-нибудь."
    $ ns_reveal_name('sixo')
    ns_sixo "Ничего страшного!"
    ns_sixo "Я хотела спросить, у вас случайно нет старого полотенца, которое вам больше не нужно?"
    "Девола посмотрела на неё, затем кивнула в сторону двери."
    "После этого перевела взгляд на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Попола, наши сокровища уже пользуются спросом."
    "Попола вышла на крыльцо."
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я услышал, как она немного передвинула что-то снаружи, после чего вернулась с полотенцем, на котором была заметная прореха."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Тем самым, которое Девола отложила раньше."
    $ ns_reveal_name('popola')
    ns_popola "Такое подойдёт?"
    "6O взяла его и развернула."
    "Она внимательно осмотрела ткань."
    $ ns_reveal_name('sixo')
    ns_sixo "Да, отлично!"
    ns_sixo "Мне нужно постелить что-нибудь под цветочные горшки, пока я их пересаживаю."
    ns_sixo "А то потом весь стол в земле."
    "Она аккуратно сложила полотенце."
    "Судя по всему, находка её вполне устроила."
    "Только после этого девушка обратила внимание на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён!"
    ns_sixo "А ты чего здесь?"
    ns_semyon "Руки пришёл помыть."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_teasing_sly_smile',):
        show ns_ed_devola pioneer_teasing_sly_smile as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола усмехнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "И совершенно случайно помог нам с бельём."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_idle_surprised',):
        show ns_ed_sixo pioneer_idle_surprised as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O удивлённо посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда?"
    ns_semyon "Сам не заметил, как это произошло."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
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
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил её взглядом."
    "Девола тоже посмотрела в сторону двери, после чего облокотилась рукой о край стола."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот ведь человек."
    ns_devola "Целый день с землёй возится и всё равно довольная."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ей нравится этим заниматься."
    $ ns_reveal_name('devola')
    ns_devola "Да я не жалуюсь."
    ns_devola "Мне её цветы тоже нравятся."
    "Я посмотрел на сестёр."
    "Судя по всему, у них самих тоже были какие-то занятия помимо работы в медпункте."
    ns_semyon "А вы сами чем занимаетесь, когда не работаете?"
    "Девола опёрлась рукой о стол."
    $ ns_reveal_name('devola')
    ns_devola "Иногда играем."
    ns_semyon "Во что?"
    "Она удивлённо посмотрела на меня, а затем рассмеялась."
    $ ns_reveal_name('devola')
    ns_devola "Не во что, а на чём."
    ns_devola "На гитаре."
    ns_semyon "А-а."
    ns_semyon "Понятно."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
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
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола улыбнулась."
    "Я перекинул полотенце через плечо."
    ns_semyon "Ладно, не буду больше отвлекать."
    ns_semyon "Спасибо, что пустили умыться."
    $ ns_reveal_name('popola')
    ns_popola "Обращайся."
    "Девола подняла руку, прощаясь со мной."
    $ ns_reveal_name('devola')
    ns_devola "До встречи, Семён!"
    ns_semyon "До встречи."
    "Я направился к двери и вышел на крыльцо."
    "Солнце всё так же освещало дорожку, а от нагретой земли поднималось лёгкое тепло."
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я посмотрел на полотенце, лежавшее у меня на плече."
    "Пошёл мыть руки, разобрал половину медицинского имущества и получил приглашение на концерт."
    "Продуктивное утро."
    jump ns_ed_1_01919
