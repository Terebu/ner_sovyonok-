# -*- coding: utf-8 -*-
label ns_ed_3_01124:
    pass
    $ save_name = "D3-03B-1 — С самого начала"
    $ ns_d1_scene_name = "D3-03B-1 — С самого начала"
    $ ns_v611_scene = "D3-03B-1"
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
    $ ns_edition_flags['day3_nines_reading'] = 0
    # DOCX служебная ремарка, абзац 11082: CHOICE / OPTION «С самого начала» / OPTION «Последняя страница отрывка» / END
    # DOCX служебная ремарка, абзац 11083: Вариант 1. С самого начала
    # DOCX 3.0: абзац 11084
    ns_semyon "Сейчас подойду."
    # DOCX 3.0: абзац 11084
    ns_semyon "Только пристрою кому-нибудь эти стулья."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11085
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 11085
    ns_nines "Я пока поднимусь и подготовлюсь."
    # DOCX 3.0: абзац 11086
    "Девятка зашагал к ступенькам, а я подошёл к пионеру у боковой стены."
    # DOCX 3.0: абзац 11087
    ns_semyon "Слушай, ты уже освободился?"
    # DOCX 3.0: абзац 11089
    ns_pioneer "Ага."
    # DOCX 3.0: абзац 11089
    ns_pioneer "А что?"
    # DOCX 3.0: абзац 11090
    "Я показал на два оставшихся стула."
    # DOCX 3.0: абзац 11091
    ns_semyon "Не выручишь?"
    # DOCX 3.0: абзац 11091
    ns_semyon "Надо донести их до дальнего ряда, там специально место оставили."
    # DOCX 3.0: абзац 11091
    ns_semyon "Хочу успеть послушать, как 9S будет читать."
    # DOCX 3.0: абзац 11093
    ns_pioneer "Да без проблем, мне всё равно в ту сторону."
    # DOCX 3.0: абзац 11094
    "Он подошёл и легко подхватил первый стул за спинку."
    # DOCX 3.0: абзац 11095
    "Я указал ему свободный участок у крайней скамейки."
    # DOCX 3.0: абзац 11096
    ns_semyon "Только поставь так, чтобы проход сбоку остался свободным."
    # DOCX 3.0: абзац 11097
    ns_pioneer "Понял, сделаю."
    # DOCX 3.0: абзац 11098
    "Я прошёл с ним до зрительских рядов."
    # DOCX 3.0: абзац 11099
    "Парень поставил стул ровно туда, куда я показал, и даже сам немного сдвинул его от края скамейки для удобства."
    # DOCX 3.0: абзац 11100
    ns_semyon "Во, идеально."
    # DOCX 3.0: абзац 11100
    ns_semyon "Спасибо большое."
    # DOCX 3.0: абзац 11101
    ns_pioneer "Не за что."
    # DOCX 3.0: абзац 11101
    ns_pioneer "Сейчас второй принесу."
    # DOCX 3.0: абзац 11102
    "Он пошёл обратно к стене, а я выбрал себе свободное место среди слушателей."
    # DOCX 3.0: абзац 11103
    "Пока я устраивался на скамейке, парень уже успел принести второй стул и ровно поставил его рядом с первым."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 11106
    "На сцену поднялся Девятка."
    # DOCX служебная ремарка, абзац 11107: Спрайт: 9S на сцене — у микрофона, держит раскрытую книгу
    # DOCX 3.0: абзац 11108
    "Он встал возле микрофона, положил раскрытую книгу на невысокий столик и обвёл взглядом немногочисленную публику."
    # DOCX 3.0: абзац 11109
    "Заметив меня на скамейке, он заметно приободрился и улыбнулся."
    # DOCX 3.0: абзац 11110
    "Я коротко махнул ему рукой."
    # DOCX 3.0: абзац 11111
    "21O у ступенек дождалась, пока стихнут последние перешёптывания."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 11112
    ns_twentyone "Можешь начинать."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_thoughtful',):
        show ns_ed_nines pioneer_reading_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_nines pioneer_reading_thoughtful as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11114
    ns_nines "Рассказ называется «Чёрный слон»."
    # DOCX служебная ремарка, абзац 11115: Звук: лёгкий щелчок микрофона, чистый усиленный голос из колонки
    # DOCX 3.0: абзац 11116
    "Из колонки ровно и чётко полился его голос."
    # DOCX 3.0: абзац 11117
    "Даже с моего ряда каждое слово разбиралось без труда — утренняя возня с проводом явно окупилась."
    # DOCX 3.0: абзац 11118
    "Он придвинул книгу поудобнее и начал читать."
    $ ns_reveal_name('nines')
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 11119
    ns_nines "«Каждый четверг смотритель маленькой станции выставлял возле платформы ведро воды. Пассажиры считали, что оно предназначалось для собаки, хотя собаки на станции никогда не было»."
    # DOCX 3.0: абзац 11120
    "Первые фразы Девятка читал довольно собранно, почти не поднимая глаз от текста."
    # DOCX 3.0: абзац 11121
    "Каждое слово проговаривал отчётливо."
    # DOCX служебная ремарка, абзац 11123: IF во второй день после обеда Семён был в мастерской с 9S
    if (ns_edition_route == 1):
        pass
    # DOCX 3.0: абзац 11125
    if (ns_edition_route == 1):
        "Вчера вечером, когда Девятка читал этот рассказ в нашем домике, мы остановились на самом интересном, и я так и не узнал, зачем слону вообще сдался поезд."
    # DOCX 3.0: абзац 11126
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.55), always=True)
    if (ns_edition_route == 1):
        "Вот сейчас и выясним."
    # DOCX служебная ремарка, абзац 11127: ELSE
    # DOCX 3.0: абзац 11128
    if not (ns_edition_route == 1):
        "Я ждал, когда же наконец появится сам слон — пока в кадре фигурировало одно только ведро."
    # DOCX 3.0: абзац 11129
    if not (ns_edition_route == 1):
        "Ну, для шахматного слона целое ведро воды явно перебор."
    # DOCX служебная ремарка, абзац 11130: END
    # DOCX 3.0: абзац 11131
    "Когда в тексте наконец вышел слон, кто-то из пионеров впереди негромко хмыкнул."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11132
    "Девятка поднял взгляд от страниц и продолжил."
    # DOCX 3.0: абзац 11133
    "С каждым абзацем голос его звучал всё свободнее и увереннее."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 11134
    "Дойдя до сцены разговора смотрителя со слоном, он перевернул лист."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11135
    ns_nines "«Смотритель принёс из будки старое расписание. Он разложил его на скамейке и долго объяснял своему посетителю, что четверговый поезд больше не ходит»."
    # DOCX 3.0: абзац 11136
    "Одна из девушек в первом ряду тихо рассмеялась."
    # DOCX 3.0: абзац 11137
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 11138
    "Картинка рисовалась перед глазами мгновенно: немолодой железнодорожник на полном серьёзе тычет пальцем в таблицу отправлений и втолковывает огромному слону, что расписание поменялось."
    # DOCX 3.0: абзац 11139
    "Я бы на его месте для начала пару часов выяснял, как вообще такой пассажир добрался до платформы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11140
    ns_nines "«Слон выслушал объяснение, поднялся и направился вдоль платформы. Смотритель решил, что тот наконец понял его, однако через несколько минут слон вернулся, держа хоботом табличку с названием соседней станции»."
    # DOCX 3.0: абзац 11141
    "Я подался вперёд, опираясь локтями о колени."
    # DOCX 3.0: абзац 11142
    "Ого."
    # DOCX 3.0: абзац 11142
    "Похоже, слон оказался куда сообразительнее, чем я думал."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11144
    ns_nines "«До соседней станции было семь километров. Смотритель посмотрел на табличку, затем на слона и впервые за двадцать лет задумался, не проще ли ему самому отправиться туда пешком»."
    # DOCX 3.0: абзац 11145
    "Он выдержал короткую паузу."
    # DOCX 3.0: абзац 11147
    "Даже те, кто вначале лениво перешёптывался, теперь не сводили глаз со сцены."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11148
    ns_nines "«Он запер будку, повесил на дверь объявление о временном отсутствии и отправился вслед за слоном. Ведро осталось на платформе»."
    # DOCX 3.0: абзац 11149
    "Девятка дочитал последнюю фразу и поднял голову."
    # DOCX служебная ремарка, абзац 11150: Звук: дружные аплодисменты небольшой группы зрителей
    # DOCX 3.0: абзац 11151
    "Несколько человек захлопали."
    # DOCX 3.0: абзац 11152
    "Я с удовольствием присоединился."
    # DOCX 3.0: абзац 11153
    "Пионерка" "А дальше-то что?!"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11155
    ns_nines "Дальше там ещё много."
    # DOCX 3.0: абзац 11155
    ns_nines "На сегодня я взял только этот отрывок."
    # DOCX 3.0: абзац 11156
    "Пионерка" "Эх, жалко."
    # DOCX 3.0: абзац 11156
    "Пионерка" "Интересно же, куда они в итоге дошли!"
    # DOCX 3.0: абзац 11157
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 11159
    "Вот, пожалуйста: в клубе ожидающих продолжения прибыло."
    # DOCX 3.0: абзац 11160
    "К ступенькам подошла 21O."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 11161
    ns_twentyone "Получилось хорошо."
    # DOCX 3.0: абзац 11161
    ns_twentyone "Только самый последний абзац читай немного медленнее — там несколько действий идут подряд, пусть успеют осесть."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11162
    ns_nines "Ага, понял."
    # DOCX 3.0: абзац 11162
    ns_nines "Спасибо!"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11163
    "Он заложил страницу, захлопнул книгу и спустился со сцены."
    # DOCX 3.0: абзац 11164
    "Я поднялся со скамейки и шагнул ему навстречу."
    # DOCX 3.0: абзац 11165
    ns_semyon "Ну поздравляю."
    # DOCX 3.0: абзац 11165
    ns_semyon "Теперь мне стало ещё любопытнее."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11166
    ns_nines "Да мне самому тоже."
    # DOCX 3.0: абзац 11167
    ns_semyon "Смотритель, конечно, мощный человек."
    # DOCX 3.0: абзац 11167
    ns_semyon "Двадцать лет просидел на своей станции безвылазно, а потом ему понадобился живой слон, чтобы наконец куда-нибудь выбраться."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11168: Спрайт: 9S — смеётся
    # DOCX 3.0: абзац 11169
    ns_nines "Может, ему просто идти было не с кем."
    # DOCX 3.0: абзац 11171
    ns_semyon "А ведь и правда."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11173
    ns_nines "Дочитаем потом вместе?"
    # DOCX 3.0: абзац 11174
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 11174
    ns_semyon "Только в следующий раз — уже до самого конца."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11175
    ns_nines "Договорились!"
    # DOCX 3.0: абзац 11176
    "На сцену уже поднимался следующий чтец."
    # DOCX 3.0: абзац 11177
    "Мы отошли в сторону от скамеек, чтобы не мешать репетиции."
    # DOCX 3.0: абзац 11178
    "Девятка взглянул на часы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11179
    ns_nines "До ужина ещё куча времени."
    # DOCX 3.0: абзац 11179
    ns_nines "Может, пройдёмся к воде?"
    # DOCX 3.0: абзац 11180
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 11180
    ns_semyon "Вдвоём нам к воде как раз можно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11182
    "Он прижал книгу к боку, и мы направились к выходу с площадки."
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    show ns_d1_bg v611_ext_ns_d3_bg01_forest_bypass_closed_day
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX служебная ремарка, абзац 11183: Пауза
    # DOCX служебная ремарка, абзац 11184: Локация: берег реки / пляжная скамейка, день — ext_beach_day / Музыка: тихая, умиротворённая мелодия — quiet_water / Звук: мягкий плеск воды, лёгкий шелест прибрежной травы
    # DOCX 3.0: абзац 11185
    "К берегу мы дошли по главной дороге, не приближаясь к перекрытому обходу."
    # DOCX 3.0: абзац 11186
    "Всю дорогу Девятка нёс книгу в руке, придерживая большим пальцем торчащую полоску закладки."
    hide ns_ed_frame
    $ ns_background('ext_beach_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 11187
    "У самой воды сразу стало заметно прохладнее."
    # DOCX 3.0: абзац 11188
    "Лёгкий ветер перебирал траву на берегу, а солнечные блики на воде то вспыхивали, то пропадали на мелкой ряби."
    # DOCX 3.0: абзац 11189
    "Мы устроились на свободной деревянной скамейке."
    # DOCX 3.0: абзац 11190
    "Девятка положил книгу себе на колени."
    # DOCX 3.0: абзац 11191
    "Несколько минут мы молча смотрели на воду."
    # DOCX 3.0: абзац 11192
    "Я подобрал у ног плоский камешек, покрутил его в пальцах и несильно бросил в воду."
    play sound "sound/sfx/water_splash.ogg" noloop volume 0.21253967
    # DOCX служебная ремарка, абзац 11193: Звук: короткий всплеск воды
    # DOCX 3.0: абзац 11194
    "По поверхности разошлись ровные круги и быстро растворились в ряби."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11195
    ns_nines "Слушай, а ты сам часто читаешь вслух?"
    # DOCX 3.0: абзац 11197
    ns_semyon "Да почти никогда."
    # DOCX 3.0: абзац 11197
    ns_semyon "Обычно про себя."
    # DOCX 3.0: абзац 11197
    ns_semyon "А что?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11198
    ns_nines "Да вот..."
    # DOCX 3.0: абзац 11198
    ns_nines "Когда вслух читаешь, другие вещи замечаешь."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11200
    ns_nines "Смотритель каждую неделю выставляет ведро."
    # DOCX 3.0: абзац 11200
    ns_nines "Я же сначала даже внимания не обратил."
    # DOCX 3.0: абзац 11202
    ns_nines "А сегодня на сцене проговорил это вслух — и вдруг зацепился за деталь."
    # DOCX 3.0: абзац 11205
    "Поезд двадцать лет не ходит, никакой собаки на станции нет и не было, а человек упрямо каждую неделю выносит ведро воды."
    # DOCX 3.0: абзац 11206
    ns_semyon "Может, он всё-таки кого-то ждал?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11207: Спрайт: 9S — тёплая улыбка
    # DOCX 3.0: абзац 11208
    ns_nines "Вот!"
    # DOCX 3.0: абзац 11208
    ns_nines "И меня это теперь ужасно интересует."
    # DOCX 3.0: абзац 11209
    ns_semyon "Давай в следующий раз читать по очереди — по странице."
    # DOCX 3.0: абзац 11209
    ns_semyon "Проверим, кто какие мелочи заметит."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11210
    ns_nines "Отличная идея!"
    # DOCX 3.0: абзац 11211
    "Он приоткрыл книгу, глянул на закладку и тут же захлопнул обратно."
    # DOCX 3.0: абзац 11212
    ns_semyon "Даже не вздумай подглядывать вперёд."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11213
    ns_nines "Да я только..."
    # DOCX 3.0: абзац 11213
    ns_nines "Закладку проверил!"
    # DOCX 3.0: абзац 11213
    ns_nines "Не подглядываю я."
    # DOCX 3.0: абзац 11214
    ns_semyon "Знаю я вас, чересчур любознательных."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11215
    "Девятка рассмеялся."
    # DOCX 3.0: абзац 11216
    "Я откинулся на спинку скамейки и прикрыл глаза от мягкого солнца."
    # DOCX 3.0: абзац 11218
    "Ещё утром Девятка с карандашом наперевес методично разбирал двойной щелчок за поворотом тропинки."
    # DOCX 3.0: абзац 11219
    "А сейчас с точно таким же живым вниманием рассуждал про ведро воды на вымышленной станции."
    # DOCX 3.0: абзац 11220
    "И, если честно, этот второй разговор нравился мне куда больше."
    # DOCX 3.0: абзац 11223
    "На один день хватит и загадки про пропавший четверговый поезд."
    # DOCX 3.0: абзац 11224
    "Когда солнце начало клониться к верхушкам деревьев на противоположном берегу, Девятка посмотрел на часы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11225
    ns_nines "Пора обратно."
    # DOCX 3.0: абзац 11225
    ns_nines "Скоро ужин, а после него — уже настоящее выступление."
    # DOCX 3.0: абзац 11227
    ns_semyon "Ну как, ещё волнуешься?"
    # DOCX 3.0: абзац 11228
    "Он подхватил книгу и встал рядом."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11229
    ns_nines "Уже намного меньше."
    # DOCX 3.0: абзац 11229
    ns_nines "Один раз перед людьми уже прошёл — стало спокойнее."
    # DOCX 3.0: абзац 11230
    ns_semyon "Вечером пройдёт ещё лучше."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11231
    ns_nines "Надеюсь."
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX служебная ремарка, абзац 11232: Переход: берег -> обратная дорога в лагерь — ext_path_day
    # DOCX 3.0: абзац 11233
    "Мы неспешно зашагали обратно."
    # DOCX 3.0: абзац 11234
    "Книгу он так и нёс в руках — заносить её в домик смысла уже не было, вечером она снова пригодится."
    # DOCX служебная ремарка, абзац 11235: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11236
    if (ns_edition_route == 1):
        "Вчера Девятка читал только для одного слушателя."
    # DOCX 3.0: абзац 11237
    if (ns_edition_route == 1):
        "А сегодня уже успел рассмешить и заинтриговать целую скамейку ребят у эстрады."
    # DOCX служебная ремарка, абзац 11238: ELSE
    # DOCX 3.0: абзац 11239
    if not (ns_edition_route == 1):
        "А ведь я едва не испортил себе всё удовольствие, когда полез сходу выспрашивать его про слона."
    # DOCX служебная ремарка, абзац 11240: END
    # DOCX 3.0: абзац 11241
    "Теперь мне самому не терпелось узнать, куда же в итоге забрели упрямый смотритель и его необычный спутник."
    jump ns_ed_3_03008
    jump ns_ed_3_01239
