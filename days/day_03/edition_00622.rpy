# -*- coding: utf-8 -*-
label ns_ed_3_00622:
    pass
    $ save_name = "D3-02A — В проходе не стоять"
    $ ns_d1_scene_name = "D3-02A — В проходе не стоять"
    $ ns_v611_scene = "D3-02A"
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
    $ ns_play_music('so_good_to_be_careless', fadein=1.5)
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я уже собирался уходить, когда со стороны первого ряда меня окликнула A2."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Семён, тот стул у стены твой?"
    "Я обернулся и указал на принесённый стул."
    ns_semyon "Да."
    ns_semyon "Сказали, дополнительные места нужны."
    "Возле A2 пионер как раз ставил второй перед скамейками."
    $ ns_reveal_name('a2')
    ns_a2 "Только не сюда."
    ns_a2 "Вчера уже весь проход заставили."
    "Парень подхватил стул обратно и остановился, ожидая указаний."
    "Со стороны аллеи появилась 2B."
    "Она подошла к первому ряду и остановилась возле нас."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Что здесь?"
    "A2 указала на стулья."
    $ ns_reveal_name('a2')
    ns_a2 "Осталось решить, куда дополнительные стулья."
    ns_a2 "Проход второй раз заставлять не хочется."
    "2B прошла вдоль первого ряда, оценивая оставшееся пространство."
    "Затем посмотрела на пионера."
    $ ns_reveal_name('twob')
    ns_twob "Пока уберите их к стене."
    ns_twob "Когда определимся с расположением оборудования, расставим остальные."
    ns_edition_voice_2 "Хорошо."
    "Он взял ближайший стул и понёс его к боковой части сцены."
    "Я подхватил ещё один стул и отнёс вслед за ним."
    "Один стул, говоришь?"
    "Ладно."
    "Пока без списка."
    "Когда мы освободили пространство перед первым рядом, со стороны сцены появился 9S."
    "В руках он держал свёрнутый провод."
    "За ним шёл пионер, нёсший небольшую колонку."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Сюда поставь, пожалуйста."
    ns_nines "Возле края сцены."
    "Парень осторожно опустил колонку на доски."
    "9S положил провод рядом и осмотрел расстояние до боковой части эстрады."
    "Я подошёл к Девятке и кивнул на колонку."
    ns_semyon "Звук для чтений проверяете?"
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "С последних рядов иначе может быть плохо слышно."
    "Он кивнул на колонку."
    $ ns_reveal_name('nines')
    ns_nines "Только сначала нужно провод уложить."
    ns_nines "После обеда принесу микрофон и послушаем."
    "Размотав часть провода, он оставил один конец возле колонки, а другой протянул вдоль края сцены."
    "Я отошёл в сторону, чтобы не мешать ему работать."
    "A2 помогала пионерам выровнять сдвинутую скамейку, а 2B проверяла боковой проход."
    $ ns_reveal_name('twob')
    ns_twob "Семён, пронеси следующий стул здесь."
    ns_twob "Посмотрим, удобно ли будет проходить к сцене."
    "Я взял стул у стены и направился между крайним рядом и ступеньками."
    "Места хватало, однако поперёк прохода лежал провод."
    "Я уже приподнял ногу, когда 2B остановила меня."
    $ ns_reveal_name('twob')
    ns_twob "Стой."
    ns_twob "Со стулом его плохо видно?"
    "Я опустил ногу и посмотрел вниз."
    ns_semyon "Ага."
    ns_semyon "Чуть не наступил."
    $ ns_reveal_name('twob')
    ns_twob "Вечером здесь пойдут зрители."
    ns_twob "Провод нужно убрать с дороги."
    "9S выглянул из-за края сцены."
    $ ns_reveal_name('nines')
    ns_nines "Что случилось?"
    "2B указала на провод."
    $ ns_reveal_name('twob')
    ns_twob "Его нельзя оставлять поперёк прохода."
    "9S спустился со сцены и посмотрел, где тот лежал."
    $ ns_reveal_name('nines')
    ns_nines "А, понял."
    ns_nines "Я пока только проверял, хватит ли длины."
    "Он проследил взглядом вдоль стены."
    $ ns_reveal_name('nines')
    ns_nines "Можно провести с другой стороны."
    ns_nines "Тогда здесь вообще ничего не будет."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Проверь этот вариант."
    "Я отступил обратно и поставил стул возле стены."
    "9S принялся собирать размотанный провод."
    "Пока 9S менял расположение провода, A2 вместе с пионерами закончила выравнивать скамейки."
    "Со стороны аллеи показалась 21O."
    "Подойдя к эстраде, она остановилась возле 2B."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Уже начали с оборудованием?"
    "2B указала на 9S, который как раз подбирал другой путь для провода."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Проверяем расположение."
    ns_twob "Когда планируешь начать чтения?"
    "21O посмотрела на принесённый с собой лист."
    $ ns_reveal_name('twentyone')
    ns_twentyone "После ужина."
    ns_twentyone "Сначала небольшое чтение, затем музыкальная часть."
    ns_twentyone "Между ними оставим время, чтобы сменить участников и убрать книги со сцены."
    "Я подошёл ближе."
    ns_semyon "А что читать будете?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Несколько коротких произведений."
    ns_twentyone "Я ещё собираю книги, которые предложили сами участники."
    "Она посмотрела на зрительские ряды."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Возможно, кому-нибудь захочется прочитать что-то своё."
    "A2, стоявшая неподалёку, покосилась на неё."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Меня только не записывайте."
    "21O повернулась к ней."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Ты собиралась участвовать?"
    $ ns_reveal_name('a2')
    ns_a2 "Нет."
    ns_a2 "Я скамейки пришла двигать."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда и записывать тебя некуда."
    "A2 удовлетворённо усмехнулась."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Вот и прекрасно."
    ns_semyon "А я уже представлял, как ты выразительно читаешь стихи перед всем лагерем."
    $ ns_reveal_name('a2')
    ns_a2 "Продолжай представлять."
    ns_a2 "Только молча."
    "Я рассмеялся."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "21O сложила лист и обратилась к 9S."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Стол под навесом освободил?"
    "Он поднял голову."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Можешь приносить книги."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "После обеда займусь этим."
    "Она ещё раз осмотрела сцену."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А два стула для читающих здесь будут?"
    "2B указала на стулья, которые мы вчера оставили за сценой."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Уже есть."
    ns_twob "Остальные распределим между зрителями, если понадобится."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда больше ничего не нужно."
    ns_twentyone "Спасибо."
    "Она направилась обратно в сторону библиотеки."
    "Книги можно будет взять прямо здесь."
    "Интересно, что выберут остальные."
    "К тому времени, когда 9S закончил примерять новое расположение провода, я успел убрать ещё два стула к боковой стене."
    "A2 помогла остальным выровнять последние скамейки и теперь стояла возле дальнего ряда, отряхивая ладони."
    "2B прошла между зрительскими местами и остановилась возле ступенек."
    $ ns_reveal_name('twob')
    ns_twob "Так."
    ns_twob "Здесь уже можно пройти."
    $ ns_reveal_name('twob')
    ns_twob "С проводом что?"
    "Он показал на участок вдоль боковой стены."
    $ ns_reveal_name('nines')
    ns_nines "Длины хватает."
    ns_nines "Только нужно окончательно уложить его, чтобы он нигде не выступал."
    "Я подошёл к двум оставшимся стульям."
    "Они стояли в стороне от зрительских рядов, возле того участка, где 9S ещё работал с проводом."
    ns_semyon "Эти тоже убрать?"
    $ ns_reveal_name('nines')
    ns_nines "Пока оставь."
    ns_nines "Мне сначала провод нужно закончить укладывать."
    ns_nines "Иначе опять придётся через него что-нибудь переносить."
    "Я отпустил спинку стула."
    ns_semyon "Хорошо."
    ns_semyon "Тогда сначала ты."
    "A2 оглядела площадку."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Со скамейками всё?"
    "2B проверила последний ряд."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Больше двигать не нужно."
    $ ns_reveal_name('a2')
    ns_a2 "Отлично."
    ns_a2 "Тогда я свободна."
    "Она поправила рукав рубашки и направилась к выходу с площадки."
    $ ns_reveal_name('a2')
    ns_a2 "Увидимся за обедом."
    ns_semyon "Давай."
    "Я проводил её взглядом и вернулся к боковой части сцены."
    "До обеда оставалось не так много времени."
label ns_ed_3_00737:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00755
    "9S присел возле стены и расправил оставшийся участок провода."
    "Я посмотрел на два стула."
    ns_semyon "Тебе ещё долго с ним возиться?"
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Сейчас уложу, но проверять оборудование лучше уже после обеда."
    ns_nines "Нужно кое-что из мастерской принести."
    "Он поднялся и посмотрел на оставшиеся стулья."
    $ ns_reveal_name('nines')
    ns_nines "Их тогда тоже после обеда уберём."
    ns_nines "Здесь они пока проход не загораживают."
    "2B подошла к нам."
    "Осмотрев стулья, она убедилась, что те стоят за пределами зрительского прохода."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Только оставьте их здесь, пока не закончите с проводом."
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_semyon "Ты после обеда сразу сюда вернёшься?"
    $ ns_reveal_name('nines')
    ns_nines "Сначала в мастерскую загляну."
    ns_nines "Потом сюда."
    "Он убрал оставшуюся свободную часть провода к краю сцены."
    $ ns_reveal_name('nines')
    ns_nines "Если захочешь, можешь помочь."
    ns_nines "Вдвоём быстрее проверим, удобно ли всё расположено."
    ns_semyon "Посмотрим после обеда."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо!"
    "Я оставил оба стула на месте."
    jump ns_ed_3_00772
label ns_ed_3_00755:
    pass
    if not (True):
        jump ns_ed_3_00772
    "9S расправил провод вдоль стены и убрал лишнюю длину возле колонки."
    "Затем прошёл по краю сцены, проверяя, не выступает ли где-нибудь провод в проход."
    $ ns_reveal_name('nines')
    ns_nines "Всё."
    ns_nines "Теперь можно переносить."
    "Я взял первый из оставшихся стульев."
    "9S отошёл от стены, освобождая мне дорогу."
    "Обойдя ступеньки, я поставил стул рядом с остальными и вернулся за вторым."
    "На этот раз уже ничто не мешало пройти."
    "Поставив последний стул, я обернулся к 2B."
    ns_semyon "Всё."
    ns_semyon "И провод под ногами больше не лежит."
    $ ns_reveal_name('twob')
    ns_twob "Вижу."
    ns_twob "Спасибо."
    "9S посмотрел на провод."
    $ ns_reveal_name('nines')
    ns_nines "Оборудование после обеда проверю."
    ns_nines "Пока хотя бы с расположением определились."
    ns_semyon "Тогда моя часть работы закончена?"
    "2B оглядела площадку."
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Спасибо за помощь."
    "Ни одного посреди прохода больше не осталось."
label ns_ed_3_00772:
    pass
    "Со стороны площади донёсся горн."
    "Я поднял голову."
    ns_semyon "О, обед!"
    "9S посмотрел на часы."
    $ ns_reveal_name('nines')
    ns_nines "Уже?"
    ns_semyon "Не знаю, как ты, а я намерен сегодня посетить все приёмы пищи."
    "Он рассмеялся и направился вместе со мной к выходу."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "За обедом я с особым удовольствием обнаружил, что никто не собирается просить меня что-нибудь перенести, проверить или переписать."
    "Мы с 9S спокойно поели, после чего отнесли посуду и вышли из столовой."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "9S направился в мастерскую, а я решил вернуться к эстраде."
    "По дороге оставалось достаточно времени подумать, чем заняться до следующего общего мероприятия."
label ns_ed_3_00786:
    pass
    if not (ns_edition_route == 0):
        jump ns_ed_3_00789
    "Мне вспомнилось, как внимательно 2B сегодня проверяла зрительские проходы."
    "Она наверняка уже закончила основную подготовку."
    "Можно будет узнать, появились ли у неё наконец свободные минуты."
    jump ns_ed_3_00813
label ns_ed_3_00789:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00793
    "Девятка ещё собирался вернуться к оборудованию."
    "Да и два оставленных возле сцены стула никуда сами собой не денутся."
    "Возможно, стоит остаться поблизости и посмотреть, понадобится ли ему помощь."
    jump ns_ed_3_00813
label ns_ed_3_00793:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_00796
    "A2 сегодня ушла практически сразу, как закончила со скамейками."
    "Интересно, чем она теперь собирается заниматься?"
    "Вчера на спортивной площадке мы вполне неплохо провели время."
    jump ns_ed_3_00813
label ns_ed_3_00796:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_00800
    "Я вспомнил о цветах."
    "6O вчера довольно долго занималась оформлением сцены, а сегодня у неё наверняка снова появились какие-нибудь дела возле клумб."
    "Можно будет заглянуть к ней."
    jump ns_ed_3_00813
label ns_ed_3_00800:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_00803
    "Сегодня 21O собиралась заняться книгами для вечерних чтений."
    "Мне стало интересно, что именно она выбрала."
    "Заодно можно будет посмотреть, чем ей помочь, если понадобится."
    jump ns_ed_3_00813
label ns_ed_3_00803:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_00806
    "После утренней прогулки Белой наверняка пришлось заниматься дополнительными делами."
    "Вчера мы вполне неплохо поговорили у неё в домике."
    "Возможно, сегодня ещё представится возможность увидеться в более спокойной обстановке."
    jump ns_ed_3_00813
label ns_ed_3_00806:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_00810
    "Сегодня вечером снова будет музыка."
    "Я вспомнил тетрадь Деволы и то, с каким интересом она перебирала собственные записи."
    "Можно будет узнать, чем она сегодня занимается."
    jump ns_ed_3_00813
label ns_ed_3_00810:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_00813
    "Вчера Попола приглашала меня снова помочь ей, если окажусь возле волейбольной площадки."
    "Интересно, собирается ли она сегодня играть?"
label ns_ed_3_00813:
    pass
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Добравшись до эстрады, я остановился возле крайнего зрительского ряда."
    "После утренней работы площадка выглядела вполне прилично."
    "До вечера было ещё далеко."
    "Работу, которую можно сделать прямо сейчас, мы закончили."
    "Я посмотрел на дорожку, уходившую от эстрады к лагерным аллеям."
    "Ну что, Семён."
    "Теперь можно заняться чем-нибудь по собственному желанию."
    if ns_edition_route == 0:
        jump ns_ed_3_00822
    elif ns_edition_route == 1:
        jump ns_ed_3_01075
    elif ns_edition_route == 2:
        jump ns_ed_3_01329
    elif ns_edition_route == 3:
        jump ns_ed_3_01605
    elif ns_edition_route == 4:
        jump ns_ed_3_01959
    elif ns_edition_route == 5:
        jump ns_ed_3_02250
    elif ns_edition_route == 6:
        jump ns_ed_3_02481
    elif ns_edition_route == 7:
        jump ns_ed_3_02723
    jump ns_ed_3_00821
