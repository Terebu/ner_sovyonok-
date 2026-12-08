# -*- coding: utf-8 -*-
label ns_ed_3_02152:
    pass
    $ save_name = "D3-03E-2 — Чтобы хватило всем"
    $ ns_d1_scene_name = "D3-03E-2 — Чтобы хватило всем"
    $ ns_v611_scene = "D3-03E-2"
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
    $ ns_edition_flags['day3_twentyone_excerpt'] = 1
    ns_semyon "Давай сначала с этим закончим."
    ns_semyon "А то до вечера ещё всё перенести нужно."
    "21O закрыла второй том."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Согласна."
    "Она достала из стопки ещё один сборник рассказов и положила передо мной."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Посмотри оглавление."
    ns_twentyone "Здесь произведения расположены по авторам, а не по объёму."
    ns_twentyone "Нужно найти несколько коротких."
    "Я открыл книгу."
    ns_semyon "Буду определять по номерам страниц?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Для начала этого достаточно."
    ns_twentyone "Потом посмотрим содержание."
    "Я принялся просматривать оглавление."
    "Первый рассказ занимал почти двадцать страниц."
    "Следующий оказался значительно короче."
    ns_semyon "Вот этот подходит по объёму."
    ns_semyon "Всего четыре страницы."
    "21O наклонилась ближе и прочитала название."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Посмотрим."
    "Я передал ей книгу."
    "Пока она знакомилась с рассказом, взял следующий сборник и повторил ту же процедуру."
    "С некоторым удивлением обнаружил, что даже внутри одной книги объём произведений мог различаться весьма существенно."
    "Одни занимали всего пару страниц, другие же растягивались едва ли не на половину сборника."
    ns_semyon "Вот этот точно не подойдёт."
    "21O посмотрела на указанную мной строку."
    ns_twentyone "Почему?"
    ns_semyon "Если человек начнёт читать его после ужина, придётся завтрак прямо к эстраде приносить."
    "Она улыбнулась."
    ns_twentyone "Можно выбрать отрывок."
    ns_twentyone "Но пока поищем что-нибудь покороче."
    "Через некоторое время возле нас лежали уже три книги с небольшими бумажными закладками."
    "21O записала названия выбранных произведений на отдельном листе."
    ns_semyon "Ну что, материала на весь вечер набрали?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Даже с запасом."
    ns_twentyone "Но читать всё не будем."
    ns_twentyone "Пусть участники сами выберут то, что им понравится."
    "Я приподнял один из сборников."
    ns_semyon "А если человек захочет просто взять книгу и уйти?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда оформим выдачу."
    ns_twentyone "Вечерние чтения не отменяют обычную работу библиотеки."
    ns_semyon "Предусмотрено всё."
    "Девушка поправила очки."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Почти."
    ns_twentyone "Ещё нужно организовать возврат книг после мероприятия."
    "Я посмотрел на лежавший перед ней лист."
    ns_semyon "Только давай без составления отдельного списка на несколько часов."
    "Она рассмеялась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Не беспокойся."
    ns_twentyone "Для этого у меня уже есть журнал."
    "Я с облегчением откинулся на спинку стула."
    ns_semyon "Вот это хорошие новости."
    "Мы продолжили работу."
    "21O проверяла состояние книг и выбирала произведения, а я помогал искать их в оглавлениях и подкладывал закладки на нужные страницы."
    "Поначалу мне казалось, что это довольно однообразное занятие."
    "Однако время от времени какой-нибудь заголовок привлекал моё внимание, и тогда я начинал читать, совершенно забывая, что вообще-то собирался лишь проверить количество страниц."
    "Приходилось возвращаться к оглавлению."
    "Последний сборник девушка решила не брать."
    "Она осторожно открыла его и показала мне несколько листов, которые держались ненадёжно."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Этот пока останется здесь."
    ns_twentyone "Сначала приведу его в порядок."
    "Девушка положила книгу отдельно от обеих стопок."
    ns_semyon "Значит, завтра опять ремонт?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Когда появится время."
    "Я посмотрел на первый том, который мы вчера подклеивали."
    ns_semyon "Если понадобится ещё одна пара рук, можешь позвать."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O улыбнулась."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Ты уже знаешь, как держать обложку."
    ns_semyon "Вот."
    ns_semyon "Даже дополнительное обучение не потребуется."
    "Она негромко рассмеялась и принялась собирать приготовленные книги."
    "..."
    jump ns_ed_3_02199
