# -*- coding: utf-8 -*-
label ns_ed_1_02785:
    pass
    $ save_name = "Сцена 5. Маленькие планы"
    $ ns_d1_scene_name = "Сцена 5. Маленькие планы"
    $ ns_v611_scene = "Сцена 5. Маленькие планы"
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
    "Мы ещё довольно долго просидели в библиотеке."
    "6O изучала условия выращивания разных цветов и время от времени просила меня придержать страницы, пока записывала что-нибудь в блокнот."
    "21O же вернулась к своим читательским карточкам, но периодически отвлекалась, когда у нас возникали вопросы."
    "В какой-то момент 6O закрыла одну из книг и довольно посмотрела на свои записи."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Кажется, всё придумала!"
    "Она повернула блокнот ко мне."
    "На странице теперь красовалась вполне понятная схема клумбы с подписанными названиями растений."
    ns_semyon "Ну, осталось только дождаться, когда всё это вырастет."
    "6O посмотрела на рисунок."
    $ ns_reveal_name('sixo')
    ns_sixo "Вот это самое сложное."
    ns_semyon "Выращивать?"
    $ ns_reveal_name('sixo')
    ns_sixo "Ждать!"
    "Я рассмеялся."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Девушка ещё раз осмотрела записи, после чего закрыла блокнот и взяла книгу о цветоводстве."
    $ ns_reveal_name('sixo')
    ns_sixo "21O, можно я эту возьму с собой?"
    "21O отложила ручку."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Конечно."
    ns_twentyone "Вторую оставь здесь."
    "6O принесла обе книги к её столу."
    "21O оформила выдачу одной, а другую отложила, чтобы позднее вернуть на полку."
    "Получив книгу обратно, 6O прижала её к груди."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо большое!"
    ns_sixo "Ты меня очень выручила."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Не за что."
    ns_twentyone "Только постарайся не испачкать страницы землёй."
    "Девушка посмотрела на свои руки."
    "Несмотря на то, что мы умывались перед полдником, под ногтями у неё всё ещё оставалось немного земли."
    $ ns_reveal_name('sixo')
    ns_sixo "Обещаю, буду читать дома!"
    "21O слегка улыбнулась."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "В таком случае возражений нет."
    "Я поднялся со стула и задвинул его под стол."
    ns_semyon "Ладно, не будем больше мешать."
    "21O посмотрела на меня."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Заходи, если понадобится ещё что-нибудь."
    ns_semyon "Обязательно."
    "6O помахала ей рукой, и мы направились к выходу."
    hide ns_ed_frame
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Оказавшись на улице, девушка раскрыла блокнот и ещё раз посмотрела на нарисованную схему."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Знаешь, я, наверное, сегодня уже ничего сажать не буду."
    ns_sixo "Сначала дома всё внимательно прочитаю."
    "Она закрыла блокнот и убрала его в карман."
    ns_semyon "Правильно."
    ns_semyon "А то скоро ты начнёшь клумбы даже во сне проектировать."
    "6O засмеялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Возможно!"
    "Мы спустились с крыльца и пошли в сторону жилых домиков."
    "По дороге девушка время от времени поглядывала на обложку книги."
    $ ns_reveal_name('sixo')
    ns_sixo "Кстати, спасибо, что сходил со мной."
    ns_semyon "Да не за что."
    ns_semyon "Самому было интересно."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда завтра обязательно покажу тебе, что решила посадить!"
    ns_semyon "Хорошо."
    ns_semyon "Только дай сначала проснуться."
    "Она улыбнулась."
    "Добравшись до развилки, 6O остановилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Я тогда к себе."
    ns_sixo "Хочу ещё до ужина немного почитать."
    ns_semyon "Давай."
    ns_semyon "Увидимся в столовой."
    $ ns_reveal_name('sixo')
    ns_sixo "Ага!"
    ns_sixo "До встречи, Семён!"
    "Она помахала мне рукой и направилась к домикам."
    "Я остался на развилке."
    "До ужина ещё было время, хотя солнце уже постепенно опускалось, а жара становилась не такой ощутимой."
    "Со стороны спортивной площадки доносились редкие удары мяча."
    "Я посмотрел сначала в ту сторону, затем на дорожку, ведущую к нашему домику."
    "Теперь, когда на улице наконец стало приятно, можно было ещё немного прогуляться."
    "Хотя и перспектива полежать на кровати с книгой выглядела весьма заманчиво."
label ns_ed_1_02844:
    pass
    menu:
        "Задержаться у спортивной площадки":
            jump ns_ed_1_02847
        "Вернуться в домик и отдохнуть":
            jump ns_ed_1_02957
    jump ns_ed_1_02847
