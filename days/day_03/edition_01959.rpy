# -*- coding: utf-8 -*-
label ns_ed_3_01959:
    pass
    $ save_name = "D3-03E — Первый или второй том"
    $ ns_d1_scene_name = "D3-03E — Первый или второй том"
    $ ns_v611_scene = "D3-03E"
    # Музыкальный акцент: Выбор книг с 21O.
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
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я решил заглянуть в библиотеку."
    "Утром 21O говорила, что собирается подобрать книги для вечерних чтений."
    "Мне стало интересно, на чём в итоге она остановилась."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    "Поднявшись на крыльцо, я открыл дверь."
    "После нагретой солнцем улицы в библиотеке было приятно прохладно."
    "В воздухе пахло старой бумагой, а в солнечных лучах, падавших на пол возле окна, медленно кружились пылинки."
    hide ns_ed_frame
    $ ns_background('int_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_library_day')
    "На большом столе лежали две стопки книг."
    "Перед каждой находился небольшой листок с надписью."
    "«Для чтений»."
    "«На полку»."
    "Сама 21O стояла возле шкафа, сверяя номера на книжных корешках с записями в журнале."
    ns_semyon "Добрый день."
    "Девушка повернулась на мой голос."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Здравствуй, Семён."
    ns_twentyone "За новой книгой пришёл?"
    ns_semyon "Нет, со старой бы сначала разобраться."
    ns_semyon "Решил посмотреть, что ты на вечер приготовила."
    "Она закрыла журнал и подошла к столу."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Пока не закончила."
    ns_twentyone "Некоторые книги принесли только сегодня утром."
    "Я посмотрел на стопку с надписью «Для чтений»."
    ns_semyon "И всё это сегодня читать будут?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Нет, конечно."
    ns_twentyone "Из некоторых выберем отдельные произведения, остальные оставим для тех, кто захочет почитать самостоятельно."
    ns_semyon "А то я уже начал подозревать, что отбой сегодня отменяется."
    "Девушка улыбнулась."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    "Я собирался посмотреть, какие книги лежат сверху, когда за моей спиной открылась дверь."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_sixo pioneer_idle_neutral as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "21O!"
    ns_sixo "Я справочник принесла!"
    "Обернувшись, я увидел 6O с книгой в руках."
    "Девушка подошла к столу и протянула её библиотекарю."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо!"
    ns_sixo "Очень пригодился."
    "21O приняла справочник и открыла его на последней странице."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Нашла то, что искала?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ага!"
    ns_sixo "Даже больше."
    ns_sixo "Теперь хочу попробовать кое-что с цветами сделать."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Если снова понадобится, можешь взять."
    "Она достала читательский формуляр, отметила возвращение книги и положила справочник поверх стопки с надписью «На полку»."
    "6O только теперь обратила внимание на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "Ой, Семён!"
    ns_sixo "Привет!"
    ns_semyon "Привет."
    ns_semyon "Ты теперь окончательно специалист по растениям?"
    "Девушка засмеялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Нет ещё!"
    ns_sixo "Там столько всего написано!"
    "Она посмотрела на книжные шкафы."
    $ ns_reveal_name('sixo')
    ns_sixo "Надо будет потом ещё что-нибудь почитать."
    "21O указала на один из шкафов."
    $ ns_reveal_name('twentyone')
    ns_twentyone "В следующий раз покажу тебе другой справочник."
    ns_twentyone "Там больше внимания уделено именно садовым растениям."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо!"
    ns_sixo "Тогда загляну завтра."
    "Она попрощалась с нами и направилась к выходу."
    hide ns_d1_sixo
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Когда дверь за ней закрылась, я снова посмотрел на книги."
    ns_semyon "Кажется, у тебя постоянные читатели появляются."
    "21O взяла журнал."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Это одна из причин, по которым существует библиотека."
    ns_semyon "А я думал, чтобы здесь можно было спрятаться от жары."
    "Она чуть приподняла бровь."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Одно другому не мешает."
    ns_twentyone "Пока ты не засыпаешь над раскрытой книгой."
    "Я усмехнулся."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Впрочем, возможность поспать в прохладной библиотеке звучала весьма заманчиво."
    "Среди книг, приготовленных для вечерних чтений, я заметил знакомый потёртый угол обложки."
    "Подойдя ближе, наклонился над столом."
    ns_semyon "Слушай, это не та книга, которую мы вчера подклеивали?"
    "21O посмотрела туда, куда я указывал."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Она самая."
    "Я протянул руку, но прежде чем взять книгу, остановился."
    ns_semyon "Уже можно открывать?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Клей высох."
    ns_twentyone "Только не раскрывай её до упора."
    "Я осторожно снял книгу со стопки и положил перед собой."
    "Приоткрыв обложку, посмотрел на место, которое мы вчера подклеивали."
    "Бумага прилегала ровно, а прежняя щель между переплётом и книжным блоком практически исчезла."
    "Придержав обложку одной рукой, я осторожно перелистнул несколько страниц."
    "Ничего не отклеилось."
    ns_semyon "Надо же."
    ns_semyon "Держится."
    "21O подошла ближе."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Если обращаться аккуратно, ещё долго прослужит."
    ns_semyon "А ведь приятно."
    ns_semyon "Вчера держал её, пока ты подклеивала, а сегодня уже можно читать."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Именно для этого мы её и ремонтировали."
    "Она протянула руку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Дай, пожалуйста."
    "Я закрыл книгу и передал ей."
    "21O осмотрела подклеенный участок, после чего вернула книгу на стол."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Первый том."
    ns_twentyone "Его я как раз хотела взять сегодня на чтения."
    "Она подошла к шкафу и достала оттуда ещё одну книгу в похожей обложке."
    "Положила рядом с первой."
    "На корешках отличались только обозначения томов."
    "Я взял второй, сравнил его с первым и положил обе книги перед собой."
    ns_semyon "А второй чем отличается?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Другие рассказы."
    ns_twentyone "Я пока не решила, какой из них лучше взять."
    "Она открыла первый том на оглавлении."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Здесь больше коротких произведений."
    ns_twentyone "Некоторые можно прочитать целиком за несколько минут."
    "Затем раскрыла второй."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А здесь рассказы длиннее."
    ns_twentyone "Зато есть несколько весьма интересных."
    "Я придвинул к себе стул."
    ns_semyon "Давай посмотрим."
    "Мы устроились за столом."
    "21O выбрала один из рассказов в первом томе и показала мне начальную страницу."
    "Я прочитал несколько абзацев, затем осторожно пролистал книгу до конца произведения."
    "Рассказ занимал всего несколько страниц."
    ns_semyon "Этот вполне можно успеть прочитать целиком."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "И слушателям не придётся потом искать продолжение."
    "Она открыла второй том."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А вот этот мне нравится больше."
    "Я наклонился над страницей."
    "Рассказ был о человеке, который каждое утро встречал на одной и той же улице незнакомца, но ни разу не решился с ним заговорить."
    "Повествование начиналось неспешно, с описания нескольких таких встреч."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    "Я перелистнул страницу."
    "Потом ещё одну."
    "Незнакомец по-прежнему оставался незнакомцем."
    ns_semyon "Здесь он вообще когда-нибудь с ним заговорит?"
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O усмехнулась."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Заговорит."
    ns_semyon "А скоро?"
    "Она нашла нужную страницу и показала на начало абзаца."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Примерно здесь."
    "Я посмотрел на количество уже перелистнутых страниц."
    ns_semyon "М-да."
    ns_semyon "Если начнём читать вечером, к отбою они, возможно, даже познакомятся."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O негромко рассмеялась."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Не настолько всё плохо."
    "Она нашла начало следующего произведения, позволяя мне оценить объём предыдущего."
    "Действительно, рассказ оказался довольно длинным."
    ns_semyon "Тогда для выступления первый том удобнее."
    ns_semyon "А второй можно взять, чтобы люди сами полистали."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Думаю, так и поступим."
    ns_twentyone "Первый оставим среди произведений для чтения вслух, второй — среди книг для самостоятельного знакомства."
    "Она закрыла отремонтированный том и положила его на стопку «Для чтений»."
    "Второй оставила рядом."
    "Я обратил внимание на небольшой бумажный уголок, выступавший между его страницами."
    ns_semyon "А это закладка?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Я отметила место, которое мне особенно понравилось."
    "Девушка провела пальцем по краю обложки."
    "Мне стало любопытно, чем именно её заинтересовал этот рассказ."
    "Впрочем, на столе ещё оставалось несколько книг, которые предстояло разобрать."
label ns_ed_3_02080:
    pass
    menu:
        "На отмеченной странице":
            jump ns_ed_3_02083
        "Чтобы хватило всем":
            jump ns_ed_3_02152
    jump ns_ed_3_02083
