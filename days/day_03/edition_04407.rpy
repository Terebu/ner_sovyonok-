# -*- coding: utf-8 -*-
label ns_ed_3_04407:
    pass
    $ save_name = "D3-06A — Кому нужен человек"
    $ ns_d1_scene_name = "D3-06A — Кому нужен человек"
    $ ns_v611_scene = "D3-06A"
    # Музыкальный акцент: Укрытие после спасения: напряжённый разговор и осмотр выхода без подложки боя.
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
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg07_arch_cabinet_closed', transition=Dissolve(.75))
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    if ns_edition_route == 0:
        show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.5)
    elif ns_edition_route == 1:
        show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    elif ns_edition_route == 2:
        show ns_ed_a2 automata_idle_skeptical as ns_d1_a2 at ns_middle(0.84)
    elif ns_edition_route == 3:
        show ns_ed_sixo automata_shy_upset as ns_d1_sixo at ns_middle(0.84)
    elif ns_edition_route == 4:
        show ns_ed_twentyone automata_reserved_strict as ns_d1_twentyone at ns_middle(0.84)
    elif ns_edition_route == 5:
        show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.84)
    elif ns_edition_route == 6:
        show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
    elif ns_edition_route == 7:
        show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.84)
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_a2 as ns_d1_a2 at ns_middle(.5)
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_devola as ns_d1_devola at ns_middle(.5)
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_popola as ns_d1_popola at ns_middle(.5)
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_sixo as ns_d1_sixo at ns_middle(.5)
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twob') and not renpy.showing('ns_d1_white'):
        show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_d1_a2') and not renpy.showing('ns_d1_devola') and not renpy.showing('ns_d1_nines') and not renpy.showing('ns_d1_popola') and not renpy.showing('ns_d1_sixo') and not renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_d1_twob'):
        show ns_ed_white as ns_d1_white at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я стоял возле внутренней стены, стараясь окончательно отдышаться."
    "Левое запястье продолжало саднить."
    "Стоило немного повернуть кисть, как царапина снова напоминала о себе."
label ns_ed_3_04413:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04416
    "Правой рукой я придерживал платок, которым Попола прикрыла царапину."
    "Ткань пока оставалась на месте."
    "Я немного ослабил пальцы, убедился, что платок не сползает, и снова прижал его к запястью."
label ns_ed_3_04416:
    pass
    "С улицы доносились тяжёлые металлические шаги."
    "Однако теперь удары следовали не через равные промежутки."
    "Иногда между ними проходило несколько секунд, иногда они звучали практически одновременно."
    "Я прислушался."
    "Один удар."
    "Следом ещё два, почти без паузы."
    "Похоже, та машина была уже не одна."
    "Мне совершенно не хотелось проверять это лично."
label ns_ed_3_04421:
    pass
    if not (ns_edition_route == 0):
        jump ns_ed_3_04432
    "Из бокового прохода донёсся торопливый топот."
    "2B резко повернулась на звук."
    "Я невольно прижался к стене."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "2B!"
    ns_nines "Это я!"
    "Из-за выступа стены показался беловолосый парень."
    "Он остановился, заметив меня."
    $ ns_reveal_name('nines')
    ns_nines "Семён!"
    ns_nines "Нашли всё-таки!"
    ns_semyon "Девятка?!"
    "Я уже собирался подойти к нему, когда 2B указала на улицу."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Тише."
    ns_twob "Они ещё здесь."
    "Девятка тут же понизил голос."
    ns_nines "Извини."
    "Он приблизился ко мне, а 2B вернулась к краю арки."
    "Я с удивлением посмотрел на соседа."
    "Ещё одного знакомого человека здесь я точно не ожидал встретить."
    jump ns_ed_3_04457
label ns_ed_3_04432:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_04444
    "Со стороны бокового прохода послышались шаги."
    "Девятка повернулся на звук."
    $ ns_reveal_name('twob')
    # Оклик 2B из бокового прохода; её видимый вход описан ниже.
    ns_twob "9S?"
    $ ns_reveal_name('nines')
    ns_nines "Здесь!"
    ns_nines "Семён со мной!"
    "Из прохода вышла 2B."
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Увидев меня возле стены, она остановилась."
    $ ns_reveal_name('twob')
    ns_twob "Цел?"
    ns_semyon "Почти."
    ns_semyon "Запястье поцарапал."
    "Я немного приподнял левую руку."
    "Девушка посмотрела на неё, затем перевела взгляд на выход."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Пока оставайтесь внутри."
    "Она направилась к краю арки."
    "Я проводил её взглядом."
    ns_semyon "Девятка…"
    "Сосед повернулся ко мне."
    "Однако вопрос, который я собирался задать, так и остался невысказанным."
    jump ns_ed_3_04457
label ns_ed_3_04444:
    pass
    if not (ns_edition_route not in (0, 1)):
        jump ns_ed_3_04457
    "Из бокового прохода донеслись быстрые шаги."
    $ ns_reveal_name('twob')
    # Голос за углом; спрайты приходят вместе в следующем видимом действии.
    ns_twob "9S, сюда."
    "Я повернулся на знакомый голос."
    "Из-за угла появилась 2B, а следом за ней — Девятка."
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Оба остановились, увидев меня возле стены."
    $ ns_reveal_name('nines')
    ns_nines "Семён!"
    "Он поспешил ко мне."
    ns_semyon "Вы тоже здесь?!"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Потом поговорим."
    "Она указала на боковой проход, из которого они только что вышли."
    $ ns_reveal_name('twob')
    ns_twob "Мы обошли перекрёсток через соседнее здание."
    ns_twob "Там пока свободно."
    "После этого девушка направилась к краю арки."
    "Девятка остался возле меня."
label ns_ed_3_04457:
    pass
    if ns_edition_route == 2:
        show ns_ed_a2 as ns_d1_a2 at ns_middle(.84)
    elif ns_edition_route == 3:
        show ns_ed_sixo as ns_d1_sixo at ns_middle(.84)
    elif ns_edition_route == 4:
        show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.84)
    elif ns_edition_route == 5:
        show ns_ed_white as ns_d1_white at ns_middle(.84)
    elif ns_edition_route == 6:
        show ns_ed_devola as ns_d1_devola at ns_middle(.84)
    elif ns_edition_route == 7:
        show ns_ed_popola as ns_d1_popola at ns_middle(.84)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я посмотрел на обоих."
    "На Девятке была чёрная куртка с высоким воротником, а 2B вместо пионерской формы носила чёрное платье."
    "Да что же с вашей одеждой сегодня происходит?"
    ns_semyon "Вы…"
    "2B подняла руку, призывая нас соблюдать тишину."
    "Я замолчал."
    "Снаружи раздалось несколько тяжёлых металлических шагов."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    "Девушка осторожно выглянула из-за стены."
    "Некоторое время она наблюдала за улицей."
    $ ns_reveal_name('twob')
    ns_twob "Остановились."
    "Я придвинулся ближе, но остался за её спиной."
    "Через край арки удалось разглядеть часть улицы."
    "Возле перекрёстка теперь стояли три машины."
    "Одна из них выглядела в точности как та, которую я встретил первой."
    "Две другие отличались размерами и формой корпуса."
    "Я не мог с уверенностью сказать, какая из них преследовала меня до самого укрытия."
    "Издалека они казались достаточно похожими, несмотря на различия."
    "Ни одна не двигалась."
    "Однако уходить они тоже, судя по всему, не собирались."
    ns_edition_voice_1 "Человек…"
    "Я вздрогнул."
    "Через несколько секунд другая повторила то же слово."
    ns_edition_voice_1 "Человек…"
    "Я отступил от края арки."
    ns_semyon "Чего им от меня надо?"
    "2B продолжала наблюдать за улицей."
    $ ns_reveal_name('twob')
    ns_twob "Пока не знаю."
    ns_twob "Не показывайся им."
    "От такого ответа спокойнее мне, разумеется, не стало."
    "Впрочем, расспрашивать каждую из этих штуковин о её намерениях я тоже не собирался."
    "Позади раздался металлический щелчок."
    "Я резко обернулся."
    "К счастью, звук исходил не от очередной машины."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка стоял возле встроенного в стену металлического шкафа, на который я до этого даже не обратил внимания."
    show ns_d1_bg v611_ext_ns_d3_bg07_arch_cabinet_open
    $ renpy.with_statement(Dissolve(.75), always=True)
    "Его дверца была приоткрыта, а внутри горел небольшой жёлтый огонёк."
    "На фоне покрытых пылью бетонных стен этот огонёк выглядел довольно странно."
    "Всё вокруг казалось заброшенным уже много лет."
    "Даже от самого шкафа пахло старым металлом и чем-то напоминавшим машинное масло."
    "А внутри, оказывается, до сих пор что-то работало."
    ns_semyon "Что там?"
    $ ns_reveal_name('nines')
    ns_nines "Подожди секунду."
    "Он осторожно приоткрыл дверцу шире."
    "Внутри обнаружилось несколько тёмных панелей, соединённых с уходившими в стену деталями."
    "Девятка наклонился, рассматривая содержимое."
    "Я подошёл ближе."
    "Возле одной из панелей находилась тонкая металлическая пластинка со светлой полоской по краю."
    "Я невольно подался вперёд."
    ns_semyon "Слушай, а это не похоже на то, что мы вчера нашли?"
    "Девятка посмотрел на указанную мной деталь."
    $ ns_reveal_name('nines')
    ns_nines "Похоже."
    ns_nines "Но это другая."
    ns_semyon "Наша ведь у Белой осталась?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Здесь она часть самого шкафа."
    "Я присмотрелся внимательнее."
    "Действительно, пластинка была закреплена внутри, а часть её краёв скрывалась за соседними деталями."
    "Вытаскивать её, как вчера из-под сосны, вряд ли стоило."
    "Внутри шкафа снова что-то щёлкнуло."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    "Жёлтый огонёк на мгновение погас и загорелся снова."
    ns_edition_voice_1 "Человек…"
    "Голос донёсся с улицы."
    "Я повернулся к выходу."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Через край арки было видно, как одна из машин подняла голову."
    "Остальные оставались неподвижными."
    ns_semyon "Девятка, подожди."
    "Он оторвался от шкафа."
    $ ns_reveal_name('nines')
    ns_nines "Что?"
    "Я указал на жёлтый огонёк."
    ns_semyon "Сейчас ещё раз посмотри."
    "Мы замолчали."
    "Прошло несколько секунд."
    "Щелчок."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    "Огонёк снова мигнул."
    "Почти одновременно с этим снаружи раздался знакомый голос."
    ns_edition_voice_1 "Человек…"
    "Я посмотрел на Девятку."
    ns_semyon "Вот."
    ns_semyon "Опять."
    "Он повернулся к 2B."
    $ ns_reveal_name('nines')
    ns_nines "Они каждый раз реагируют?"
    "2B осторожно выглянула из-за стены."
    $ ns_reveal_name('twob')
    ns_twob "Одна поворачивает голову."
    ns_twob "Остальные стоят."
    "Девятка перевёл взгляд на шкаф."
    $ ns_reveal_name('nines')
    ns_nines "Интересно…"
    ns_semyon "Мне уже не очень."
    "Он придвинулся к открытой дверце и продолжил осмотр."
    "Я же остался рядом."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Наконец Девятка достал из внутреннего кармана куртки небольшой прибор с экраном и ремешком."
    "Я с интересом посмотрел на него."
    ns_semyon "А это ещё что?"
    ns_nines "Сейчас, Семён."
    "Он поднёс прибор к панели."
    "На экране появились две короткие строки."
    "Девятка нажал кнопку сбоку и дождался сигнала."
    "Затем снова посмотрел на содержимое шкафа."
    ns_semyon "Уже что-то нашёл?"
    $ ns_reveal_name('nines')
    ns_nines "Сохранил короткие сигналы и ответы на запросы."
    ns_nines "Дома посмотрим."
    ns_nines "Пока ищу, как отсюда выбраться."
    "Дома."
    "Мне понравилось, что он употребил именно это слово."
    "Хотелось верить, что имеется в виду наш домик, а не одна из многочисленных развалин, среди которых мы сейчас находились."
    "В ожидании очередного щелчка я невольно вспомнил нашу утреннюю прогулку за спортивной площадкой."
    "Там мы тоже слышали короткий повторяющийся звук, источник которого так и не смогли определить."
    "Только сейчас он раздавался буквально передо мной."
    "И каждый раз после него какая-нибудь машина снаружи произносила одно и то же слово."
    "Человек."
    "Почему именно это слово?"
    "Я посмотрел на Девятку."
    "Он, судя по всему, был слишком занят, чтобы отвлекать его подобными вопросами."
    "Девятка провёл пальцем вдоль внутреннего края шкафа и остановился возле небольшой панели."
    "На ней проступили несколько светящихся обозначений."
    "Я наклонился, пытаясь понять, что именно он рассматривает."
    "Часть символов была совершенно непонятной, однако среди остальных я различил схематичное изображение двух участков дороги."
    "Один находился внутри светлого прямоугольника, второй — за его пределами."
    "Между ними проходила тонкая линия."
    "Снова щёлкнуло."
    "Вместе с жёлтым огоньком мигнула одна из линий на схеме."
    "В тот же момент за дальним выступом стены на асфальт легла полоска тёплого света."
    "На её краю мелькнула тень веток."
    "Я резко повернул голову."
    "Свет исчез."
    "Там снова был прежний серый проход."
    "Несколько мгновений я смотрел на то место, пытаясь убедиться, что мне не показалось."
    ns_semyon "Видел?"
    ns_semyon "Там свет был."
    ns_semyon "Как от нашего фонаря."
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "И линия на схеме меняется в тот же момент."
    "Я снова посмотрел на панель."
    "Девятка проследил пальцем от прямоугольника к мерцающей линии."
    $ ns_reveal_name('nines')
    ns_nines "Кажется, начинаю понимать."
    ns_semyon "Что именно?"
    "Он указал на прямоугольник."
    $ ns_reveal_name('nines')
    ns_nines "Похоже, этот узел удерживает здесь определённый участок дороги."
    ns_nines "Не весь город, а только небольшую область."
    "Я нахмурился."
    ns_semyon "Удерживает в каком смысле?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('automata_thinking_thoughtful',):
        show ns_ed_nines automata_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка задумался, подбирая слова."
    $ ns_reveal_name('nines')
    ns_nines "Возможно, именно поэтому обычная лагерная дорожка привела тебя сюда."
    ns_nines "Но пока я не уверен."
    "Я перевёл взгляд с панели на проход за дальним выступом стены."
    ns_semyon "А обратно она привести может?"
    "Девятка посмотрел на другую часть панели."
    $ ns_reveal_name('nines')
    ns_nines "На схеме линия возвращается ко второму участку, когда поддержка отключена."
    ns_nines "Возможно, проход останется открыт ненадолго."
    ns_nines "Нужно успеть выйти."
    ns_semyon "То есть мы сможем вернуться?"
    $ ns_reveal_name('nines')
    ns_nines "Надеюсь."
    ns_nines "Судя по тому, что здесь отображается, такая возможность есть."
    "Он не выглядел настолько уверенным, насколько мне хотелось бы."
    "Однако впервые с момента моего появления в этом городе речь шла не просто о том, чтобы куда-нибудь убежать."
    "Мы действительно могли отсюда выбраться."
    $ ns_reveal_name('twob')
    ns_twob "Где именно должен открыться проход?"
    "Девятка указал на внутреннюю часть арки."
    $ ns_reveal_name('nines')
    ns_nines "За дальним выступом стены."
    ns_nines "Линия ведёт туда, где только что появился свет."
    "Я посмотрел в указанную сторону."
    "Теперь там опять был только потрескавшийся асфальт, уходивший в глубину прохода."
    "Ни деревьев, ни фонаря."
    "Хотелось верить, что Девятка правильно прочитал схему."
    ns_semyon "И мы просто туда пойдём?"
    $ ns_reveal_name('nines')
    ns_nines "Если всё получится — да."
    "2B отошла от края арки настолько, чтобы посмотреть на указанное место."
    $ ns_reveal_name('twob')
    ns_twob "Тогда сначала освободим дорогу."
    ns_twob "Никто не должен задержаться возле выхода."
label ns_ed_3_04570:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_04574
    "A2 вернулась к краю стены, откуда был виден проход с оградой."
    show ns_ed_a2 automata_idle_skeptical as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "С той стороны я посмотрю."
    ns_a2 "Если пролезет — скажу."
    "2B кивнула ей и осталась следить за перекрёстком."
    "Я посмотрел на дальний выступ стены."
    "Теперь хотя бы не придётся одновременно следить за обоими подходами."
    jump ns_ed_3_04590
label ns_ed_3_04574:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_04578
    "6O подошла к дальнему выступу и носком обуви отвела к стене небольшой обломок."
    show ns_ed_sixo automata_shy_upset as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Здесь ещё под ногами мешает."
    ns_sixo "Семён, давай уберём, пока Девятка занят."
    "Я кивнул и подошёл к ней."
    "Девушка наклонилась, отодвинула несколько камней и посмотрела на освободившийся участок асфальта."
    ns_sixo "Вот здесь ещё."
    "Я последовал за ней."
    jump ns_ed_3_04590
label ns_ed_3_04578:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_04582
    "21O остановилась у края намеченного прохода, не выходя из укрытия."
    show ns_ed_twentyone automata_reserved_strict as ns_d1_twentyone at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Если свет появится снова, отсюда будет видно."
    ns_twentyone "Я останусь здесь и скажу вам."
    ns_nines "Спасибо!"
    "Он вновь наклонился к панели."
    "Девушка немного сместилась, чтобы видеть пространство за выступом стены."
    jump ns_ed_3_04590
label ns_ed_3_04582:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04586
    $ ns_reveal_name('white')
    "Белая посмотрела на шкаф, затем на дальний проход."
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_white "2B, следи за улицей."
    ns_white "Девятка, сначала проход."
    ns_white "Сам шкаф пока больше не разбираем."
    $ ns_reveal_name('twob')
    ns_twob "Вас поняла."
    "Белая отошла от входа и встала так, чтобы видеть нас с Девяткой."
    jump ns_ed_3_04590
label ns_ed_3_04586:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_04590
    "Девола наклонилась, освободила краешек дороги от мелких обломков и выпрямилась возле стены."
    show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Всё-таки опять проход расчищаем."
    ns_devola "Ладно, зато теперь хотя бы знаем, зачем."
    "Я невольно усмехнулся и отодвинул носком оставшуюся бетонную крошку."
label ns_ed_3_04590:
    pass
    "Я посмотрел под ноги."
    "На пути к дальнему выступу лежало ещё несколько небольших обломков."
    "Подтолкнув их носком ботинка к стене, я освободил середину прохода."
    "Наклоняться и поднимать каждый камень руками было бы довольно неудобно."
    "Да и времени на это, судя по всему, у нас не так много."
    "2B прошла по расчищенному участку, внимательно посмотрела под ноги и вернулась к входу."
    $ ns_reveal_name('twob')
    ns_twob "Здесь пройти можно."
    "Я отошёл к шкафу."
    "Девятка тем временем пытался открыть внутреннюю створку."
    "Стоило ему убрать руку, как та сразу начинала возвращаться в прежнее положение."
    "Он успел придержать её локтем."
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 6:
        show ns_ed_devola automata_idle_serious as ns_d1_devola at ns_middle(0.84)
        $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Неудобно…"
    ns_semyon "Помочь?"
    "Девятка посмотрел на моё запястье."
    $ ns_reveal_name('nines')
    ns_nines "Только правой рукой."
    ns_nines "Левую лучше не нагружай."
    "Я подошёл ближе."
label ns_ed_3_04604:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04608
    "Попола придержала моё предплечье и поправила платок."
    hide ns_d1_twob
    hide ns_d1_devola
    hide ns_d1_nines
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Я концы свяжу, чтобы не сползал."
    ns_popola "Так правую руку освободишь."
    "Я кивнул."
    "Она закрепила ткань свободным узлом и отпустила мою руку."
    "Я осторожно убрал правую ладонь."
    "Платок остался на месте."
    ns_semyon "Спасибо."
    ns_popola "Пожалуйста."
    ns_popola "Только запястьем никуда не упирайся."
label ns_ed_3_04608:
    pass
    "Девятка показал на широкий край внутренней створки."
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.28)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Вот здесь."
    ns_nines "Только пальцы внутрь не просовывай."
    "Я приложил правую ладонь к металлической поверхности."
    "Когда сосед убрал локоть, створка сразу надавила мне на руку."
    "Пришлось переставить ноги и упереться сильнее."
    ns_semyon "Пружинит, зараза."
    $ ns_reveal_name('nines')
    ns_nines "Удержишь?"
    "Я немного изменил положение ладони."
    "Так оказалось значительно удобнее."
    ns_semyon "Да."
    ns_semyon "Только недолго."
    $ ns_reveal_name('nines')
    ns_nines "Этого должно хватить."
    "Он наклонился к открывшейся части шкафа."
    "Я продолжал удерживать створку, стараясь не помогать себе повреждённой рукой."
    show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Семён, когда 9S скажет отпустить, сразу отходи к проходу."
    ns_semyon "Понял."
    "Снаружи снова послышалось знакомое слово."
    ns_edition_voice_1 "Человек…"
    "На этот раз голос звучал ближе."
    "2B осторожно выглянула из-за края арки."
    "Я посмотрел на Девятку."
    "Он несколько раз перевёл взгляд с прибора на светящуюся панель."
    $ ns_reveal_name('nines')
    ns_nines "Погоди…"
    ns_semyon "Что ещё?"
    "Девятка приблизил лицо к панели."
    "На её поверхности появилась короткая строка, которую я смог прочитать даже со своего места."
    show ns_ed_cg ed3_d3cg_12_cabinet_name as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "«Совёнок»."
    "Я моргнул."
    "Ниже находилось ещё несколько обозначений."
    "Среди них было моё имя."
    "Семён."
    "Я невольно ослабил давление на створку."
    "Она тут же начала закрываться."
    $ ns_reveal_name('nines')
    ns_nines "Держи!"
    "Я снова прижал её ладонью."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    ns_semyon "Девятка…"
    ns_semyon "Там моё имя."
    $ ns_reveal_name('nines')
    ns_nines "Вижу."
    "Он несколько секунд рассматривал запись."
    ns_semyon "Откуда оно здесь?"
    $ ns_reveal_name('nines')
    ns_nines "Не знаю."
    "Я ещё раз прочитал надпись."
    "Нет, не показалось."
    "Название лагеря и моё собственное имя."
    "Здесь."
    "В каком-то металлическом шкафу посреди разрушенного города."
    "Девятка попытался открыть следующую строку, однако изображение на панели на мгновение поблекло."
    "Он остановился."
    $ ns_reveal_name('nines')
    ns_nines "Здесь сохранилась какая-то старая запись."
    ns_nines "О лагере и о тебе."
    ns_semyon "Старая?"
    $ ns_reveal_name('nines')
    ns_nines "Так она обозначена."
    ns_nines "Больше пока ничего сказать не могу."
    "Я продолжал смотреть на панель."
    "Сколько раз за последние дни мне хотелось найти хоть что-нибудь, способное объяснить происходящее?"
    "Хотя бы какую-нибудь запись, которую можно прочитать."
    "И вот теперь такая запись находилась буквально передо мной."
    $ ns_reveal_name('nines')
    ns_nines "Возможно, я смогу сохранить её до отключения узла."
    ns_semyon "А потом посмотреть?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Уже в лагере, спокойно."
    ns_nines "Если получится её забрать."
    "Со стороны улицы донёсся очередной металлический удар."
    "2B повернулась к нам."
    $ ns_reveal_name('twob')
    ns_twob "Сколько времени понадобится?"
    "Девятка посмотрел на панель."
    $ ns_reveal_name('nines')
    ns_nines "Не знаю точно."
    ns_nines "Могу попробовать один раз."
    $ ns_reveal_name('twob')
    ns_twob "Повторять не будем."
    ns_twob "Одна короткая попытка, и сразу уходим."
label ns_ed_3_04662:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04665
    hide ns_d1_popola
    hide ns_d1_nines
    hide ns_d1_twob
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    "Белая посмотрела в сторону входа."
    ns_white "Согласна."
    ns_white "Если не получится сразу, уходим."
    ns_white "Семён, ты услышал?"
    "Я кивнул."
    ns_semyon "Да."
label ns_ed_3_04665:
    pass
    "Девятка повернулся ко мне."
    show ns_ed_white automata_reserved_strict as ns_d1_white at ns_middle(0.28)
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Семён, решай."
    ns_nines "Можем попробовать сохранить запись, а можем отключить всё сейчас."
    "Я посмотрел на свою правую ладонь, которой продолжал удерживать створку."
    "Пальцы уже начинали уставать."
    "Затем снова на панель."
    "Моё имя по-прежнему оставалось там."
    "За спиной, со стороны улицы, раздался очередной щелчок металлических сочленений."
    ns_edition_voice_1 "Человек…"
    "Я вздрогнул."
    "Девятка ждал моего ответа."
    "Мне хотелось узнать, почему в этом месте вообще существовала запись обо мне."
    "Почему здесь было название лагеря."
    "И что ещё скрывалось за этими несколькими строками."
    "Но ещё сильнее хотелось вернуться домой."
label ns_ed_3_04675:
    pass
    menu:
        "Дать Девятке одну попытку":
            jump ns_ed_3_04682
        "Не задерживаться, закрыть сейчас":
            jump ns_ed_3_04704
    jump ns_ed_3_04678
