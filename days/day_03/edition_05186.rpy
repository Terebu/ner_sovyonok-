# -*- coding: utf-8 -*-
label ns_ed_3_05186:
    pass
    $ save_name = "D3-07A — Просьба вместо приказа"
    $ ns_d1_scene_name = "D3-07A — Просьба вместо приказа"
    $ ns_v611_scene = "D3-07A"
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
    "Я убрал левую руку с перил и повернулся к двери."
    "9S уже стоял на крыльце."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну что, домой?"
    ns_semyon "Да."
    ns_semyon "Пойдём."
    "Я спустился по ступенькам, придерживая перевязанное запястье возле живота."
    "Девятка пошёл рядом."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Возле освещённого поворота я заметил знакомую фигуру."
    "2B стояла под фонарём и поправляла галстук."
    "На ней снова была белая пионерская рубашка."
    "Ещё несколько минут назад я видел её в совершенно другой одежде."
    "Теперь же она выглядела так, будто мы просто встретились после вечернего мероприятия."
    "Заметив нас, девушка направилась навстречу."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Семён, как рука?"
    "Я приподнял перевязанное запястье."
    ns_semyon "Попола обработала."
    ns_semyon "Вроде всё нормально."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    "Она посмотрела на Девятку."
    $ ns_reveal_name('twob')
    ns_twob "Вы домой?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    "Девушка отступила в сторону, освобождая нам дорогу."
    "Я прошёл мимо неё, но через пару шагов остановился."
    ns_semyon "2B, подожди."
    "Она повернулась ко мне."
    ns_semyon "Можешь пройтись с нами?"
    ns_semyon "Хотя бы до следующей развилки."
    "2B посмотрела на меня."
    $ ns_reveal_name('twob')
    ns_twob "Конечно."
    "Она поравнялась со мной, и мы продолжили путь."
    "Некоторое время никто из нас не разговаривал."
    "Подойдя к очередному фонарю, я невольно замедлил шаг."
    "Впереди начинался плохо освещённый участок дорожки."
    "2B тоже остановилась."
    $ ns_reveal_name('twob')
    ns_twob "Хочешь немного постоять?"
    ns_semyon "Нет."
    ns_semyon "Всё нормально."
    ns_semyon "Только давайте не спешить."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    "Мы пошли дальше."
label ns_ed_3_05226:
    pass
    if not (ns_edition_flags.get('day3_two_b_walk', -1) == 0):
        jump ns_ed_3_05234
    "Возле развилки я вспомнил о нашей договорённости."
    ns_semyon "Слушай, насчёт завтрашней прогулки…"
    "2B повернулась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Если захочешь, прогуляемся."
    "Я посмотрел на неё и впервые за последние полчаса смог улыбнуться."
    ns_semyon "Думаю, захочу."
    $ ns_reveal_name('twob')
    ns_twob "Тогда до завтра."
    jump ns_ed_3_05243
label ns_ed_3_05234:
    pass
    if not (ns_edition_flags.get('day3_two_b_walk', -1) == 1):
        jump ns_ed_3_05243
    "Возле развилки я посмотрел на девушку."
    ns_semyon "А карточный реванш всё ещё в силе?"
    "2B удивлённо приподняла брови."
    $ ns_reveal_name('twob')
    ns_twob "Конечно."
    ns_semyon "Хорошо."
    ns_semyon "Хоть что-то сегодня осталось без изменений."
    "Она улыбнулась."
    $ ns_reveal_name('twob')
    ns_twob "Только победу во второй партии не обещаю."
    ns_semyon "Вот и прекрасно."
label ns_ed_3_05243:
    pass
    "2B остановилась возле развилки."
    $ ns_reveal_name('twob')
    ns_twob "Дальше до домика недалеко."
    ns_twob "Пройдёте?"
    "Я посмотрел на Девятку, стоявшего рядом."
    ns_semyon "Да."
    ns_semyon "Спасибо, что составила компанию."
    $ ns_reveal_name('twob')
    ns_twob "Спокойной ночи, Семён."
    ns_semyon "И тебе."
    "Она направилась по соседней аллее."
    ns_semyon "Ну что, теперь домой?"
    $ ns_reveal_name('nines')
    ns_nines "Пойдём."
    "Вопросов у меня меньше не стало."
    "Но сейчас я хотя бы был готов пройти оставшуюся дорогу."
    jump ns_ed_3_05693
    jump ns_ed_3_05256
