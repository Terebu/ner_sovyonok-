# -*- coding: utf-8 -*-
label ns_ed_3_03314:
    pass
    $ save_name = "D3-04C — Музыка ещё играет"
    $ ns_d1_scene_name = "D3-04C — Музыка ещё играет"
    $ ns_v611_scene = "D3-04C"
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
    $ ns_background('ext_ns_d3_bg03_stage_dusk', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Следующим выступал парень с губной гармошкой."
    "Он подошёл к микрофону, достал инструмент из нагрудного кармана и, не особенно утруждая себя представлением, начал играть."
    "Мелодия оказалась довольно весёлой."
    "Кто-то из первых рядов принялся отбивать ритм ладонями, а через некоторое время к нему присоединились и остальные."
    "Я откинулся назад, вытянул ноги и прислушался к гармошке."
    "Даже галстук можно было ослабить."
    "Расстегнув верхнюю пуговицу рубашки, я поудобнее устроился на скамейке."
    "Вот бы каждый вечер так заканчивать."
    "Неподалёку от зрительских рядов появилась 6O."
    "В одной руке она несла кувшин с водой, а в другой — несколько поставленных друг в друга стаканов."
    "Остановившись возле нашей скамейки, девушка попыталась отделить верхний стакан от остальных."
    "Однако одной рукой сделать это оказалось не так просто."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, помоги, пожалуйста!"
    "Я поднялся и забрал у неё кувшин."
    ns_semyon "Давай сюда."
    ns_semyon "А то сейчас устроишь внеплановое купание зрителей."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо!"
    "Освободив руку, она наконец справилась со стаканами."
    "Один протянула сидевшему возле края скамейки пионеру, а остальные начала раздавать его соседям."
    "Я последовал за ней, наполняя стаканы водой."
    "Когда мы добрались до Пополы и Деволы, последняя уже успела убрать гитарный чехол под скамейку, чтобы он не мешал проходить."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "О!"
    ns_devola "Какое обслуживание!"
    "Она приняла стакан от 6O и протянула его мне."
    ns_semyon "Вам как выступающим сегодня полагается внеочередная порция."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "А зрителям?"
    ns_semyon "Зрителям тоже."
    "Попола рассмеялась и подставила свой стакан."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Разлив оставшуюся воду, я посмотрел на дно кувшина."
    ns_semyon "Всё."
    ns_semyon "Источник иссяк."
    "6O забрала у меня пустой кувшин."
    $ ns_reveal_name('sixo')
    ns_sixo "А ты сам попить успел?"
    ns_semyon "Вот об этом как-то не подумал."
    $ ns_reveal_name('sixo')
    ns_sixo "Подожди здесь!"
    "Она направилась к боковой части площадки, где стояло ведро с питьевой водой."
    "Я вернулся на скамейку."
    "Через пару минут девушка принесла мне наполненный стакан."
    $ ns_reveal_name('sixo')
    ns_sixo "Держи!"
    ns_sixo "А то всем разлил, а себе ничего не оставил."
    ns_semyon "Спасибо."
    "Она улыбнулась и вернулась на своё место рядом с сёстрами."
    "Я сделал несколько глотков."
    "Вода оказалась прохладной."
    "К этому времени выступление уже подошло к концу, и парень с гармошкой поклонился зрителям."
    "Я поставил стакан возле своих ног и присоединился к аплодисментам."
    stop music fadeout 2
    play sound "sound/sfx/concert_applause.ogg" noloop volume 0.250000
    "Следующая участница исполнила несколько знакомых лагерных мелодий на гитаре."
    "Некоторые зрители тихо подпевали ей, а остальные просто слушали."
    "Я допил воду и покрутил пустой стакан в руках."
    "Странное всё-таки ощущение."
    "Ещё пару дней назад я пытался понять, кто все эти люди и почему вместо знакомых мне пионеров здесь оказались совершенно другие."
    "А сегодня меня уже зовут по имени, просят помочь с кувшином и даже приносят воду, когда я забываю оставить себе."
    "Причём никто не делает из этого ничего особенного."
    "Наверное, именно это мне и нравилось."
label ns_ed_3_03371:
    pass
    if not (ns_edition_flags.get('day3_a2_response', -1) == 0):
        jump ns_ed_3_03379
    "На противоположном краю зрительских рядов я заметил A2."
    "Она сидела отдельно, положив руки на спинку свободной скамейки перед собой, и слушала музыку."
    "Когда несколько пионеров поднялись со своих мест, между нами на мгновение освободился проход."
    "Я подумал, не подойти ли к ней."
    "Однако, вспомнив наш сегодняшний разговор возле мастерской, решил остаться на месте."
    "Она пришла послушать музыку, а не продолжать неприятный для неё разговор."
    "Я повернулся обратно к сцене."
    jump ns_ed_3_03386
label ns_ed_3_03379:
    pass
    if not (ns_edition_flags.get('day3_devola_listen', -1) == 0):
        jump ns_ed_3_03386
    "Когда очередная песня закончилась, Девола наклонилась вперёд и окликнула меня."
    $ ns_reveal_name('devola')
    ns_devola "Семён!"
    ns_devola "Второе вступление всё-таки оставлю."
    ns_devola "На сцене с ним удобнее оказалось."
    "Я повернулся к ней."
    ns_semyon "Слышал."
    ns_semyon "Хорошо, что не поспешила сразу петь."
    $ ns_reveal_name('devola')
    ns_devola "Ага."
    ns_devola "Ещё попробую дома, но пока так нравится."
    "Она улыбнулась и снова повернулась к сцене."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_3_03386:
    pass
    "Я подобрал стоявший возле ног пустой стакан."
    "Неподалёку один из пионеров собирал использованную посуду."
    "Когда он подошёл к нашей скамейке, я передал ему стакан."
    ns_semyon "Спасибо."
    "Парень поставил его к остальным и направился дальше."
    "Я вернулся к прослушиванию музыки."
    "Никаких поручений больше не осталось."
    "Даже удивительно."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Постепенно выступления подошли к концу."
    "Последняя мелодия прозвучала уже тогда, когда за пределами освещённой площадки стало трудно различать лица прохожих."
    "Белая поднялась на сцену и поблагодарила участников."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Спасибо всем за сегодняшний вечер."
    ns_white "Надеюсь, вам понравилось не только выступать, но и слушать друг друга."
    "Зрители зааплодировали."
    $ ns_reveal_name('white')
    ns_white "Кто брал книги для просмотра, не забудьте вернуть их 21O. Остальным — хорошего отдыха."
    "Она отошла от микрофона."
    "Пионеры начали подниматься со скамеек."
    "Кто-то ещё обсуждал услышанные рассказы, кто-то напевал понравившуюся мелодию."
    "Несколько человек направились к мастерской, чтобы вернуть книги."
    "Я поднялся и потянулся."
    "После столь продолжительного сидения ноги успели затечь."
label ns_ed_3_03408:
    pass
    if not (ns_edition_flags.get('day3_two_b_walk', -1) == 0):
        jump ns_ed_3_03418
    "У края зрительских рядов я встретил 2B."
    "Она закончила разговаривать с одним из организаторов и, заметив меня, подошла ближе."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Семён."
    ns_semyon "Да?"
    $ ns_reveal_name('twob')
    ns_twob "Насчёт завтра."
    ns_twob "После обеда пока всё остаётся в силе."
    "Я улыбнулся."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Хорошо."
    ns_semyon "Тогда увидимся."
    $ ns_reveal_name('twob')
    ns_twob "До завтра."
    "Она направилась к сцене, а я продолжил путь к выходу с площадки."
    jump ns_ed_3_03434
label ns_ed_3_03418:
    pass
    if not (ns_edition_flags.get('day3_nines_reading', -1) == 1):
        jump ns_ed_3_03434
    "Возле крайней скамейки я заметил 9S."
    "Он стоял с книгой под мышкой и разговаривал с одним из слушателей."
    "Дождавшись окончания их разговора, я подошёл ближе."
    ns_semyon "Ну что, Девятка, теперь весь лагерь заинтересовался твоим слоном?"
    "Он рассмеялся."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Меня уже несколько раз спрашивали, чем рассказ заканчивается."
    ns_semyon "Надеюсь, мне завтра никто случайно не расскажет."
    "9S приподнял книгу."
    $ ns_reveal_name('nines')
    ns_nines "Тогда завтра сами дочитаем."
    ns_nines "Как договорились."
    ns_semyon "Отлично."
    "Он посмотрел в сторону сцены."
    $ ns_reveal_name('nines')
    ns_nines "Я ещё помогу убрать оборудование и занесу книгу в домик."
    ns_nines "Ты иди, если устал."
    ns_semyon "Хорошо."
    ns_semyon "Увидимся в домике."
    $ ns_reveal_name('nines')
    ns_nines "Ага!"
    "Он направился к ступенькам, по-прежнему держа книгу под мышкой."
label ns_ed_3_03434:
    pass
label ns_ed_3_03435:
    pass
    if not (ns_edition_flags.get('day3_nines_reading', -1) == 0):
        jump ns_ed_3_03440
    "Девятка поднялся рядом со мной, прижимая книгу к боку."
    $ ns_reveal_name('nines')
    ns_nines "Я сначала помогу с оборудованием, потом книгу отнесу."
    ns_nines "Увидимся в домике?"
    ns_semyon "Ага."
    ns_semyon "На сегодня со слоном закончили."
    "9S кивнул и направился к сцене."
label ns_ed_3_03440:
    pass
    "Я вышел с площадки."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "После освещённой эстрады глазам потребовалось некоторое время, чтобы привыкнуть к полумраку лагерной аллеи."
    "Впереди шли несколько пионеров."
    "Они негромко переговаривались, время от времени перебивая друг друга смехом."
    "Я направился следом по основной асфальтовой дорожке, ведущей к жилым домикам."
    "Торопиться не хотелось."
    "Из открытых окон доносились голоса, между деревьями виднелись освещённые крыльца."
    "Где-то позади ещё звучала музыка — кто-то из ребят тихонько наигрывал знакомую мелодию."
    "Я сунул руки в карманы и продолжил идти."
    "Как и вчера, хотелось добраться до домика, снять обувь и поудобнее устроиться на кровати."
    "Хороший, несмотря на утренние странности, день."
    "И завтра предстоял ещё один."
    "Я уже собирался прибавить шаг, чтобы не слишком отставать от шедших впереди ребят, когда почувствовал что-то неприятное под правой пяткой."
    "Сделал ещё один шаг."
    "Ощущение никуда не исчезло."
    ns_semyon "Да чтоб тебя…"
    "Я остановился и приподнял ногу."
    "Кажется, в обувь попал камушек."
    jump ns_ed_3_03460
