# -*- coding: utf-8 -*-
label ns_ed_3_02763:
    pass
    $ save_name = "D3-03H-1 — На одной стороне"
    $ ns_d1_scene_name = "D3-03H-1 — На одной стороне"
    $ ns_v611_scene = "D3-03H-1"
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
    $ ns_edition_flags['day3_popola_team'] = 0
    ns_semyon "Давай сегодня на одной стороне сыграем."
    show ns_ed_cg ed3_d3cg_09_popola_after_match as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола улыбнулась и указала на свободное место ближе к задней линии."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Тогда вставай сюда."
    "6O отправила второго нового игрока на противоположную сторону площадки и сделала несколько записей в блокноте."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Играем три партии до пятнадцати очков!"
    ns_sixo "Счёт веду я!"
    "Она устроилась возле сетки, откуда были хорошо видны обе половины площадки."
    "Я занял указанное Пополой место."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    ns_semyon "Только если мяч полетит прямо в меня, результат не гарантирую."
    $ ns_reveal_name('popola')
    ns_popola "Главное, не лови его, как вчера."
    "Я рассмеялся."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Это я уже усвоил."
    "Первая партия началась довольно бодро."
    "Поначалу мне даже удавалось благополучно избегать участия в большинстве розыгрышей."
    "Однако при очередной подаче мяч полетел непосредственно в мою сторону."
    "Я сделал шаг вперёд и выставил руки."
    "Удар пришёлся по предплечьям, после чего мяч взлетел практически вертикально."
    "Так."
    "Уже неплохо."
    "По крайней мере, не на землю."
    "Стоявший ближе к сетке пионер успел подбежать и передать его Пополе."
    "Девушка дождалась, пока мяч опустится, и отправила его на противоположную сторону площадки."
    "Один из соперников попытался принять удар, однако мяч от его рук улетел за боковую линию."
    $ ns_reveal_name('sixo')
    ns_sixo "Очко команде Пополы!"
    "Попола повернулась ко мне."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо принял!"
    ns_semyon "Сам удивлён."
    "Она рассмеялась и вернулась на своё место."
    "Через несколько розыгрышей очередь подавать дошла до меня."
    "Я взял мяч, отошёл за линию и посмотрел на противоположную половину площадки."
    "Вчера наблюдал за профессионалом."
    "Пора применить полученные знания."
    "Подбросив мяч, ударил по нему ладонью."
    "Он благополучно долетел до сетки."
    "И на этом его путешествие закончилось."
    $ ns_reveal_name('sixo')
    ns_sixo "Очко другой команде!"
    "Попола прикрыла рот ладонью, однако скрыть улыбку ей не удалось."
    ns_semyon "Это была разведывательная подача."
    $ ns_reveal_name('popola')
    ns_popola "И что выяснил?"
    ns_semyon "Сетка на месте."
    "Она рассмеялась вместе с остальными."
    "Я подобрал отскочивший мяч и передал его соперникам."
    "Впрочем, постепенно игра пошла лучше."
    "Я перестал заранее отходить в сторону всякий раз, когда мяч летел ко мне, и даже несколько раз удачно принял подачу."
    "Первую партию мы выиграли."
    "Вторая оказалась менее удачной."
    "Соперники стали чаще направлять мяч к задней линии, и несколько раз мы просто не успели до него добежать."
    "Когда 6O объявила окончание второй партии, я подошёл к Пополе."
    ns_semyon "Ну что, теперь решающая?"
    "Она вытерла ладонью лоб."
    $ ns_reveal_name('popola')
    ns_popola "Ага."
    ns_popola "Постараемся выиграть."
    ns_semyon "Тогда я официально отказываюсь от разведывательных подач."
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Вот это хорошая новость."
    jump ns_ed_3_02867
    jump ns_ed_3_02814
