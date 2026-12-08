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
    ns_semyon "А покажешь, что именно тебе там понравилось?"
    "21O посмотрела на второй том."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тебе действительно интересно?"
    ns_semyon "Конечно."
    ns_semyon "Ты ведь уже не первый раз говоришь, что этот рассказ тебе нравится."
    show ns_ed_cg ed3_d3cg_06_21o_bookmarked_passage as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она придвинула книгу к себе и открыла её на отмеченной странице."
    "Прочитав несколько строк про себя, повернула книгу ко мне."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Вот отсюда."
    ns_twentyone "Только дальше пока не листай."
    "Я наклонился над страницей."
    "Герой рассказа наконец заговорил с человеком, которого ежедневно встречал на улице."
    "Причём повод оказался совершенно обыденным — у незнакомца порвался бумажный пакет, и несколько яблок раскатились по тротуару."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Герой помог их собрать, после чего они вместе направились к ближайшему магазину за новым пакетом."
    "Я дочитал отмеченный абзац."
    "Посмотрел на 21O."
    "Затем ещё раз на книгу."
    ns_semyon "И всё?"
    "Девушка подняла на меня спокойный взгляд."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А чего ты ожидал?"
    ns_semyon "Ну, после такого долгого вступления думал, что он наконец узнает какую-нибудь удивительную историю об этом человеке."
    "Она положила ладонь на край страницы."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Мне как раз нравится, что для знакомства не понадобилось ничего удивительного."
    "Я снова посмотрел на текст."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Он несколько недель придумывал, с чего начать разговор."
    ns_twentyone "А когда действительно заговорил, все подготовленные фразы оказались совершенно бесполезными."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Получается, зря столько времени потратил."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Возможно."
    ns_twentyone "Хотя без этого он, наверное, даже не обратил бы внимания на то, что каждый день встречает одного и того же человека."
    "Я ещё раз прочитал последние строки."
    ns_semyon "А ведь действительно."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Что именно?"
    ns_semyon "Иногда проще придумать десять причин заговорить с человеком, чем взять и заговорить."
    "Она улыбнулась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "У тебя такое бывало?"
    "Я откинулся на спинку стула."
    ns_semyon "Бывало."
    ns_semyon "Причём некоторые из придуманных причин потом самому казались довольно глупыми."
    "Я невольно вспомнил собственные попытки познакомиться с людьми, с которыми мне хотелось поговорить."
    "Особенно забавно было потом обнаруживать, что собеседника вполне устроил бы обычный вопрос о том, как у него дела."
    "Да и сегодня я пришёл в библиотеку под предлогом вечерних чтений."
    "Хотя посмотреть на книги мне действительно было интересно."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда, возможно, тебе стоит дочитать этот рассказ."
    ns_semyon "С удовольствием."
    ns_semyon "Только сначала закончу ту, которую у тебя уже взял."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Разумно."
    ns_twentyone "Не станем увеличивать количество незаконченных книг."
    "Она вернула закладку на прежнее место, однако закрывать том не спешила."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хочешь, ещё один небольшой отрывок покажу?"
    ns_twentyone "Из другого рассказа."
    ns_semyon "Давай."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    "Девушка перелистнула несколько страниц."
    "В библиотеке было настолько тихо, что я отчётливо слышал, как бумага шуршала под её пальцами."
    "Найдя нужное место, 21O немного придвинула книгу к себе и начала читать вслух."
    $ ns_reveal_name('twentyone')
    ns_twentyone "«Он постучал к приятелю. На площадку выглянула соседка. „Он дома?“ — спросил он. „Уехал“, — ответила она»."
    "Девушка ненадолго остановилась, затем предложила мне прочитать следующий абзац самостоятельно."
    "Я наклонился над книгой."
    "Оказалось, что герой поблагодарил соседку, спустился по лестнице и отправился обратно к остановке."
    $ ns_reveal_name('twentyone')
    ns_semyon "Нет, ну я бы на его месте всё-таки вернулся."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Зачем?"
    ns_twentyone "Он уже получил ответ на свой вопрос."
    ns_semyon "А вдруг она имела в виду, что ненадолго?"
    ns_semyon "Я бы спросил, когда ждать."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда ему стоило уточнить сразу."
    "Я задумался."
    ns_semyon "Ладно."
    ns_semyon "Допустим, здесь ты права."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O улыбнулась."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Только здесь?"
    ns_semyon "Не будем делать далеко идущих выводов."
    "Она рассмеялась."
    "Я посмотрел на раскрытую книгу."
    "Вообще-то довольно странно было сидеть посреди библиотеки и обсуждать, следовало ли совершенно вымышленному человеку задавать дополнительные вопросы соседке своего приятеля."
    "Однако спорить об этом оказалось неожиданно интересно."
    "К тому же 21O не пыталась убедить меня в том, что её понимание рассказа было единственно правильным."
    "Она выслушивала мои замечания, возвращалась к прочитанному, а иногда и сама задавала вопросы."
    "За разговором я совершенно перестал следить за временем."
    "Лишь когда девушка посмотрела на часы, мне вспомнилось, зачем изначально пришёл в библиотеку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Ох."
    ns_twentyone "Нужно ещё книги подготовить."
    "Она закрыла второй том и посмотрела на оставшиеся стопки."
    ns_semyon "Давай помогу."
    ns_semyon "А то я тебя от работы отвлёк."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Я сама предложила прочитать второй отрывок."
    "Девушка встала из-за стола."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Впрочем, от помощи не откажусь."
    "Она взяла несколько книг, которые ещё предстояло проверить."
    "Я поднялся следом."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Кстати, если захочешь потом обсудить свою книгу, приходи."
    ns_twentyone "Мне интересно будет услышать твоё мнение."
    ns_semyon "Даже если не совпадёт с твоим?"
    "Она посмотрела на меня с улыбкой."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Особенно если не совпадёт."
    ns_semyon "Тогда договорились."
    "Я придвинул к себе оставшиеся книги и принялся помогать ей с подбором произведений."
    jump ns_ed_3_02199
    jump ns_ed_3_02152
