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
    $ ns_play_music('so_good_to_be_careless', fadein=1.5, loop=True)
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я уже собирался уходить, когда со стороны первого ряда меня окликнула A2."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Семён, тот стул у стены твой?"
    "Я обернулся и указал на только что принесённый стул."
    ns_semyon "Да."
    ns_semyon "Сказали, дополнительные места нужны."
    "Возле A2 один из пионеров как раз собирался поставить ещё один стул перед скамейками."
    "Заметив это, девушка указала на оставшийся проход."
    $ ns_reveal_name('a2')
    ns_a2 "Только не сюда."
    ns_a2 "Вчера уже весь проход заставили."
    "Парень приподнял стул и вопросительно посмотрел на неё."
    "Пока они решали, куда его поставить, со стороны аллеи появилась 2B."
    "Она подошла к первому ряду."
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
    "2B прошла вдоль первого ряда, оценивая оставшееся пространство между скамейками и сценой."
    "Затем посмотрела на пионера, всё ещё державшего стул."
    $ ns_reveal_name('twob')
    ns_twob "Пока уберите их к стене."
    ns_twob "Когда определимся с расположением оборудования, расставим остальные."
    ns_edition_voice_2 "Хорошо."
    "Парень понёс стул к боковой части сцены."
    "Я посмотрел на другой, стоявший неподалёку, и подхватил его."
    "Один стул, говоришь?"
    "Ладно."
    "Пока без списка."
    "Поставив его возле стены, я вернулся к зрительским рядам."
    "Солнце уже довольно ощутимо припекало."
    "От деревянных досок эстрады пахло нагретой краской, а поднятая при передвижении скамеек пыль медленно оседала на землю."
    "Я отряхнул ладони."
    "С такими темпами к концу смены можно будет смело устраиваться грузчиком в мебельный магазин."
    "Когда мы освободили пространство перед первым рядом, со стороны сцены показался Девятка."
    "В руках он держал свёрнутый провод, а следом за ним шёл пионер с небольшой колонкой."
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
    "Девятка поблагодарил его, положил провод рядом и осмотрел расстояние до боковой части эстрады."
    "Я подошёл ближе."
    ns_semyon "Звук для чтений проверяете?"
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "С последних рядов иначе может быть плохо слышно."
    "Он посмотрел на зрительские места."
    ns_nines "Особенно если читать негромко."
    ns_nines "Тут ведь даже обычный разговор с другого конца площадки не всегда слышен."
    ns_semyon "И как, всё работает?"
    ns_nines "Пока не проверял."
    $ ns_reveal_name('nines')
    ns_nines "Только сначала нужно провод уложить."
    ns_nines "После обеда принесу микрофон и послушаем."
    "Он размотал часть провода, оставил один конец возле колонки, а другой протянул вдоль края сцены."
    "Я отошёл в сторону, чтобы не мешать ему работать."
    "A2 тем временем помогала пионерам выровнять сдвинутую скамейку."
    "Один из ребят приподнял её за край, девушка немного передвинула противоположный конец, после чего они поставили скамейку обратно."
    "2B посмотрела вдоль ряда и направилась к боковому проходу."
    $ ns_reveal_name('twob')
    ns_twob "Семён, пронеси следующий стул здесь."
    ns_twob "Посмотрим, удобно ли будет проходить к сцене."
    "Я взял стоявший возле стены стул и направился между крайним рядом и ступеньками."
    "Места для меня и стула вполне хватало."
    "Даже не пришлось поворачиваться боком."
    "Однако стоило приблизиться к ступенькам, как впереди обнаружился провод."
    "Я уже приподнял ногу, собираясь через него переступить."
    $ ns_reveal_name('twob')
    ns_twob "Стой."
    "Я остановился."
    ns_twob "Со стулом его плохо видно?"
    "Опустив ногу, я немного отодвинул стул от себя и посмотрел вниз."
    ns_semyon "Ага."
    ns_semyon "Чуть не наступил."
    $ ns_reveal_name('twob')
    ns_twob "Вечером здесь пойдут зрители."
    ns_twob "Провод нужно убрать с дороги."
    "Девятка выглянул из-за края сцены."
    $ ns_reveal_name('nines')
    ns_nines "Что случилось?"
    "2B указала на провод."
    $ ns_reveal_name('twob')
    ns_twob "Его нельзя оставлять поперёк прохода."
    "Девятка спустился по ступенькам и посмотрел, где тот лежал."
    $ ns_reveal_name('nines')
    ns_nines "А, понял."
    ns_nines "Я пока только проверял, хватит ли длины."
    "Он проследил взглядом вдоль боковой стены, затем посмотрел на колонку."
    $ ns_reveal_name('nines')
    ns_nines "Можно провести с другой стороны."
    ns_nines "Тогда здесь вообще ничего не будет."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Проверь этот вариант."
    "Я отступил обратно и поставил стул возле стены."
    ns_semyon "Значит, проверку стул не прошёл."
    "9S посмотрел на меня."
    ns_nines "Стул-то как раз прошёл."
    ns_nines "Это провод неудачно лежит."
    ns_semyon "Рад, что к моей работе претензий нет."
    "Он улыбнулся и принялся собирать размотанный провод."
    "Я посмотрел на ступеньки."
    "Если уж средь бела дня мне удалось едва не наступить на него, то вечером, когда здесь соберётся половина лагеря, проблем наверняка было бы гораздо больше."
    "Впрочем, после сегодняшней прогулки за спортивную площадку перспектива споткнуться о провод казалась едва ли не самой понятной из возможных неприятностей."
    "По крайней мере, здесь мы точно знали, откуда он взялся."
    "Пока Девятка подбирал новое расположение провода, A2 вместе с пионерами закончила выравнивать первый ряд."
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
    "2B указала на Девятку, который как раз протягивал провод вдоль стены."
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
    "Стоявшая неподалёку A2 покосилась на неё."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Меня только не записывайте."
    "21O повернулась к девушке."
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
    "Я посмотрел на неё."
    ns_semyon "А я уже представлял, как ты выразительно читаешь стихи перед всем лагерем."
    "A2 повернула голову в мою сторону."
    $ ns_reveal_name('a2')
    ns_a2 "Продолжай представлять."
    ns_a2 "Только молча."
    "Я рассмеялся."
    "Представить A2 на сцене с небольшим сборником стихотворений действительно было довольно сложно."
    "Хотя ещё позавчера я бы, наверное, с таким же трудом представил Пополу на волейбольной площадке."
    "Так что зарекаться не стоило."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "21O сложила лист и обратилась к Девятке."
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
    "Она подошла немного ближе к сцене и осмотрела оставленные возле стены стулья."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А два стула для читающих здесь будут?"
    "2B указала на боковую часть эстрады."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Уже есть."
    ns_twob "Вчера оставили за сценой."
    ns_twob "Остальные распределим между зрителями, если понадобится."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда больше ничего не нужно."
    ns_twentyone "Спасибо."
    "Она ещё раз сверилась со своим листом, попрощалась с нами и направилась обратно в сторону библиотеки."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я посмотрел ей вслед."
    "Интересно, какие книги выберут остальные?"
    "Одно дело — читать что-нибудь самому, сидя в тишине, и совсем другое — выбрать небольшой отрывок, который захочется прочитать перед десятками людей."
    "Любопытно было бы послушать."
    "Со стороны сцены донёсся скрип стула."
    "Я обернулся."
    "Один из пионеров переносил оставшиеся стулья к стене, а другой освобождал ему дорогу."
    "Я подошёл и взял ещё один."
    "Ну что ж, продолжим развивать карьеру мебельщика."
    "..."
    "К тому времени, когда Девятка закончил примерять новое расположение провода, я успел убрать ещё два стула к боковой стене."
    "A2 помогла остальным выровнять последние скамейки и теперь стояла возле дальнего ряда, отряхивая ладони."
    "2B прошла между зрительскими местами и остановилась возле ступенек."
    $ ns_reveal_name('twob')
    ns_twob "Так."
    ns_twob "Здесь уже можно пройти."
    "Она повернулась к Девятке."
    $ ns_reveal_name('twob')
    ns_twob "С проводом что?"
    "Он указал на участок вдоль боковой стены."
    $ ns_reveal_name('nines')
    ns_nines "Длины хватает."
    ns_nines "Только нужно окончательно уложить его, чтобы он нигде не выступал."
    "Я подошёл к двум оставшимся стульям."
    "Они стояли в стороне от зрительских рядов, возле того участка, где Девятка продолжал работать с проводом."
    ns_semyon "Эти тоже убрать?"
    "9S посмотрел на стулья."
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
    "2B посмотрела вдоль последнего ряда и кивнула."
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
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Судя по времени, до обеда оставалось совсем немного."
label ns_ed_3_00737:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00755
    "Девятка присел возле стены и расправил оставшийся участок провода."
    "Я посмотрел на два стула."
    ns_semyon "Тебе ещё долго с ним возиться?"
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
    "К нам подошла 2B."
    "Она осмотрела оба стула и убедилась, что те стоят за пределами зрительского прохода."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Только оставьте их здесь, пока не закончите с проводом."
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    "Я посмотрел на Девятку."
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
    "Похоже, окончание моей мебельной карьеры откладывалось как минимум до второй половины дня."
    jump ns_ed_3_00772
label ns_ed_3_00755:
    pass
    if not (True):
        jump ns_ed_3_00772
    "Девятка расправил провод вдоль стены и убрал лишнюю длину возле колонки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Затем прошёл по краю сцены, проверяя, не выступает ли где-нибудь провод в проход."
    "У ступенек он остановился, ещё раз посмотрел под ноги и повернулся ко мне."
    $ ns_reveal_name('nines')
    ns_nines "Всё."
    ns_nines "Теперь можно переносить."
    "Я взял первый из оставшихся стульев."
    "Девятка отошёл от стены, освобождая мне дорогу."
    "Обойдя ступеньки, я поставил стул рядом с остальными и вернулся за вторым."
    "На этот раз уже ничто не мешало пройти."
    "Поставив последний стул, я обернулся к 2B."
    ns_semyon "Всё."
    ns_semyon "И провод под ногами больше не лежит."
    "2B посмотрела на свободный проход."
    $ ns_reveal_name('twob')
    ns_twob "Вижу."
    ns_twob "Спасибо."
    "Девятка выпрямился."
    $ ns_reveal_name('nines')
    ns_nines "Оборудование после обеда проверю."
    ns_nines "Пока хотя бы с расположением определились."
    ns_semyon "Тогда моя часть работы закончена?"
    "2B оглядела площадку."
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Спасибо за помощь."
    "Я с некоторым удовлетворением посмотрел на стулья."
    "Ни одного посреди прохода больше не осталось."
label ns_ed_3_00772:
    pass
    "Со стороны площади донёсся горн."
    "Я поднял голову."
    ns_semyon "О, обед!"
    "Девятка посмотрел на часы."
    $ ns_reveal_name('nines')
    ns_nines "Уже?"
    ns_semyon "Не знаю, как ты, а я намерен сегодня посетить все приёмы пищи."
    "Он рассмеялся."
    ns_nines "Тогда пойдём."
    "Попрощавшись с 2B, мы направились к выходу с площадки."
    "..."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "За обедом я с особым удовольствием обнаружил, что никто не собирается просить меня что-нибудь перенести, проверить или переписать."
    "Даже Девятка, к моему удивлению, не стал обсуждать устройство микрофона."
    "Мы спокойно поели, не поглядывая каждые несколько минут на часы и не пытаясь выяснить, сколько времени осталось до очередного поручения."
    "В столовой разговаривали о самых обыкновенных вещах."
    "Кто-то обсуждал вечерние чтения, кто-то собирался после обеда на спортивную площадку."
    "Несколько раз я слышал упоминания о прогулках к озеру."
    "Белая и 21O к этому времени занимались предупреждением, и мне оставалось надеяться, что пионеры отнесутся к новым ограничениям с пониманием."
    "Впрочем, сейчас ничто не мешало мне спокойно закончить обед."
    "Допив чай, я собрал посуду на поднос."
    "Мы с Девяткой отнесли её и вышли из столовой."
    "На крыльце он остановился."
    ns_nines "Я тогда в мастерскую."
    ns_nines "Нужно забрать всё для проверки звука."
    ns_semyon "Хорошо."
    ns_semyon "Увидимся позже."
    ns_nines "Ага!"
    "Он спустился по ступенькам и направился по аллее."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я немного постоял на крыльце, после чего решил вернуться к эстраде."
    "По дороге оставалось достаточно времени подумать, чем заняться до следующего общего мероприятия."
label ns_ed_3_00786:
    pass
    if not (ns_edition_route == 0):
        jump ns_ed_3_00789
    "Мне вспомнилось, как внимательно 2B сегодня проверяла зрительские проходы."
    "Она наверняка уже закончила основную подготовку."
    "Интересно, появились ли у неё наконец свободные минуты?"
    "Вчера мы вполне неплохо справились с работой вместе."
    "Может, сегодня удастся просто поговорить?"
    jump ns_ed_3_00813
label ns_ed_3_00789:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_00793
    "Девятка ещё собирался вернуться к оборудованию."
    "Да и два оставленных возле сцены стула никуда сами собой не денутся."
    "Возможно, стоит остаться поблизости и посмотреть, понадобится ли ему помощь."
    "Вчера в мастерской было довольно интересно."
    "Да и сегодня хотелось бы узнать, чем ещё он занимается, когда не возится с нашим приёмником."
    jump ns_ed_3_00813
label ns_ed_3_00793:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_00796
    "A2 сегодня ушла практически сразу, как закончила со скамейками."
    "Интересно, чем она теперь собирается заниматься?"
    "Вчера на спортивной площадке мы вполне неплохо провели время."
    "Хотя при встрече с ней никогда нельзя было заранее угадать, закончится ли всё обычным разговором или очередным физическим упражнением."
    jump ns_ed_3_00813
label ns_ed_3_00796:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_00800
    "Я вспомнил о цветах."
    "6O вчера довольно долго занималась оформлением сцены, а сегодня у неё наверняка снова появились какие-нибудь дела возле клумб."
    "Интересно, как там поживает растение, которому мы поставили опору?"
    "Можно будет заглянуть к ней."
    "Только желательно обойтись без тележки."
    jump ns_ed_3_00813
label ns_ed_3_00800:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_00803
    "Сегодня 21O собиралась заняться книгами для вечерних чтений."
    "Мне стало интересно, что именно она выбрала."
    "Заодно можно будет посмотреть, чем ей помочь, если понадобится."
    "В библиотеке, по крайней мере, не придётся таскать скамейки."
    jump ns_ed_3_00813
label ns_ed_3_00803:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_00806
    "После утренней прогулки Белой наверняка пришлось заниматься дополнительными делами."
    "Вчера мы вполне неплохо поговорили у неё в домике."
    "Возможно, сегодня ещё представится возможность увидеться в более спокойной обстановке."
    "Хотелось бы поговорить с ней о чём-нибудь, кроме лагерных обязанностей и неизвестных деталей."
    jump ns_ed_3_00813
label ns_ed_3_00806:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_00810
    "Сегодня вечером снова будет музыка."
    "Я вспомнил тетрадь Деволы и то, с каким интересом она перебирала собственные записи."
    "Интересно, удалось ли ей продвинуться с той песней?"
    "Можно будет узнать, чем она сегодня занимается."
    jump ns_ed_3_00813
label ns_ed_3_00810:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_00813
    "Вчера Попола приглашала меня снова помочь ей, если окажусь возле волейбольной площадки."
    "Интересно, собирается ли она сегодня играть?"
    "Теперь я хотя бы знал, что для успешной тренировки иногда достаточно просто вовремя убрать руки."
label ns_ed_3_00813:
    pass
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "..."
    "Добравшись до эстрады, я остановился возле крайнего зрительского ряда."
    "После утренней работы площадка выглядела вполне прилично."
    "Скамейки стояли ровно, проход к ступенькам оставался свободным, а вчерашние цветы по-прежнему украшали сцену."
    "До вечера было ещё далеко."
    "Работу, которую можно было сделать прямо сейчас, мы закончили."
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
