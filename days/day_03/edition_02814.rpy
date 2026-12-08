# -*- coding: utf-8 -*-
label ns_ed_3_02814:
    pass
    $ save_name = "D3-03H-2 — По другую сторону сетки"
    $ ns_d1_scene_name = "D3-03H-2 — По другую сторону сетки"
    $ ns_v611_scene = "D3-03H-2"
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
    $ ns_edition_flags['day3_popola_team'] = 1
    ns_semyon "А давай я сегодня против тебя сыграю."
    "Попола удивлённо приподняла брови."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Правда?"
    ns_semyon "Нужно же проверить, насколько опасного соперника я вчера помог подготовить."
    "Она рассмеялась."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    ns_popola "Тогда готовься принимать мои подачи."
    "Я посмотрел на заднюю линию противоположной половины площадки."
    "Кажется, только что добровольно создал себе проблему."
    "6O закончила распределять игроков и отошла к сетке."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Играем три партии до пятнадцати очков!"
    ns_sixo "Я буду считать!"
    "Я обошёл сетку и занял свободное место в своей команде."
    "Попола помахала мне с противоположной стороны."
    "Я ответил ей тем же."
    "В первой партии мне довольно скоро представилась возможность оценить результаты вчерашней тренировки."
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола взяла мяч и отошла за линию."
    "Я приготовился принимать подачу."
    "Девушка подбросила мяч и ударила по нему ладонью."
    "По его траектории стало понятно, что опустится он значительно дальше, чем я ожидал."
    "Я поспешил назад, выставил руки и попытался принять мяч снизу."
    "Однако удар получился настолько неудачным, что вместо передачи товарищу я отправил мяч за пределы площадки."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Очко команде Пополы!"
    "Я посмотрел на укатившийся мяч."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола довольно улыбалась."
    ns_semyon "Вот и помогай после этого людям!"
    $ ns_reveal_name('popola')
    ns_popola "А вчера ты говорил, что подача хорошая!"
    ns_semyon "Вчера я её принимать не собирался!"
    "Она рассмеялась."
    "Я подобрал мяч и перебросил его на противоположную сторону."
    "Во время следующей подачи отошёл чуть дальше от сетки."
    "Попола снова подбросила мяч."
    "На этот раз я успел занять более удобное положение."
    "Мяч от моих предплечий полетел к товарищу, тот передал его ближе к сетке, и наша команда отправила его обратно."
    "Попола успела принять удар, однако следующая передача у её товарища не получилась."
    "Мяч упал на их половине площадки."
    $ ns_reveal_name('sixo')
    ns_sixo "Очко другой команде!"
    "Я посмотрел на Пополу и поднял большой палец."
    ns_semyon "Учусь!"
    $ ns_reveal_name('popola')
    ns_popola "Вижу!"
    "Она улыбнулась и вернулась на своё место."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Первую партию всё-таки выиграла её команда."
    "Зато во второй нам удалось взять реванш."
    "К последнему розыгрышу я уже успел окончательно забыть, что изначально пришёл сюда просто составить Пополе компанию."
    "Теперь мне хотелось выиграть."
    "Когда соперники не смогли принять очередную передачу, 6O подняла руку."
    $ ns_reveal_name('sixo')
    ns_sixo "Пятнадцать!"
    ns_sixo "Вторая партия закончена!"
    "Я хлопнул по ладони стоявшего рядом товарища."
    "Затем посмотрел через сетку на Пополу."
    ns_semyon "Ну что, теперь всё решается?"
    "Она поправила волосы, убрав прядь со лба."
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Только не думай, что мы вам третью отдадим."
    ns_semyon "Даже из уважения к моему вкладу в твои тренировки?"
    $ ns_reveal_name('popola')
    ns_popola "Особенно поэтому."
    "Я рассмеялся и вернулся на свою позицию."
    "..."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    jump ns_ed_3_02867
