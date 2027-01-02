# -*- coding: utf-8 -*-
label ns_ed_3_02083:
    pass
    $ save_name = "D3-03E-1 — На отмеченной странице"
    $ ns_d1_scene_name = "D3-03E-1 — На отмеченной странице"
    $ ns_v611_scene = "D3-03E-1"
    # Музыкальный акцент: Чтение отмеченной страницы — музыкальная пауза.
    stop music fadeout 2.0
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
    $ ns_edition_flags['day3_twentyone_excerpt'] = 0
    # DOCX служебная ремарка, абзац 12226: CHOICE / OPTION «На отмеченной странице» / OPTION «Чтобы хватило всем» / END
    # DOCX служебная ремарка, абзац 12227: Вариант 1. На отмеченной странице
    # DOCX 3.0: абзац 12228
    ns_semyon "Покажешь, что именно тебе там понравилось?"
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12230
    ns_twentyone "Тебе правда любопытно?"
    # DOCX 3.0: абзац 12231
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 12231
    ns_semyon "Ты говорила, что он тебе нравится."
    show ns_ed_cg ed3_d3cg_06_21o_bookmarked_passage as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 12232
    "Она придвинула том к себе и раскрыла на закладке."
    # DOCX 3.0: абзац 12233
    "Быстро пробежала глазами несколько строчек про себя, потом развернула книгу ко мне."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12234
    ns_twentyone "Читай отсюда."
    # DOCX 3.0: абзац 12234
    ns_twentyone "Только дальше пока не заглядывай."
    # DOCX 3.0: абзац 12236
    "Герой рассказа наконец-то заговорил с человеком, которого встречал каждое утро."
    # DOCX 3.0: абзац 12237
    "Причём повод вышел предельно бытовой: у незнакомца порвался бумажный пакет, и по тротуару раскатились яблоки."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 12238
    "Герой бросился помогать их собирать, и в итоге они вдвоём пошли в ближайшую лавку за новым пакетом."
    # DOCX 3.0: абзац 12239
    "Я дочитал отмеченный отрывок."
    # DOCX 3.0: абзац 12242
    ns_semyon "И это всё?"
    # DOCX 3.0: абзац 12243
    "Она посмотрела на меня с лёгким недоумением."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12244
    ns_twentyone "А ты чего ждал?"
    # DOCX 3.0: абзац 12245
    ns_semyon "Ну, после такого длинного разгона я думал, там откроется какая-нибудь тайна или невероятная история из прошлого."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12247
    ns_twentyone "Мне как раз и нравится, что для настоящего знакомства не потребовалось ничего героического."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12249
    ns_twentyone "Он неделями сочинял в голове идеальное начало разговора."
    # DOCX 3.0: абзац 12249
    ns_twentyone "А когда наконец заговорил, все заготовленные фразы оказались совершенно не нужны."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12250
    ns_semyon "Выходит, зря столько времени ломал голову."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12251
    ns_twentyone "Может быть."
    # DOCX 3.0: абзац 12251
    ns_twentyone "Но не ломай он голову, он бы, наверное, даже не заметил, что каждый день проходит мимо одного и того же человека."
    # DOCX 3.0: абзац 12253
    ns_semyon "А ведь и правда."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12254
    ns_twentyone "Что именно?"
    # DOCX 3.0: абзац 12255
    ns_semyon "Иногда проще придумать десять сложных поводов заговорить с человеком, чем просто взять и открыть рот."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12257
    ns_twentyone "С тобой такое случалось?"
    # DOCX 3.0: абзац 12259
    ns_semyon "Бывало, и не раз."
    # DOCX 3.0: абзац 12259
    ns_semyon "Причём часть придуманных поводов потом самому казалась откровенно нелепой."
    # DOCX 3.0: абзац 12261
    "Смешнее всего потом было обнаруживать, что достаточно обычного «привет, как дела?»."
    # DOCX 3.0: абзац 12262
    "Да чего далеко ходить: сегодня я и сам зашёл в библиотеку под благовидным предлогом вечерних чтений."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12264
    ns_twentyone "В таком случае тебе стоит потом дочитать этот рассказ до конца."
    # DOCX 3.0: абзац 12265
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 12265
    ns_semyon "Только сначала добью ту книгу, которую уже у тебя взял."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12266
    ns_twentyone "Разумный подход."
    # DOCX 3.0: абзац 12266
    ns_twentyone "Не будем плодить стопки недочитанного."
    # DOCX 3.0: абзац 12267
    "Она аккуратно вернула закладку на место, но закрывать книгу не спешила."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12268
    ns_twentyone "Хочешь, покажу ещё один короткий фрагмент?"
    # DOCX 3.0: абзац 12268
    ns_twentyone "Уже из другого рассказа."
    # DOCX 3.0: абзац 12269
    ns_semyon "Давай."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 12271
    "В библиотеке стояла такая густая тишина, что отчётливо шуршал каждый лист под её пальцами."
    # DOCX 3.0: абзац 12272
    "Найдя нужный отрывок, 21O придвинула том к себе и негромко начала читать вслух."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12273
    ns_twentyone "«Он постучал к приятелю. На площадку выглянула соседка. „Он дома?“ — спросил он. „Уехал“, — ответила она»."
    # DOCX 3.0: абзац 12274
    "Она замолчала и жестом предложила мне прочитать следующий абзац самому."
    # DOCX 3.0: абзац 12276
    "Герой просто поблагодарил соседку, спокойно спустился по лестнице и пошёл обратно на остановку."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12277
    ns_semyon "Нет, ну я бы на его месте точно вернулся и переспросил."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12278
    ns_twentyone "Зачем?"
    # DOCX 3.0: абзац 12278
    ns_twentyone "Он задал прямой вопрос и получил прямой ответ."
    # DOCX 3.0: абзац 12279
    ns_semyon "Мало ли, вдруг «уехал» — это на час в магазин?"
    # DOCX 3.0: абзац 12279
    ns_semyon "Я бы уточнил, когда его ждать."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12280
    ns_twentyone "Значит, спрашивать следовало точнее с первого раза."
    # DOCX 3.0: абзац 12282
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 12282
    ns_semyon "Допустим, в этом конкретном пункте ты права."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 12283: Спрайт: 21O — лёгкая игривая улыбка
    # DOCX 3.0: абзац 12284
    ns_twentyone "Только в этом?"
    # DOCX 3.0: абзац 12285
    ns_semyon "Не будем спешить с глобальными выводами."
    # DOCX 3.0: абзац 12286
    "Она тихо рассмеялась."
    # DOCX 3.0: абзац 12288
    "Со стороны, наверное, смотрелось довольно забавно: двое сидят в пустой библиотеке и всерьёз спорят, должен ли выдуманный персонаж допрашивать соседку своего приятеля."
    # DOCX 3.0: абзац 12291
    "Она внимательно слушала мои доводы, возвращалась к тексту и сама подкидывала неожиданные вопросы."
    # DOCX 3.0: абзац 12292
    "За этой беседой я начисто потерял счёт времени."
    # DOCX 3.0: абзац 12293
    "Только когда она глянула на часы, я вспомнил, ради чего вообще здесь сидим."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12294
    ns_twentyone "Ох."
    # DOCX 3.0: абзац 12294
    ns_twentyone "Я ведь ещё не разобрала оставшиеся книги."
    # DOCX 3.0: абзац 12295
    "Она закрыла второй том и посмотрела на неразобранную часть стола."
    # DOCX 3.0: абзац 12296
    ns_semyon "Давай помогу."
    # DOCX 3.0: абзац 12296
    ns_semyon "А то я тебя совсем заболтал."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12297
    ns_twentyone "Второй отрывок предложила прочитать я сама."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12299
    ns_twentyone "Но от помощи отказываться не стану."
    # DOCX 3.0: абзац 12300
    "Она подхватила несколько сборников, которые ещё надо было просмотреть."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 12302
    ns_twentyone "Кстати, когда дочитаешь свою книгу, заходи обсудить."
    # DOCX 3.0: абзац 12302
    ns_twentyone "Мне правда интересно услышать твоё мнение."
    # DOCX 3.0: абзац 12303
    ns_semyon "Даже если я с тобой не соглашусь?"
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 12304: Спрайт: 21O — тёплая улыбка
    # DOCX 3.0: абзац 12305
    ns_twentyone "Тем более если не согласишься."
    # DOCX 3.0: абзац 12306
    ns_semyon "Тогда договорились."
    # DOCX 3.0: абзац 12307
    "Я придвинул к себе ближайшую стопку и включился в разбор сборников."
    jump ns_ed_3_02199
    jump ns_ed_3_02152
