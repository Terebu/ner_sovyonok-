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
    # DOCX служебная ремарка, абзац 12089: Локация: библиотека, день — int_library_day / Музыка: тихая спокойная тема библиотеки — quiet_library / Звук: скрип открывающейся двери, лёгкий шелест бумажных страниц
    # DOCX 3.0: абзац 12090
    "Я решил заглянуть в библиотеку."
    # DOCX 3.0: абзац 12091
    "Утром 21O говорила, что будет подбирать книги для вечерних чтений, и мне стало любопытно, на чём она в итоге остановилась."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 12092
    "Поднявшись на крыльцо, я толкнул дверь и вошёл внутрь."
    $ ns_background('int_library_day', transition=Dissolve(.75)); ns_play_ambience('ambience_library_day')  # DOCX 3.0: абзац 12093
    "После раскалённой солнцем улицы здесь сразу обдало приятной прохладой."
    # DOCX 3.0: абзац 12094
    "В воздухе висел сухой, уютный запах старой бумаги, а в косых солнечных лучах у окна медленно плавали пылинки."
    # Entry cue moved before first interior description: hide ns_ed_frame
    # Entry cue moved before first interior description: $ ns_background('int_library_day', transition=Dissolve(.75))
    # Entry cue moved before first interior description: window auto
    # Entry cue moved before first interior description: $ ns_play_ambience('ambience_library_day')
    # DOCX 3.0: абзац 12095
    "На большом читательском столе высились две аккуратные стопки книг."
    # DOCX 3.0: абзац 12096
    "Перед каждой лежала табличка с ровной подписью."
    # DOCX 3.0: абзац 12097
    "«Для чтений»."
    # DOCX 3.0: абзац 12098
    "«На полку»."
    # DOCX 3.0: абзац 12099
    "Сама 21O стояла у дальнего стеллажа, сверяя шифры на корешках с записями в толстом журнале."
    # DOCX служебная ремарка, абзац 12100: Спрайт: 21O — пионерская форма, без повязки, спокойный деловой вид
    # DOCX 3.0: абзац 12101
    ns_semyon "Добрый день."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12103
    ns_twentyone "Здравствуй, Семён."
    # DOCX 3.0: абзац 12103
    ns_twentyone "Пришёл за новой книгой?"
    # DOCX 3.0: абзац 12104
    ns_semyon "Нет, со старой бы сначала справиться."
    # DOCX 3.0: абзац 12104
    ns_semyon "Решил зайти посмотреть, что ты на вечер отобрала."
    # DOCX 3.0: абзац 12105
    "Она захлопнула журнал и подошла к столу."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12106
    ns_twentyone "Работа ещё не закончена."
    # DOCX 3.0: абзац 12106
    ns_twentyone "Часть книг ребята принесли только сегодня утром."
    # DOCX 3.0: абзац 12108
    ns_semyon "И это всё собираются прочитать за один вечер?"
    # DOCX 3.0: абзац 12109
    ns_twentyone "Разумеется, нет."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12109
    ns_twentyone "Из части сборников возьмём короткие тексты для сцены, а остальные разложим на столе для тех, кто захочет полистать сам."
    # DOCX 3.0: абзац 12110
    ns_semyon "А то я уже заподозрил, что отбой сегодня официально отменят."
    # DOCX 3.0: абзац 12111
    "Она коротко улыбнулась."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 12112
    "Я уже протянул руку, чтобы глянуть верхнюю обложку, когда за спиной хлопнула входная дверь."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_sixo pioneer_idle_neutral as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX служебная ремарка, абзац 12113: Звук: звонкий хлопок двери / Спрайт: 6O — вбегает с книгой в руках, весёлая улыбка
    # DOCX 3.0: абзац 12114
    ns_sixo "21O!"
    # DOCX 3.0: абзац 12114
    ns_sixo "Я справочник принесла!"
    # DOCX 3.0: абзац 12116
    "Она подбежала к столу и протянула том библиотекарю."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12117
    ns_sixo "Спасибо огромное!"
    # DOCX 3.0: абзац 12117
    ns_sixo "Очень выручил!"
    # DOCX 3.0: абзац 12118
    "21O приняла книгу и привычно раскрыла её на последней странице."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12119
    ns_twentyone "Нашла всё, что искала?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12120
    ns_sixo "Ага!"
    # DOCX 3.0: абзац 12120
    ns_sixo "Даже больше!"
    # DOCX 3.0: абзац 12120
    ns_sixo "Теперь хочу кое-что новое с клумбами попробовать."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12121
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 12121
    ns_twentyone "Понадобится снова — приходи, возьмёшь."
    # DOCX 3.0: абзац 12122
    "Она достала формуляр, аккуратно отметила возврат и положила справочник сверху на стопку «На полку»."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12124
    ns_sixo "Ой, Семён!"
    # DOCX 3.0: абзац 12124
    ns_sixo "Привет!"
    # DOCX 3.0: абзац 12125
    ns_semyon "Привет."
    # DOCX 3.0: абзац 12125
    ns_semyon "Ты теперь окончательно главный агроном лагеря?"
    # DOCX 3.0: абзац 12126
    "Она рассмеялась."
    # DOCX 3.0: абзац 12127
    ns_sixo "Куда там!"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12127
    ns_sixo "В этой книге ещё столько всего интересного!"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12129
    ns_sixo "Надо будет потом ещё что-нибудь взять почитать."
    # DOCX 3.0: абзац 12130
    "21O указала на средний шкаф."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12131
    ns_twentyone "В следующий раз подберу тебе другой справочник."
    # DOCX 3.0: абзац 12131
    ns_twentyone "Там подробнее разобраны именно садовые растения."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 12132
    ns_sixo "Спасибо!"
    # DOCX 3.0: абзац 12132
    ns_sixo "Тогда забегу завтра!"
    # DOCX 3.0: абзац 12133
    "Она махнула нам рукой и выпорхнула обратно на улицу."
    hide ns_d1_sixo
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 12134: Спрайт: 6O уходит
    # DOCX 3.0: абзац 12136
    ns_semyon "Гляди, у тебя прямо постоянные клиенты появляются."
    # DOCX 3.0: абзац 12137
    "21O взяла свой журнал."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12138
    ns_twentyone "Собственно, ради этого библиотека и работает."
    # DOCX 3.0: абзац 12139
    ns_semyon "А я-то думал — чтобы летом было где от жары прятаться."
    # DOCX 3.0: абзац 12140
    "Она поправила лежавшую перед ней книгу."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12141
    ns_twentyone "Одно другому не мешает."
    # DOCX 3.0: абзац 12141
    ns_twentyone "До тех пор, пока читатель не начинает спать лицом в раскрытой книге."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12143
    "Хотя, если честно, идея вздремнуть в прохладной тихой библиотеке звучала чертовски заманчиво."
    # DOCX служебная ремарка, абзац 12144: IF во второй день Семён помогал 21O подклеить книгу
    # DOCX 3.0: абзац 12145
    if (ns_edition_route == 4):
        "Среди томов в стопке для чтений мне сразу бросился в глаза знакомый потёртый уголок обложки."
    if (ns_edition_route == 4):
        pass
    # DOCX 3.0: абзац 12147
    if (ns_edition_route == 4):
        ns_semyon "Погоди, это же книга, которую мы вчера клеили?"
    if (ns_edition_route == 4):
        pass
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12149
    if (ns_edition_route == 4):
        ns_twentyone "Она самая."
    # DOCX служебная ремарка, абзац 12150: ELSE
    # DOCX 3.0: абзац 12151
    if not (ns_edition_route == 4):
        "С верхней книги в стопке свешивалась узкая бумажная полоска."
    # DOCX 3.0: абзац 12152
    if not (ns_edition_route == 4):
        "Я потянулся к ней, приняв за закладку."
    # DOCX 3.0: абзац 12153
    if not (ns_edition_route == 4):
        ns_twentyone "Осторожнее."
    # DOCX 3.0: абзац 12153
    if not (ns_edition_route == 4):
        ns_twentyone "Я вчера подклеивала там переплёт."
    # DOCX 3.0: абзац 12154
    if not (ns_edition_route == 4):
        "Я мгновенно отдёрнул пальцы — полоска и правда уходила под самый корешок."
    # DOCX служебная ремарка, абзац 12155: END
    # DOCX 3.0: абзац 12157
    ns_semyon "Её уже можно открывать?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12158
    ns_twentyone "Да, клей полностью просох."
    # DOCX 3.0: абзац 12158
    ns_twentyone "Только не выворачивай обложку до упора."
    # DOCX 3.0: абзац 12159
    "Я осторожно снял книгу со стопки и положил на стол перед собой."
    # DOCX 3.0: абзац 12160
    "Приподнял крышку ровно настолько, чтобы глянуть на вклеенную полоску у корешка."
    # DOCX 3.0: абзац 12161
    "Бумага легла идеально ровно, а вчерашняя щель между переплётом и блоком исчезла без следа."
    # DOCX 3.0: абзац 12162
    "Придерживая обложку одной ладонью, я бережно перелистнул пару страниц."
    # DOCX 3.0: абзац 12164
    ns_semyon "Надо же."
    # DOCX 3.0: абзац 12164
    ns_semyon "Сидит как родная."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12166
    ns_twentyone "Если обращаться без спешки, прослужит ещё много лет."
    # DOCX служебная ремарка, абзац 12167: IF во второй день Семён помогал 21O подклеить книгу
    # DOCX 3.0: абзац 12168
    if (ns_edition_route == 4):
        ns_semyon "А ведь неплохо вышло."
    # DOCX 3.0: абзац 12168
    if (ns_edition_route == 4):
        ns_semyon "Вчера еле эту штуку удержал, пока ты клеила."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12169
    if (ns_edition_route == 4):
        ns_twentyone "Вот видишь."
        # DOCX 3.0: абзац 12169
        ns_twentyone "И хватило одной минуты терпения."
    # DOCX служебная ремарка, абзац 12170: ELSE
    # DOCX 3.0: абзац 12171
    if not (ns_edition_route == 4):
        ns_semyon "Я ведь чуть за полоску не дёрнул."
    # DOCX 3.0: абзац 12172
    if not (ns_edition_route == 4):
        ns_twentyone "Заметила."
    # DOCX 3.0: абзац 12172
    if not (ns_edition_route == 4):
        ns_twentyone "Я предпочитаю не повторять тот опыт."
    # DOCX служебная ремарка, абзац 12173: END
    # DOCX 3.0: абзац 12174
    "Она протянула руку."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12175
    ns_twentyone "Передай, пожалуйста."
    # DOCX 3.0: абзац 12176
    "Я аккуратно закрыл книгу и отдал ей."
    # DOCX 3.0: абзац 12177
    "21O проверила место склейки и положила том на стол."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12178
    ns_twentyone "Это первый том."
    # DOCX 3.0: абзац 12178
    ns_twentyone "Его я как раз планировала взять на вечерние чтения."
    # DOCX 3.0: абзац 12179
    "Она подошла к стеллажу, сняла с полки точно такую же книгу и положила рядом."
    # DOCX 3.0: абзац 12180
    "На корешках отличались только цифры томов."
    # DOCX 3.0: абзац 12181
    "Я сравнил оба тома на столе."
    # DOCX 3.0: абзац 12182
    ns_semyon "А во втором что?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12183
    ns_twentyone "Другая подборка рассказов."
    # DOCX 3.0: абзац 12183
    ns_twentyone "Я пока сомневаюсь, какой из двух томов лучше вынести на сцену."
    # DOCX 3.0: абзац 12184
    "Она раскрыла первый том на оглавлении."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12185
    ns_twentyone "Здесь больше совсем коротких вещей."
    # DOCX 3.0: абзац 12185
    ns_twentyone "Многие можно прочитать от начала до конца за пять–семь минут."
    # DOCX 3.0: абзац 12186
    "Затем раскрыла второй."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12187
    ns_twentyone "А здесь рассказы длиннее."
    # DOCX 3.0: абзац 12187
    ns_twentyone "Но зато среди них есть несколько действительно сильных."
    # DOCX 3.0: абзац 12188
    "Я придвинул к столу стул."
    # DOCX 3.0: абзац 12189
    ns_semyon "Давай глянем вместе."
    # DOCX 3.0: абзац 12190
    "Мы сели рядом."
    # DOCX 3.0: абзац 12191
    "21O показала первый рассказ."
    # DOCX 3.0: абзац 12192
    "Я пробежал глазами пару абзацев и бережно пролистал до финала — весь текст занимал буквально несколько страниц."
    # DOCX 3.0: абзац 12193
    ns_semyon "Этот точно успеют прочитать целиком."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12194
    ns_twentyone "Да."
    # DOCX 3.0: абзац 12194
    ns_twentyone "И слушателям не придётся расходиться на самом интересном месте."
    # DOCX 3.0: абзац 12195
    "Она придвинула второй том."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12196
    ns_twentyone "А вот этот рассказ мне нравится гораздо больше."
    # DOCX 3.0: абзац 12198
    "Речь шла о человеке, который каждое утро на одной и той же улице встречал одного и того же незнакомца, но никак не решался с ним заговорить."
    # DOCX 3.0: абзац 12199
    "Текст разворачивался неторопливо — автор подробно описывал одну утреннюю встречу за другой."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 12200
    "Я перевернул страницу."
    # DOCX 3.0: абзац 12201
    "Потом ещё одну."
    # DOCX 3.0: абзац 12202
    "Незнакомец по-прежнему оставался незнакомцем."
    # DOCX 3.0: абзац 12203
    ns_semyon "Они тут вообще когда-нибудь заговорят?"
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12204
    "21O сдержанно усмехнулась."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12205
    ns_twentyone "Заговорят."
    # DOCX 3.0: абзац 12206
    ns_semyon "И скоро?"
    # DOCX 3.0: абзац 12207
    "Она пролистала приличную пачку листов и ткнула пальцем в начало абзаца."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12208
    ns_twentyone "Вот примерно здесь."
    # DOCX 3.0: абзац 12210
    ns_semyon "Да уж."
    # DOCX 3.0: абзац 12210
    ns_semyon "Если начать читать его после ужина, к отбою они, глядишь, успеют поздороваться."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 12211: Спрайт: 21O — тихий смех
    # DOCX 3.0: абзац 12212
    "21O негромко рассмеялась."
    show ns_ed_twentyone pioneer_idle_subtle_smile as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12213
    ns_twentyone "Не преувеличивай, не настолько он длинный."
    # DOCX 3.0: абзац 12214
    "Она нашла начало следующего рассказа, показывая общий объём."
    # DOCX 3.0: абзац 12216
    ns_semyon "Тогда на сцену лучше брать первый том."
    # DOCX 3.0: абзац 12216
    ns_semyon "А второй просто выложим на стол — кто заинтересуется, сам возьмёт и почитает."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12217
    ns_twentyone "Согласна, так логичнее всего."
    # DOCX 3.0: абзац 12217
    ns_twentyone "Первый оставляем в программе чтений вслух, второй — для свободного просмотра."
    # DOCX 3.0: абзац 12218
    "Она закрыла подклеенный том и вернула его на стопку «Для чтений»."
    # DOCX 3.0: абзац 12220
    "Я заметил аккуратный бумажный уголок, выглядывавший между его страницами."
    # DOCX 3.0: абзац 12221
    ns_semyon "У тебя там закладка?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12222
    ns_twentyone "Да."
    # DOCX 3.0: абзац 12222
    ns_twentyone "Отметила сцену, которая мне особенно запомнилась."
    # DOCX 3.0: абзац 12224
    "Интересно, что она там отметила."
    # DOCX 3.0: абзац 12225
    "С другой стороны, на столе ещё дожидались своей очереди несколько неразобранных сборников."
label ns_ed_3_02080:
    pass
    menu:
        "На отмеченной странице":
            jump ns_ed_3_02083
        "Чтобы хватило всем":
            jump ns_ed_3_02152
    jump ns_ed_3_02083
