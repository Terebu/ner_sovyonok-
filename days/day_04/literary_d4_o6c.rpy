# -*- coding: utf-8 -*-
label ns_lit_d4_o6c:
    $ save_name = "D4-O6C · Карточка с кругом и этюдник"
    $ ns_v611_scene = "D4-O6C"
    $ ns_d1_scene_name = "Карточка с кругом и этюдник"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 23160
    "6O перевела взгляд на собственные пальцы."
    # DOCX 3.0: абзац 23161
    ns_sixo "Ой!"
    # DOCX 3.0: абзац 23161
    ns_sixo "Теперь я ещё сильнее испачкалась?"
    # DOCX 3.0: абзац 23162
    ns_semyon "Теперь у тебя хотя бы появилась симметрия."
    # DOCX 3.0: абзац 23163
    ns_sixo "Ну вот!"
    # DOCX 3.0: абзац 23164
    "Она виновато опустила руку."
    window hide
    menu:
        "Осторожно стереть графит с её щеки пальцем и улыбнуться":
            # DOCX 23165: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 23166
            ns_semyon "Давай помогу?"
            # DOCX 3.0: абзац 23167
            "Я приподнял правую руку, но подходить ближе без разрешения не стал."
            # DOCX 3.0: абзац 23167
            "6O посмотрела на меня и доверчиво подставила левую щёку."
            # DOCX 3.0: абзац 23168
            ns_sixo "Давай."
            # DOCX 3.0: абзац 23169
            "Я осторожно стёр серую полоску большим пальцем."
            # DOCX 3.0: абзац 23170
            ns_semyon "Вот."
            # DOCX 3.0: абзац 23170
            ns_semyon "Уже лучше."
            # DOCX 3.0: абзац 23171
            "Она сжала губы, пытаясь сохранить серьёзный вид, но не выдержала и улыбнулась."
            # DOCX 3.0: абзац 23171
            "Я улыбнулся ей в ответ."
            # DOCX 3.0: абзац 23172
            ns_sixo "Спасибо, Сёмочка."
            # DOCX 3.0: абзац 23173
            "Я кивнул на её правую щёку."
            # DOCX 3.0: абзац 23174
            ns_semyon "Только здесь ещё немного осталось."
            # DOCX 3.0: абзац 23175
            "6O вытащила из кармана собственный платок и вытерла вторую щёку сама."
            # DOCX 3.0: абзац 23176
            ns_sixo "Теперь всё?"
            # DOCX 3.0: абзац 23177
            ns_semyon "Теперь всё."
            # DOCX 3.0: абзац 23178
            "Она убрала платок и снова глянула на мой портрет."
            # DOCX 3.0: абзац 23179
            ns_sixo "Так, я тебя нарисовала, а ты меня от графита отмыл."
            # DOCX 3.0: абзац 23179
            ns_sixo "Получается, счёт один — один."
            # DOCX 3.0: абзац 23180
            ns_semyon "Разве мы соревновались?"
            # DOCX 3.0: абзац 23181
            ns_sixo "Нет, но теперь твоя очередь рисовать меня!"
            # DOCX 3.0: абзац 23182
            "Она показала на этюдник."
            # DOCX 3.0: абзац 23183
            ns_semyon "Ладно."
            # DOCX 3.0: абзац 23183
            ns_semyon "Только потом не жалуйся."
        "Протянуть ей чистый носовой платок и подшутить над её «боевой раскраской":
            # DOCX 23184: SET v6_closeness = 1
            $ ns_edition_flags['v6_closeness'] = 1
            # DOCX 3.0: абзац 23185
            "Я достал из кармана чистый носовой платок и протянул ей."
            # DOCX 3.0: абзац 23186
            ns_semyon "Держи."
            # DOCX 3.0: абзац 23186
            ns_semyon "А то с такой боевой раскраской тебя скоро отправят охранять лагерь."
            # DOCX 3.0: абзац 23187
            "6O рассмеялась и взяла платок."
            # DOCX 3.0: абзац 23188
            ns_sixo "Между прочим, настоящие художники тоже пачкаются!"
            # DOCX 3.0: абзац 23189
            ns_semyon "Конечно."
            # DOCX 3.0: абзац 23189
            ns_semyon "Особенно когда рисуют углём."
            # DOCX 3.0: абзац 23189
            ns_semyon "Представляю, как бы ты тогда выглядела."
            # DOCX 3.0: абзац 23190
            ns_sixo "Ой, даже не говори!"
            # DOCX 3.0: абзац 23191
            "Я показал сначала на правую щёку, потом на левую."
            # DOCX 3.0: абзац 23191
            "Она старательно оттёрла обе, после чего развернула платок и уставилась на оставшиеся серые разводы."
            # DOCX 3.0: абзац 23192
            ns_sixo "Ничего себе!"
            # DOCX 3.0: абзац 23193
            ns_semyon "В следующий раз придётся выдавать тебе рабочую спецовку."
            # DOCX 3.0: абзац 23194
            "6O аккуратно сложила платок испачканной стороной внутрь и вернула мне."
            # DOCX 3.0: абзац 23195
            ns_sixo "А давай теперь ты попробуешь?"
            # DOCX 3.0: абзац 23196
            ns_semyon "Тоже испачкаться?"
            # DOCX 3.0: абзац 23197
            ns_sixo "Нарисовать меня!"
            # DOCX 3.0: абзац 23198
            "Она отошла от этюдника, уступая место."
            # DOCX 3.0: абзац 23199
            ns_semyon "Ну, сама напросилась."
    window auto
    # DOCX 23200: Общая ветка
    # DOCX 3.0: абзац 23201
    "6O сняла мой портрет с крепления и вытащила чистый лист."
    # DOCX 3.0: абзац 23201
    "Пока она закрепляла его на крышке этюдника, я взял простой карандаш."
    # DOCX 3.0: абзац 23202
    ns_semyon "Так."
    # DOCX 3.0: абзац 23202
    ns_semyon "Теперь отправляйся на моё место."
    # DOCX 3.0: абзац 23203
    "6O подошла к пеньку и уселась."
    # DOCX 3.0: абзац 23203
    "Обе косы она перебросила вперёд через плечи, расправила юбку и сложила ладони на коленях."
    # DOCX 3.0: абзац 23204
    ns_sixo "Так хорошо?"
    # DOCX 3.0: абзац 23205
    "Я посмотрел на неё, потом на ослепительно пустой лист бумаги."
    # DOCX 3.0: абзац 23206
    ns_semyon "Для начала вполне достаточно."
    # DOCX 3.0: абзац 23207
    "Она улыбнулась."
    # DOCX 3.0: абзац 23207
    "Я попробовал повторить приём, который только что видел у самой 6O: вытянул карандаш перед собой и прищурился."
    # DOCX 3.0: абзац 23208
    ns_sixo "О!"
    # DOCX 3.0: абзац 23208
    ns_sixo "Уже измеряешь пропорции?"
    # DOCX 3.0: абзац 23209
    ns_semyon "Пытаюсь понять, с какой стороны вообще к этому подступиться."
    # DOCX 3.0: абзац 23209
    ns_semyon "Семён: Не двигайся."
    # DOCX 3.0: абзац 23209
    ns_semyon "У меня тут серьёзная работа."
    # DOCX 3.0: абзац 23210
    "6O выпрямила спину и честно попыталась изобразить полную серьёзность."
    # DOCX 23211: SFX шорох карандаша по бумаге
    # DOCX 3.0: абзац 23212
    "Я начал с контура головы."
    # DOCX 3.0: абзац 23212
    "Первую линию пришлось почти сразу стереть; со второй вышло немного удачнее."
    # DOCX 3.0: абзац 23212
    "Когда дело дошло до волос, выяснилось, что нарисовать две косы куда сложнее, чем казалось со стороны."
    # DOCX 3.0: абзац 23212
    "6O повела головой в мою сторону."
    # DOCX 3.0: абзац 23213
    ns_sixo "Получается?"
    # DOCX 3.0: абзац 23214
    ns_semyon "Пока выясняю, как вообще устроена твоя причёска."
    # DOCX 3.0: абзац 23215
    ns_sixo "А что с ней не так?"
    # DOCX 3.0: абзац 23216
    ns_semyon "С ней всё в порядке."
    # DOCX 3.0: абзац 23216
    ns_semyon "Проблемы исключительно у художника."
    # DOCX 3.0: абзац 23217
    "Она снова улыбнулась."
    # DOCX 3.0: абзац 23218
    ns_semyon "Вот так и сиди."
    # DOCX 3.0: абзац 23218
    ns_semyon "Попробую хотя бы улыбку сохранить."
    # DOCX 23219: Пауза
    # DOCX 3.0: абзац 23220
    "Спустя какое-то время я отложил карандаш и критически оглядел результат."
    # DOCX 3.0: абзац 23220
    "Косы получились настолько массивными, что больше смахивали на канаты, которыми на лодочной станции привязывают лодки."
    # DOCX 3.0: абзац 23220
    "Зато бант вышел вполне узнаваемым, да и характерный прищур, с которым 6O смотрела на меня, когда улыбалась, удался неожиданно хорошо."
    # DOCX 3.0: абзац 23221
    ns_semyon "Ну что ж."
    # DOCX 3.0: абзац 23221
    ns_semyon "Принимай работу."
    # DOCX 3.0: абзац 23222
    "6O тут же вскочила с пенька и подбежала к этюднику."
    # DOCX 3.0: абзац 23223
    ns_sixo "Уже?"
    # DOCX 3.0: абзац 23224
    ns_semyon "Дальнейшие исправления могут только добить этот шедевр."
    # DOCX 3.0: абзац 23225
    "Она наклонилась к листу, несколько секунд молча его разглядывала, а потом расхохоталась."
    # DOCX 3.0: абзац 23226
    ns_sixo "Семён!"
    # DOCX 3.0: абзац 23226
    ns_sixo "Что у меня с косами?!"
    # DOCX 3.0: абзац 23227
    ns_semyon "Авторское видение."
    # DOCX 3.0: абзац 23228
    ns_sixo "Они же огромные!"
    # DOCX 3.0: абзац 23229
    ns_semyon "Это авангард."
    # DOCX 3.0: абзац 23229
    ns_semyon "Ты просто недостаточно знакома с современными направлениями искусства."
    # DOCX 3.0: абзац 23230
    "Она прикрыла рот ладонью, продолжая смеяться."
    # DOCX 3.0: абзац 23231
    ns_sixo "Ой, а бант хорошо получился!"
    # DOCX 3.0: абзац 23232
    "Она ткнула пальцем в рисунок."
    # DOCX 3.0: абзац 23233
    ns_sixo "И глаза!"
    # DOCX 3.0: абзац 23233
    ns_sixo "Смотри, я здесь даже улыбаюсь совсем как обычно."
    # DOCX 3.0: абзац 23234
    ns_semyon "Ну, хоть что-то удалось."
    # DOCX 3.0: абзац 23235
    "6O выпрямилась и с довольным видом посмотрела на меня."
    # DOCX 3.0: абзац 23236
    ns_sixo "Подпиши."
    # DOCX 3.0: абзац 23236
    ns_sixo "А то потом скажешь, что это не твои косы."
    # DOCX 3.0: абзац 23237
    "Я прижал лист пальцами правой руки к крышке, вывел в углу своё имя и подвинул карандаш к ней."
    # DOCX 3.0: абзац 23237
    "Она бережно сняла рисунок с крепления."
    # DOCX 3.0: абзац 23237
    "Я убрал карандаш обратно в отделение этюдника."
    # DOCX 3.0: абзац 23237
    "6O достала из-под чистой бумаги картонную папку, уложила туда оба портрета, а между ними проложила помятую карточку с площадью."
    # DOCX 3.0: абзац 23237
    "Я дождался, пока она приподнимет ножку этюдника, вытащил кору и отнёс её обратно под яблоню."
    # DOCX 3.0: абзац 23238
    ns_sixo "Пусть пока здесь полежит."
    # DOCX 3.0: абзац 23238
    ns_sixo "Может, хотя бы по дороге немного расправится."
    # DOCX 3.0: абзац 23239
    "Она закрыла папку и убрала её в ящик."
    # DOCX 3.0: абзац 23239
    "Пока 6O собирала карандаши и ластик, я покосился на опустевший пенёк."
    # DOCX 3.0: абзац 23240
    ns_semyon "Забавно."
    # DOCX 3.0: абзац 23240
    ns_semyon "Пришли рисовать яблони, а ни одной так и не нарисовали."
    # DOCX 3.0: абзац 23241
    "6O глянула на ближайшее дерево."
    # DOCX 3.0: абзац 23242
    ns_sixo "Точно!"
    # DOCX 3.0: абзац 23243
    "Мы переглянулись и рассмеялись."
    # DOCX 3.0: абзац 23243
    "Она опустила крышку этюдника и защёлкнула замки."
    # DOCX 3.0: абзац 23243
    "С третьей ножкой снова пришлось повозиться, но в этот раз 6O справилась с ней заметно быстрее."
    # DOCX 3.0: абзац 23243
    "Когда я подошёл обратно, она уже держала ящик за ручку."
    # DOCX 3.0: абзац 23244
    ns_sixo "Я сама понесу."
    # DOCX 3.0: абзац 23244
    ns_sixo "Не забывай про руку."
    # DOCX 3.0: абзац 23245
    ns_semyon "Помню, помню."
    # DOCX 3.0: абзац 23246
    "Мы двинулись к выходу из сада."
    # DOCX 3.0: абзац 23246
    "По дороге 6O несколько раз бросала взгляд на этюдник."
    # DOCX 3.0: абзац 23247
    ns_sixo "Слушай, Семён."
    # DOCX 3.0: абзац 23248
    ns_semyon "М?"
    # DOCX 3.0: абзац 23249
    ns_sixo "Спасибо за сегодня."
    # DOCX 3.0: абзац 23250
    ns_semyon "За портрет с канатами?"
    # DOCX 3.0: абзац 23251
    ns_sixo "И за него тоже!"
    # DOCX 3.0: абзац 23252
    "Она улыбнулась."
    # DOCX 3.0: абзац 23253
    ns_sixo "Просто приятно, что ты не смотришь на меня как на какую-то загадку, которую нужно разгадать."
    # DOCX 3.0: абзац 23253
    ns_sixo "И мы смогли провести столько времени вместе, почти не разговаривая про разлом."
    # DOCX 3.0: абзац 23254
    ns_semyon "Ну, загадка твоих кос пока всё-таки осталась нерешённой."
    # DOCX 3.0: абзац 23255
    "6O рассмеялась."
    # DOCX 3.0: абзац 23256
    ns_sixo "Завтра ещё потренируешься!"
    # DOCX 23257: BG вход в яблоневый сад, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 23257: Новая сцена (нет в оригинальном БЛ): деревянная калитка на входе в старый яблоневый сад лагеря, солнечный день
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 3.0: абзац 23258
    "Я открыл калитку и пропустил её вперёд."
    # DOCX 3.0: абзац 23258
    "6O опустила этюдник у ограды, пока я прикрывал створку."
    # DOCX 3.0: абзац 23259
    ns_sixo "Кстати, у тебя после ужина есть планы?"
    # DOCX 3.0: абзац 23260
    ns_semyon "Пока нет."
    # DOCX 3.0: абзац 23260
    ns_semyon "А что?"
    # DOCX 3.0: абзац 23261
    ns_sixo "Давай встретимся на пляже!"
    # DOCX 3.0: абзац 23261
    ns_sixo "Я только этюдник в домик отнесу."
    # DOCX 3.0: абзац 23262
    "Она постучала пальцем по деревянной крышке."
    # DOCX 3.0: абзац 23263
    ns_sixo "А карточку возьму с собой."
    # DOCX 3.0: абзац 23263
    ns_sixo "На удачу!"
    # DOCX 3.0: абзац 23264
    ns_semyon "Тогда до вечера?"
    # DOCX 3.0: абзац 23265
    ns_sixo "Угу!"
    # DOCX 3.0: абзац 23265
    ns_sixo "Только не забудь!"
    # DOCX 3.0: абзац 23266
    ns_semyon "Не забуду."
    # DOCX 3.0: абзац 23267
    "Она подхватила этюдник и зашагала по дорожке в сторону жилых домиков."
    # DOCX 3.0: абзац 23267
    "Через несколько шагов 6O обернулась и помахала мне свободной рукой."
    # DOCX 3.0: абзац 23267
    "Я помахал ей в ответ."
    # DOCX 23268: HIDE 6O
    hide ns_d1_sixo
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
    # DOCX 3.0: абзац 23269
    "Я свернул на дорожку, ведущую к площади."
    # DOCX 23270: JUMP V6D4_O6_EVE
    jump ns_lit_d4_o6e1
