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
    "Возле столовой уже собралась небольшая очередь."
    "Мы с 9S заняли место в самом конце и стали ждать, пока остальные пионеры пройдут внутрь."
    "Из открытых окон доносился запах чего-то жареного."
    ns_semyon "Кажется, котлеты."
    "9S принюхался."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Думаешь?"
    ns_semyon "Годы практики."
    $ ns_reveal_name('nines')
    ns_nines "А по запаху можно определить, с чем они?"
    ns_semyon "Нет."
    ns_semyon "Это уже следующий уровень мастерства."
    "Пока мы разговаривали, очередь постепенно продвинулась до входа."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "Получив тарелку супа, картофельное пюре с котлетой и стакан компота, я удовлетворённо посмотрел на свой поднос."
    "Не подвёл меня жизненный опыт."
    "9S забрал свою порцию и принялся осматривать зал."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Семён, вон там два места свободных."
    "Я посмотрел в указанную сторону."
    "За небольшим столиком возле окна сидела 2B."
    "Она уже успела приступить к обеду."
    ns_semyon "Ну, пошли."
    "Мы подошли к столу, и 9S остановился рядом с одним из свободных стульев."
    $ ns_reveal_name('nines')
    ns_nines "2B, можно к тебе?"
    "Девушка подняла голову и посмотрела на нас."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Конечно."
    "Она немного подвинула стакан, освобождая место для наших подносов."
    "Я сел напротив неё, а 9S устроился сбоку от меня."
    ns_semyon "Приятного аппетита."
    $ ns_reveal_name('twob')
    ns_twob "Взаимно."
    "Я взял ложку и принялся за суп."
    "Тем временем 9S посмотрел на 2B."
    $ ns_reveal_name('nines')
    ns_nines "Кстати, я ещё приёмник починил!"
    "Она отложила вилку."
    $ ns_reveal_name('twob')
    ns_twob "Тот, который ты вчера забрал из клуба?"
    $ ns_reveal_name('nines')
    ns_nines "Да!"
    ns_nines "Оказалось, проблема была в контакте возле регулятора громкости."
    $ ns_reveal_name('twob')
    ns_twob "Проверил после ремонта?"
    $ ns_reveal_name('nines')
    ns_nines "Конечно."
    ns_nines "Мы с Семёном ещё музыку слушали перед обедом."
    "2B перевела взгляд на меня."
    $ ns_reveal_name('twob')
    ns_twob "Значит, уже освоились?"
    ns_semyon "Вполне."
    ns_semyon "Теперь у нас в домике имеется собственное радио."
    $ ns_reveal_name('nines')
    ns_nines "Причём рабочее!"
    "Я посмотрел на него."
    ns_semyon "Да, это довольно существенное уточнение."
    "9S улыбнулся и наконец приступил к супу."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "2B некоторое время наблюдала за нами, после чего вернулась к своей тарелке."
    "Я же обратил внимание, что сегодня она пришла без своего листа с поручениями."
    ns_semyon "А ты уже закончила обход?"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Перед обедом передала командующей результаты."
    ns_semyon "И теперь отдыхаешь?"
    $ ns_reveal_name('twob')
    ns_twob "До двух часов у меня свободное время."
    "Надо же."
    "Оказывается, она тоже иногда отдыхает."
    "Я доел суп и придвинул к себе тарелку с картошкой."
    "9S тем временем попробовал компот."
    $ ns_reveal_name('nines')
    ns_nines "Сегодня вкуснее, чем вчера."
    ns_semyon "А вчера какой был?"
    $ ns_reveal_name('nines')
    ns_nines "Яблочный."
    "Я сделал глоток из своего стакана."
    ns_semyon "Так этот тоже яблочный."
    "9S внимательно посмотрел на содержимое стакана."
    $ ns_reveal_name('nines')
    ns_nines "Но яблок сегодня больше."
    "Я заглянул в собственный стакан."
    "На дне действительно плавали несколько кусочков яблока."
    ns_semyon "Ладно."
    ns_semyon "Аргумент принимается."
    "2B посмотрела на стакан 9S."
    $ ns_reveal_name('twob')
    ns_twob "Возможно, тебе просто досталось больше при раздаче."
    "9S немного задумался."
    $ ns_reveal_name('nines')
    ns_nines "Тоже вероятно."
    "Я положил вилку на край тарелки."
    ns_semyon "Господи, мы сейчас ещё статистику по компоту собирать начнём."
    $ ns_reveal_name('nines')
    ns_nines "А ведь можно!"
    ns_semyon "Нет."
    "2B опустила взгляд на свою тарелку."
    "На мгновение мне показалось, что уголки её губ приподнялись."
    "Однако, когда она снова посмотрела на нас, выражение её лица было совершенно обычным."
    jump ns_ed_1_02178
