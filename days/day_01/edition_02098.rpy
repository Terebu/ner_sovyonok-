# -*- coding: utf-8 -*-
label ns_ed_1_02098:
    pass
    $ save_name = "Сцена 1. Свободные места"
    $ ns_d1_scene_name = "Сцена 1. Свободные места"
    $ ns_v611_scene = "Сцена 1. Свободные места"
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
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 3229: Переход: dissolve
    # DOCX служебная ремарка, абзац 3230: Фон: ext_dining_hall_near_day — площадка и очередь перед столовой, жаркий полдень (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 3231: Амбиент: голоса пионеров в очереди, запах жареных котлет из открытых окон
    # DOCX 3.0: абзац 3232
    "Солнце уже висело почти над головой, и даже под навесом перед столовой стояла плотная полуденная жара."
    # DOCX 3.0: абзац 3233
    "У входа собралась небольшая очередь."
    # DOCX 3.0: абзац 3234
    "Мы с 9S встали в хвост и стали ждать, пока народ пройдёт внутрь."
    # DOCX 3.0: абзац 3235
    "Из открытых окон кухни потянуло чем-то жареным."
    # DOCX 3.0: абзац 3236
    ns_semyon "Похоже, котлеты."
    # DOCX 3.0: абзац 3237
    "9S принюхался."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3238
    ns_nines "Думаешь?"
    # DOCX 3.0: абзац 3239
    ns_semyon "Годы тренировок."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3240
    ns_nines "А по запаху можно определить, из чего они?"
    # DOCX 3.0: абзац 3241
    ns_semyon "Нет."
    # DOCX 3.0: абзац 3241
    ns_semyon "Это уже высший пилотаж, я туда пока не дорос."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3242
    "9S усмехнулся."
    # DOCX 3.0: абзац 3243
    "Очередь шла быстро, и через пару минут мы уже зашли внутрь."
    # DOCX служебная ремарка, абзац 3244: Переход: dissolve
    # DOCX служебная ремарка, абзац 3245: Фон: int_dining_hall_day — зал столовой «Совёнка», оживлённый обед (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 3246: Музыка: бодрая дневная тема столовой
    # DOCX служебная ремарка, абзац 3247: Амбиент: звон посуды, двигающиеся стулья, ровный гул голосов
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75)); ns_play_ambience('ambience_dining_hall_full')  # DOCX 3.0: абзац 3248
    "Я взял поднос и оценил добычу."
    # Entry cue moved before first interior description: hide ns_d1_nines
    # Entry cue moved before first interior description: $ renpy.with_statement(Dissolve(.55), always=True)
    # Entry cue moved before first interior description: hide ns_ed_frame
    # Entry cue moved before first interior description: $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    # Entry cue moved before first interior description: window auto
    # Entry cue moved before first interior description: $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX 3.0: абзац 3249
    "Тарелка горячего супа, картофельное пюре с котлетой и стакан компота."
    # DOCX 3.0: абзац 3250
    "Без изысков, но после утренней беготни — самое то."
    # DOCX 3.0: абзац 3251
    "От супа шёл пар, пахло свежим хлебом."
    # DOCX 3.0: абзац 3252
    "Вокруг гремели ложки, двигались стулья, кто-то перекрикивался через весь зал, требуя передать соль."
    # DOCX 3.0: абзац 3253
    "Обычный обеденный балаган, от которого у любого нормального человека через пять минут начинает болеть голова — но мне он почему-то даже нравился."
    # DOCX 3.0: абзац 3254
    "Значит, всё живое, всё работает как положено."
    # DOCX 3.0: абзац 3255
    "Старый опыт не подвёл."
    # DOCX 3.0: абзац 3256
    "9S забрал свой поднос и оглядел зал."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3257
    ns_nines "Семён, вон там два места свободны."
    # DOCX 3.0: абзац 3258
    "Я посмотрел туда, куда он кивнул."
    # DOCX служебная ремарка, абзац 3259: Спрайт: за небольшим столиком у окна сидит 2B (без папки и листа поручений, спокойно обедает)
    # DOCX 3.0: абзац 3260
    "За небольшим столиком у окна сидела 2B — уже с ложкой в руках."
    # DOCX 3.0: абзац 3261
    ns_semyon "Ну, пошли."
    # DOCX 3.0: абзац 3262
    "Мы подошли к её столику."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3263
    ns_nines "2B, можно к тебе?"
    # DOCX 3.0: абзац 3264
    "Она подняла голову."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3265
    ns_twob "Конечно."
    # DOCX 3.0: абзац 3266
    "Она сдвинула стакан в сторону, освобождая место для наших подносов."
    # DOCX 3.0: абзац 3267
    "Я сел напротив неё, 9S устроился рядом со мной."
    # DOCX 3.0: абзац 3268
    ns_semyon "Приятного аппетита."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3269
    ns_twob "Взаимно."
    # DOCX 3.0: абзац 3270
    "Я взялся за суп."
    # DOCX 3.0: абзац 3271
    "9S тем временем сразу повернулся к ней."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3272
    ns_nines "Кстати, я и приёмник починил!"
    # DOCX 3.0: абзац 3273
    "2B отложила вилку."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3274
    ns_twob "Тот, который ты вчера забрал из клуба?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3275
    ns_nines "Ага!"
    # DOCX 3.0: абзац 3275
    ns_nines "Оказалось, треснула пайка возле регулятора громкости."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3276
    ns_twob "Проверил после ремонта?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3277
    ns_nines "Конечно."
    # DOCX 3.0: абзац 3277
    ns_nines "Мы с Семёном ещё музыку слушали перед обедом."
    # DOCX 3.0: абзац 3278
    "2B перевела взгляд на меня."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3279
    ns_twob "Значит, уже обжились?"
    # DOCX 3.0: абзац 3280
    ns_semyon "Угу."
    # DOCX 3.0: абзац 3280
    ns_semyon "Теперь у нас в домике собственное радио."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3281
    ns_nines "Причём рабочее!"
    # DOCX 3.0: абзац 3282
    "Я глянул на соседа."
    # DOCX 3.0: абзац 3283
    ns_semyon "Да, важное уточнение."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3284
    "9S довольно улыбнулся и наконец взялся за суп."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3285
    "2B секунду посмотрела на нас обоих, потом вернулась к своей тарелке."
    # DOCX 3.0: абзац 3286
    "И тут я заметил одну простую вещь: рядом с её подносом не лежало никакого листка с поручениями."
    # DOCX 3.0: абзац 3288
    "Она просто сидела и обедала."
    # DOCX 3.0: абзац 3289
    ns_semyon "А ты уже закончила свой обход?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3290
    ns_twob "Да."
    # DOCX 3.0: абзац 3290
    ns_twob "Перед обедом передала командующей результаты."
    # DOCX 3.0: абзац 3291
    ns_semyon "И теперь отдыхаешь?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3292
    ns_twob "До двух часов у меня свободное время."
    # DOCX 3.0: абзац 3293
    "Надо же."
    # DOCX 3.0: абзац 3293
    "Оказывается, перерывы в её уставе всё-таки предусмотрены."
    # DOCX 3.0: абзац 3294
    "Я доел суп и придвинул тарелку с пюре."
    # DOCX 3.0: абзац 3295
    "9S тем временем отпил компот."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3296
    ns_nines "Сегодня вкуснее, чем вчера."
    # DOCX 3.0: абзац 3297
    ns_semyon "А вчера какой был?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3298
    ns_nines "Яблочный."
    # DOCX 3.0: абзац 3299
    "Я сделал глоток из своего стакана."
    # DOCX 3.0: абзац 3300
    ns_semyon "Так этот тоже яблочный."
    # DOCX 3.0: абзац 3301
    "9S внимательно уставился в свой стакан, проверяя собственные слова."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3302
    ns_nines "Зато яблок сегодня больше."
    # DOCX 3.0: абзац 3303
    "Я заглянул к себе."
    # DOCX 3.0: абзац 3304
    "На дне действительно плавало несколько разваренных долек."
    # DOCX 3.0: абзац 3305
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 3305
    ns_semyon "Аргумент засчитан."
    # DOCX 3.0: абзац 3306
    "2B тоже глянула на стакан 9S."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 3307
    ns_twob "Возможно, тебе просто зачерпнули гуще при раздаче."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3308
    "9S на мгновение задумался."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3309
    ns_nines "Тоже вариант."
    # DOCX 3.0: абзац 3310
    "Я положил вилку на край тарелки."
    # DOCX 3.0: абзац 3311
    ns_semyon "Господи, мы сейчас ещё статистику по компоту собирать начнём."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3312
    ns_nines "А ведь можно!"
    # DOCX 3.0: абзац 3313
    ns_semyon "Нет."
    # DOCX служебная ремарка, абзац 3314: Спрайт: 2B опускает взгляд к тарелке — уголки губ едва заметно приподнимаются
    # DOCX 3.0: абзац 3315
    "2B опустила глаза к своей тарелке, и на мгновение мне показалось, что она всё-таки улыбнулась."
    # DOCX 3.0: абзац 3316
    "Правда, когда она снова подняла голову, лицо было совершенно спокойным."
    # DOCX 3.0: абзац 3317
    # LIT31: redundant observation omitted.
    jump ns_ed_1_02178
