# -*- coding: utf-8 -*-
label ns_ed_3_05371:
    pass
    $ save_name = "D3-07D — Снова косички"
    $ ns_d1_scene_name = "D3-07D — Снова косички"
    $ ns_v611_scene = "D3-07D"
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
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Я убрал левую руку с перил и посмотрел на Девятку, ожидавшего меня возле двери."
    ns_semyon "Пойдём?"
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    "Мы спустились с крыльца и направились к жилым домикам."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Проходя мимо площади, я заметил знакомую фигуру на скамейке под фонарём."
    "Я узнал девушку по двум знакомым косичкам, лежавшим у неё на плечах."
    ns_semyon "Девятка, подожди."
    ns_semyon "Это ведь 6O?"
    "Он посмотрел в сторону скамейки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Да, похоже на неё."
    ns_semyon "Давай подойдём."
    hide ns_ed_frame
    $ ns_background('ext_square_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Услышав наши шаги, 6O подняла голову."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Семён!"
    "Она сразу встала со скамейки, однако, заметив повязку на моём запястье, остановилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Как рука?"
    ns_semyon "Уже лучше."
    ns_semyon "Попола обработала."
    "Девушка заметно расслабилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо…"
    "Я посмотрел на её волосы."
    ns_semyon "Снова косички."
    "6O удивлённо коснулась одной из них."
    $ ns_reveal_name('sixo')
    ns_sixo "А…"
    ns_sixo "Да."
    ns_sixo "Уже успела привести себя в порядок."
    "Она посмотрела на освободившееся место на скамейке."
    $ ns_reveal_name('sixo')
    ns_sixo "Хочешь посидеть?"
    "Я повернулся к Девятке."
    ns_semyon "Не возражаешь, если немного задержимся?"
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Конечно."
    ns_nines "Я здесь подожду."
    "Он устроился на ближайшей скамейке, а я сел рядом с 6O."
    "Девушка принялась перебирать кончик косички."
    ns_semyon "Хотел ещё раз сказать тебе спасибо."
    ns_semyon "Теперь уже спокойно."
    "Она посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "За что?"
    ns_semyon "За то, что дорогу показала."
    ns_semyon "Если бы не твой столбик возле ограды, я бы полез прямо через обломки."
    "6O опустила взгляд."
    $ ns_reveal_name('sixo')
    ns_sixo "Я так боялась, что ты меня не услышишь…"
    ns_semyon "Услышал."
    ns_semyon "Ты ведь всё довольно понятно объяснила."
    ns_semyon "Сначала к столбику, потом налево."
    "Она улыбнулась."
    $ ns_reveal_name('sixo')
    ns_sixo "Почти как сегодня с карточками."
    ns_semyon "Только загадок поменьше хотелось бы."
    "Девушка негромко рассмеялась, однако вскоре снова замолчала."
    "Я заметил, что она продолжает теребить косичку."
    ns_semyon "Ты сама-то как?"
    $ ns_reveal_name('sixo')
    ns_sixo "До сих пор страшновато."
    "Она посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "А тебе?"
    ns_semyon "Тоже."
    "Мы ещё немного посидели."
    "В какой-то момент 6O перестала перебирать волосы и положила руки на колени."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, а завтра мы ещё поговорим?"
    ns_semyon "Давай."
    ns_semyon "Сегодня у меня уже голова плохо соображает."
    $ ns_reveal_name('sixo')
    ns_sixo "У меня тоже."
    "Она улыбнулась."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я поднялся со скамейки, стараясь не опираться на правую руку."
    "6O встала следом."
    "Девятка тоже встал и подошёл к нам."
    $ ns_reveal_name('nines')
    ns_nines "Ну что, теперь домой?"
    ns_semyon "Да."
    ns_semyon "Пойдём."
    "До развилки мы шли втроём."
    "Там 6O остановилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Мне сюда."
    ns_sixo "Спокойной ночи, Семён."
    ns_semyon "Спокойной."
    "Она помахала нам рукой и свернула к своему домику."
    "Мы с Девяткой пошли дальше по освещённой дорожке."
    jump ns_ed_3_05693
    jump ns_ed_3_05438
