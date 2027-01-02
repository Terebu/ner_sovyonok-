# -*- coding: utf-8 -*-
label ns_lit_d5_a2cb:
    $ save_name = "D5-A2CB · Дрова, костёр и чужие правила"
    $ ns_v611_scene = "D5-A2CB"
    $ ns_d1_scene_name = "Дрова, костёр и чужие правила"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 30083
    "Дела оставалось на полчаса, но солнце уже раскалило двор."
    # DOCX 3.0: абзац 30083
    "A2 вытерла пот со лба."
    window hide
    menu:
        "— Значит, наш устав простой: ты рубишь то, что потяжелее, а я слежу, чтобы ты не забыла про воду и не сгорела на солнце":
            # DOCX 30084: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 30086
            ns_a2 "Наш устав?"
            # DOCX 3.0: абзац 30087
            ns_semyon "Всего один пункт."
            # DOCX 3.0: абзац 30087
            ns_semyon "Даже подписывать ничего не придётся."
            # DOCX 3.0: абзац 30088
            ns_a2 "И кто это назначил тебя ответственным за моё самочувствие?"
            # DOCX 3.0: абзац 30089
            ns_semyon "Никто."
            # DOCX 3.0: абзац 30089
            ns_semyon "Сам вызвался."
            # DOCX 3.0: абзац 30091
            ns_a2 "Ладно."
            # DOCX 3.0: абзац 30091
            ns_a2 "Только над душой не стой."
            # DOCX 3.0: абзац 30092
            ns_semyon "Постараюсь."
            # DOCX 3.0: абзац 30093
            "Пока она колола дрова, я перетаскал пустые ящики под навес и набрал полную кружку питьевой воды из бачка у стены склада."
            # DOCX 30094: SFX удары колуна по дереву
            # DOCX 3.0: абзац 30095
            "Когда A2 расколола очередную чурку и воткнула колун в колоду, я протянул ей кружку."
            # DOCX 3.0: абзац 30096
            ns_semyon "Перерыв по первому и единственному пункту нашего устава."
            # DOCX 3.0: абзац 30098
            ns_a2 "Уже начинаю жалеть, что согласилась."
            # DOCX 3.0: абзац 30099
            "Но воду всё равно взяла и выпила почти залпом."
            # DOCX 3.0: абзац 30100
            ns_a2 "Спасибо."
            # DOCX 3.0: абзац 30102
            "Она вернула пустую кружку."
            # DOCX 3.0: абзац 30103
            ns_a2 "Ещё пара заходов — и закончим."
            # DOCX 3.0: абзац 30104
            ns_semyon "Тогда я пока расчищу место под брезент."
            # DOCX 3.0: абзац 30105
            "Она вернулась к колуну, я поставил кружку у бачка."
        "— Давай так: я забираю колун на последние пять чурок, а ты идёшь разбирать брезент. Не потому что не справишься, а чтобы не скучать на одном месте":
            # DOCX 30106: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 30108
            ns_a2 "Только если рука не начнёт ныть."
            # DOCX 3.0: абзац 30109
            ns_semyon "Ставить стахановские рекорды не собираюсь."
            # DOCX 3.0: абзац 30110
            "Она оставила колун у колоды."
            # DOCX 3.0: абзац 30111
            ns_a2 "Тогда меняемся."
            # DOCX 3.0: абзац 30111
            ns_a2 "Почувствуешь боль — сразу бросай."
            # DOCX 3.0: абзац 30112
            ns_semyon "Ладно."
            # DOCX 3.0: абзац 30113
            "Она пошла к брезенту."
            # DOCX 3.0: абзац 30113
            "Я взялся за пять оставшихся небольших чурок, стараясь не нагружать левую руку."
            # DOCX 30114: SFX удары колуна по дереву
            # DOCX 3.0: абзац 30115
            "Пока я возился с третьей чуркой, A2 вытряхнула труху из брезента."
            # DOCX 3.0: абзац 30116
            ns_a2 "Ну как там?"
            # DOCX 3.0: абзац 30117
            "Я отставил колун и пошевелил пальцами левой руки."
            # DOCX 3.0: абзац 30118
            ns_semyon "Полный порядок."
            # DOCX 3.0: абзац 30120
            ns_a2 "Не гони."
            # DOCX 3.0: абзац 30120
            ns_a2 "Брезент я уже привела в божеский вид."
            # DOCX 3.0: абзац 30121
            ns_semyon "Успею."
            # DOCX 3.0: абзац 30122
            "Она сложила полотно."
            # DOCX 3.0: абзац 30122
            "Через несколько минут я закончил с последней чуркой."
            # DOCX 3.0: абзац 30123
            ns_semyon "Готово."
            # DOCX 3.0: абзац 30123
            ns_semyon "Принимай работу."
            # DOCX 3.0: абзац 30125
            ns_a2 "Неплохо."
            # DOCX 3.0: абзац 30125
            ns_a2 "И даже медпункт не понадобился."
            # DOCX 3.0: абзац 30126
            ns_semyon "Сам считаю это главным итогом дня."
            # DOCX 3.0: абзац 30127
            "Она протянула кружку воды."
            # DOCX 3.0: абзац 30127
            "Я выпил и вернул кружку к бачку."
        "— Всё-таки зря ты так с инструкцией. Сейчас я всё доделаю сам, а ты отдохни — ты уже и так за двоих отработала":
            # DOCX 3.0: абзац 30130
            ns_a2 "А меня ты спросил?"
            # DOCX 3.0: абзац 30131
            ns_semyon "В каком смысле?"
            # DOCX 3.0: абзац 30132
            ns_a2 "Хочу ли я вообще отдыхать."
            # DOCX 3.0: абзац 30134
            ns_semyon "Просто подумал, что ты и так уже выложилась."
            # DOCX 3.0: абзац 30135
            ns_a2 "Семён, если устану — сама скажу."
            # DOCX 3.0: абзац 30137
            ns_a2 "И потом, с чего ты взял, что тебе сейчас полезно тащить всё в одиночку?"
            # DOCX 3.0: абзац 30139
            ns_semyon "Ладно."
            # DOCX 3.0: абзац 30139
            ns_semyon "Признаю — предложение вышло кривое."
            # DOCX 3.0: абзац 30141
            ns_a2 "Давай просто добьём вместе."
            # DOCX 3.0: абзац 30141
            ns_a2 "Я заканчиваю с дровами, ты убираешь ящики."
            # DOCX 3.0: абзац 30141
            ns_a2 "Потом сложим брезент."
            # DOCX 3.0: абзац 30142
            ns_semyon "А после этого — перерыв?"
            # DOCX 3.0: абзац 30143
            ns_a2 "Обоим."
            # DOCX 3.0: абзац 30144
            ns_semyon "Согласен."
            # DOCX 3.0: абзац 30145
            "Она вернулась к дровам, я перенёс оставшиеся ящики к стене склада."
            # DOCX 30146: SFX стук деревянных ящиков
            # DOCX 3.0: абзац 30147
            "Когда проход освободился, A2 как раз заканчивала с последней чуркой."
            # DOCX 3.0: абзац 30148
            ns_semyon "У меня всё."
            # DOCX 3.0: абзац 30150
            ns_a2 "Отлично."
            # DOCX 3.0: абзац 30150
            ns_a2 "Остался брезент."
            # DOCX 3.0: абзац 30151
            "Мы сложили брезент вдвоём."
            # DOCX 3.0: абзац 30152
            ns_a2 "Вот теперь можно передохнуть."
            # DOCX 3.0: абзац 30153
            ns_semyon "И никому не пришлось ничего делать за другого."
            # DOCX 3.0: абзац 30155
            ns_a2 "Начинаешь схватывать."
    window auto
    # DOCX 30157: Пауза
    # DOCX 3.0: абзац 30158
    "Мы сложили последние поленья, убрали оставшиеся пустые ящики и, закончив с брезентом, пристроили его на полку."
    # DOCX 3.0: абзац 30158
    "A2 вернула колун на склад."
    # DOCX 3.0: абзац 30158
    "Осталось сдать работу."
    # DOCX 3.0: абзац 30159
    ns_semyon "Ну что, сверимся со списком?"
    # DOCX 3.0: абзац 30161
    ns_a2 "Можешь свериться, если тебе так спокойнее."
    # DOCX 3.0: абзац 30163
    ns_semyon "Вроде всё закрыли."
    # DOCX 3.0: абзац 30164
    ns_a2 "Даже без нумерации поленьев?"
    # DOCX 3.0: абзац 30165
    ns_semyon "Представляешь, каким-то чудом прокатило."
    # DOCX 3.0: абзац 30166
    "Я окликнул пионера из сада."
    # DOCX 3.0: абзац 30167
    ns_semyon "Дрова на месте, брезент и инструмент убрали, проход свободен."
    # DOCX 3.0: абзац 30168
    ns_pioneer "Супер!"
    # DOCX 3.0: абзац 30168
    ns_pioneer "Спасибо вам огромное."
    # DOCX 3.0: абзац 30168
    ns_pioneer "Остальное мы сами добьём."
    # DOCX 3.0: абзац 30169
    "Мы вернулись в тень навеса и плюхнулись на скамью."
    # DOCX 3.0: абзац 30170
    ns_semyon "Всё-таки приятно иногда заняться делом, у которого результат виден сразу."
    # DOCX 3.0: абзац 30172
    ns_a2 "Ага."
    # DOCX 3.0: абзац 30172
    ns_a2 "Никто не заставляет сидеть и ждать, пока прибор выдаст очередную строчку."
    # DOCX 3.0: абзац 30173
    ns_semyon "И не приходится гадать, почему берёзовые поленья знают твоё имя."
    # DOCX 3.0: абзац 30175
    ns_a2 "Если ещё и дрова заговорят, пусть Девятка сам с ними разбирается."
    # DOCX 3.0: абзац 30176
    "Я рассмеялся и проверил запасы в карманах: целое яблоко и завёрнутая половинка не пострадали."
    # DOCX 3.0: абзац 30177
    ns_a2 "Всё ещё таскаешь с собой продовольственный резерв?"
    # DOCX 3.0: абзац 30178
    ns_semyon "Приберегаю на чёрный день."
    # DOCX 3.0: абзац 30179
    ns_a2 "Смотри не забудь про него до завтра."
    # DOCX 3.0: абзац 30180
    "Мы сидели под навесом до тех пор, пока собственное дыхание не перестало заглушать голоса на дворе."
    # DOCX 30181: Пауза
    # DOCX 3.0: абзац 30182
    "Наконец мы поднялись со скамьи."
    # DOCX 3.0: абзац 30183
    ns_semyon "Куда дальше?"
    # DOCX 3.0: абзац 30185
    ns_a2 "Давай пройдёмся."
    # DOCX 3.0: абзац 30185
    ns_a2 "После этих опилок хочется нормального воздуха."
    # DOCX 3.0: абзац 30186
    ns_semyon "Поддерживаю."
    # DOCX 30188: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 30188: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 30188: MUSIC reflection_on_water
    $ ns_play_music('reflection_on_water', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 30189
    "Под соснами запах опилок сменился смолистой хвоей."
    # DOCX 3.0: абзац 30189
    "Вскоре мы подошли к развилке в сторону лесного поворота."
    # DOCX 3.0: абзац 30190
    ns_a2 "Свернём сюда?"
    # DOCX 3.0: абзац 30191
    ns_semyon "Пойдём."
    # DOCX 3.0: абзац 30191
    ns_semyon "Только держимся разрешённого участка."
    # DOCX 3.0: абзац 30193
    "Мы свернули на обычную лагерную тропу и пошли дальше."
    # DOCX 30194: HIDE A2
    hide ns_d1_a2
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
    # DOCX 30194: JUMP V6D5_A2_SEAM
    jump ns_lit_d5_a2seam
