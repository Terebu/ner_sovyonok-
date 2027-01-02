# -*- coding: utf-8 -*-
label ns_ed_1_02785:
    pass
    $ save_name = "Сцена 5. Маленькие планы"
    $ ns_d1_scene_name = "Сцена 5. Маленькие планы"
    $ ns_v611_scene = "Сцена 5. Маленькие планы"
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
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 4128: Переход: плавный переход без смены локации
    # DOCX служебная ремарка, абзац 4130: Фон: int_library_day — библиотека, вторая половина дня (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4131: Музыка: тихая спокойная тема библиотеки БЛ
    # DOCX 3.0: абзац 4132
    "В библиотеке мы зависли ещё надолго."
    # DOCX 3.0: абзац 4133
    "6O дотошно разбиралась с условиями для каждого сорта: то возвращалась к указателю, то перекидывала страницы туда-сюда, сверяя оба справочника."
    # DOCX 3.0: абзац 4135
    ns_sixo "Подержи секундочку, тут ещё про полив написано!"
    # DOCX 3.0: абзац 4136
    "Я прижимал край страницы ладонью, пока карандаш быстро бегал по клетчатой бумаге."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 4137
    "Закончив строчку, 6O ещё раз сверяла цифры с текстом в книге, кивала сама себе и переворачивала лист дальше."
    # DOCX 3.0: абзац 4138
    "21O тем временем вернулась за свой стол к читательским карточкам, но спокойно поработать ей удавалось минут по пять."
    # DOCX 3.0: абзац 4139
    "Стоило 6O наткнуться на незнакомый термин, она звала библиотекаря."
    # DOCX 3.0: абзац 4140
    "21O каждый раз без раздражения откладывала ручку, подходила к нам и показывала нужный абзац."
    # DOCX 3.0: абзац 4141
    ns_twentyone "Смотри примечание внизу страницы, там указано исключение."
    # DOCX 3.0: абзац 4142
    ns_sixo "Ага!"
    # DOCX 3.0: абзац 4142
    ns_sixo "Теперь всё сошлось!"
    # DOCX 3.0: абзац 4143
    "Я постепенно втянулся в почётную должность держателя страниц."
    # DOCX 3.0: абзац 4144
    "Работа не пыльная, квалификации не требует, да и самому стало любопытно, во что вся эта затея выльется."
    # DOCX 3.0: абзац 4145
    "Наконец 6O захлопнула толстый том и с гордым видом глянула на свои записи."
    # DOCX служебная ремарка, абзац 4146: Спрайт: 6O — довольная, показывает блокнот
    # DOCX 3.0: абзац 4147
    ns_sixo "Всё!"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4147
    ns_sixo "Кажется, план готов!"
    # DOCX 3.0: абзац 4148
    "Она развернула блокнот ко мне."
    # DOCX 3.0: абзац 4149
    "На странице красовалась схема клумбы с подписанными сортами, номерами страниц и группами посадки."
    # DOCX 3.0: абзац 4150
    ns_semyon "Ну, дело за малым — дождаться, пока это всё взойдёт."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4151
    ns_sixo "Вот это и есть самое тяжёлое."
    # DOCX 3.0: абзац 4152
    ns_semyon "Посадить?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4153
    ns_sixo "Ждать!"
    # DOCX 3.0: абзац 4154
    "Я рассмеялся."
    # DOCX 3.0: абзац 4155
    # LIT31: redundant observation omitted.
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4156
    "6O закрыла блокнот и взяла со стола вторую книгу — ту, что целиком про цветоводство."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4157
    ns_sixo "21O, можно я эту с собой заберу?"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4158
    ns_twentyone "Можно."
    # DOCX 3.0: абзац 4158
    ns_twentyone "Большой справочник оставь на столе."
    # DOCX 3.0: абзац 4159
    "6O встала и собрала оба тома."
    # DOCX 3.0: абзац 4160
    "Я тоже поднялся и задвинул свой стул."
    # DOCX 3.0: абзац 4161
    "21O приняла оба тома, нашла читательскую карточку и вписала в неё дату и инвентарный номер книги по цветоводству."
    # DOCX 3.0: абзац 4162
    "Большой справочник она отложила на край стола, чтобы потом вернуть на стеллаж, а тонкую книжку про цветоводство протянула обратно 6O."
    # DOCX 3.0: абзац 4163
    "Та прижала книгу к груди."
    $ ns_reveal_name('sixo')
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4165
    ns_twentyone "Только постарайся не испачкать страницы землёй."
    # DOCX 3.0: абзац 4166
    "6O глянула на собственные пальцы — после мытья они стали чище, но тонкая тёмная полоска под ногтями всё равно осталась."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4167
    ns_sixo "Обещаю, буду читать только в домике!"
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 4168: Спрайт: 21O — лёгкая сдержанная улыбка
    # DOCX 3.0: абзац 4169
    ns_twentyone "Тогда возражений нет."
    # DOCX 3.0: абзац 4170
    ns_semyon "Ладно, не будем больше отвлекать."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 4171
    ns_twentyone "Заходи, если понадобится ещё что-нибудь."
    # DOCX 3.0: абзац 4172
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 4173
    "6O помахала ей на прощание, и мы вышли."
    # DOCX служебная ремарка, абзац 4174: Фон: ext_library_day — крыльцо библиотеки, предвечернее солнце (стандартный фон БЛ)
    hide ns_ed_frame
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 4175
    "На улице после полумрака библиотеки пришлось прищуриться."
    # DOCX 3.0: абзац 4176
    "Солнце уже клонилось к верхушкам сосен, дневное пекло наконец отступило, и по дорожкам легли длинные тени."
    # DOCX 3.0: абзац 4177
    "6O остановилась у крыльца и ещё раз заглянула в блокнот."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4178
    ns_sixo "Знаешь, я сегодня уже ничего сажать не стану."
    # DOCX 3.0: абзац 4178
    ns_sixo "Сначала дома спокойно всё дочитаю, чтобы точно не напутать."
    # DOCX 3.0: абзац 4179
    ns_semyon "А то ещё пара часов, и ты начнёшь клумбы во сне чертить."
    # DOCX 3.0: абзац 4180
    ns_sixo "Не исключено!"
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    # DOCX служебная ремарка, абзац 4181: Фон: ext_camp_entrance_day — развилка дорожек в сторону жилых домиков, предвечерний свет (стандартный фон БЛ)
    # DOCX 3.0: абзац 4182
    "Мы спустились с крыльца и не спеша пошли в сторону домиков."
    # DOCX 3.0: абзац 4183
    "По дороге 6O то и дело поглядывала на обложку и поправляла закладку из случайного листка, явно прикидывая, с какой главы начать."
    # DOCX 3.0: абзац 4185
    ns_semyon "Кстати, отдельное спасибо, что не погнала меня прямо сейчас копать новую грядку."
    # DOCX 3.0: абзац 4186
    ns_sixo "А ты бы отказался?"
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4187
    ns_semyon "Я этого не говорил."
    # DOCX 3.0: абзац 4187
    ns_semyon "Просто люблю заранее знать объём земляных работ."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4188
    ns_sixo "Тогда завтра утром покажу тебе окончательный план!"
    # DOCX 3.0: абзац 4189
    ns_semyon "Только дай мне сначала глаза продрать."
    # DOCX 3.0: абзац 4190
    "На развилке мы остановились — дальше дороги расходились."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4191
    ns_sixo "Я тогда к себе, почитаю до ужина."
    # DOCX 3.0: абзац 4192
    ns_semyon "Давай."
    # DOCX 3.0: абзац 4192
    ns_semyon "Увидимся в столовой."
    $ ns_reveal_name('sixo')
    # DOCX 3.0: абзац 4193
    ns_sixo "Ага!"
    # DOCX 3.0: абзац 4193
    ns_sixo "До встречи, Семён!"
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 4194: Спрайт: 6O машет рукой и уходит по дорожке к домикам
    # DOCX 3.0: абзац 4196
    "Поход в библиотеку у неё вышел на славу — значит, завтра возле клумб снова будет чем заняться."
    # DOCX 3.0: абзац 4197
    "Я глянул на часы."
    # DOCX 3.0: абзац 4198
    "До ужина оставалось ещё прилично времени."
    # DOCX 3.0: абзац 4199
    "Солнце мягко садилось за сосны, духота спала, и гулять стало одно удовольствие."
    # DOCX 3.0: абзац 4200
    "Со стороны спортплощадки долетали глухие удары мяча и обрывки криков."
    # DOCX служебная ремарка, абзац 4201: Звук: отдалённые удары баскетбольного мяча и голоса
    # DOCX 3.0: абзац 4202
    "Я посмотрел сначала туда, потом на тропинку к двенадцатому домику."
    # DOCX 3.0: абзац 4203
    "Можно ещё пройтись и проветриться."
    # DOCX 3.0: абзац 4204
    "А можно завалиться на кровать, полистать книгу от 21O и спокойно полежать полчаса до ужина."
label ns_ed_1_02844:
    pass
    menu:
        "Задержаться у спортивной площадки":
            jump ns_ed_1_02847
        "Вернуться в домик и отдохнуть":
            jump ns_ed_1_02957
    jump ns_ed_1_02847
