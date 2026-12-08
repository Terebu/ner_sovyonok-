# -*- coding: utf-8 -*-
label ns_ed_1_02629:
    pass
    $ save_name = "Сцена 3. Полдник"
    $ ns_d1_scene_name = "Сцена 3. Полдник"
    $ ns_v611_scene = "Сцена 3. Полдник"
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
    "После того как мы закончили с пересадкой, пришлось немного привести себя в порядок."
    "Земля успела забиться под ногти, а на ладонях остались тёмные следы от грунта."
    "Хорошо, что неподалёку находились умывальники."
    "Я тщательно вымыл руки, стараясь избавиться от остатков земли, и подождал, пока 6O закончит."
    "Девушка вытерла ладони и посмотрела на меня."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_sixo "Ну что, теперь можно и перекусить!"
    ns_semyon "Согласен."
    ns_semyon "После такой работы даже обычный полдник выглядит заманчиво."
    "Мы направились к столовой."
    "К этому времени жара уже успела основательно разогреть лагерные дорожки."
    "Воздух над землёй казался неподвижным, а под деревьями было заметно прохладнее."
    "Впрочем, стоило приблизиться к столовой, как мысли о жаре постепенно уступили место куда более приятным."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Надеюсь, сегодня булочки!"
    ns_semyon "А вчера что было?"
    $ ns_reveal_name('sixo')
    ns_sixo "Печенье."
    ns_sixo "Тоже вкусное, но булочки мне больше нравятся."
    "Она произнесла это с таким воодушевлением, словно от сегодняшнего меню зависел весь оставшийся день."
    ns_semyon "Ну, тогда будем надеяться, что тебе повезёт."
    "Девушка поднялась по ступенькам и открыла дверь."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "Внутри было заметно прохладнее."
    "Столовая наполнилась голосами пионеров, звоном посуды и негромким стуком передвигаемых стульев."
    "После нескольких часов на солнце это место действительно напоминало небольшой оазис."
    "На раздаче действительно оказались булочки."
    "К ним полагался компот."
    "От свежей выпечки исходил приятный сладковатый запах, в котором угадывалась ваниль."
    "6O довольно повернулась ко мне."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Повезло!"
    ns_semyon "Поздравляю."
    ns_semyon "День окончательно удался."
    "Получив свои порции, мы заняли свободный столик возле окна."
    "Я поставил стакан с компотом рядом с тарелкой и взял булочку."
    "Она ещё сохраняла тепло."
    "Когда я отломил небольшой кусочек, наружу показалось повидло."
    "6O тем временем уже успела попробовать свою порцию."
    $ ns_reveal_name('sixo')
    ns_sixo "М-м!"
    ns_sixo "Ещё тёплая!"
    "Я посмотрел на булочку, затем откусил сам."
    "Вообще-то я не относился к людям, которые способны часами обсуждать достоинства выпечки."
    "Но в данном случае пришлось признать, что она действительно получилась неплохой."
    ns_semyon "Ладно, признаю."
    ns_semyon "Свежая выпечка здесь вполне достойная."
    "6O заглянула внутрь своей булочки."
    $ ns_reveal_name('sixo')
    ns_sixo "А внутри ещё и повидло!"
    ns_semyon "Ты их раньше никогда не ела?"
    $ ns_reveal_name('sixo')
    ns_sixo "Именно такие — нет."
    "Она немного повернула булочку, чтобы начинка не вытекала наружу."
    "Затем посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "А у тебя дома часто такое готовят?"
    "Я задумался."
    "Если честно, домашняя выпечка не относилась к числу вещей, которые регулярно появлялись на нашей кухне."
    ns_semyon "Дома у меня подобное преимущественно покупают."
    $ ns_reveal_name('sixo')
    ns_sixo "А сам готовить умеешь?"
    ns_semyon "Если не слишком сложное."
    ns_semyon "Яичницу, макароны."
    ns_semyon "Иногда даже получается что-нибудь съедобное."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O улыбнулась."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "А выпечку пробовал делать?"
    ns_semyon "Нет."
    ns_semyon "С ней у меня отношения исключительно потребительские."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O рассмеялась."
    "Она посмотрела на оставшуюся половину булочки, словно пыталась понять, насколько сложным может быть её приготовление."
    $ ns_reveal_name('sixo')
    ns_sixo "Я бы хотела попробовать."
    ns_sixo "Интересно ведь, как из обычной муки получается что-то настолько вкусное."
    ns_semyon "Если решишься, позови."
    ns_semyon "Дегустатор из меня гораздо лучше, чем повар."
    $ ns_reveal_name('sixo')
    ns_sixo "Договорились!"
    "Я отпил компота."
    "Вот так ненавязчиво можно обеспечить себе дополнительное питание до конца смены."
    "Главное — вовремя предложить свои услуги."
    "6O тем временем доела булочку и аккуратно собрала оставшиеся крошки на тарелку."
    $ ns_reveal_name('sixo')
    ns_sixo "Ну что, теперь в библиотеку?"
    ns_semyon "Пойдём, пока ты себе ещё какое-нибудь занятие не нашла."
    "Девушка рассмеялась и поднялась из-за стола."
    "Мы отнесли посуду и вышли из столовой."
    jump ns_ed_1_02672
