# -*- coding: utf-8 -*-
label ns_ed_3_02481:
    pass
    $ save_name = "D3-03G — Весной или с веслом"
    $ ns_d1_scene_name = "D3-03G — Весной или с веслом"
    $ ns_v611_scene = "D3-03G"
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
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я решил поискать Деволу."
    "Вчера она обещала как-нибудь сыграть мне песню, над которой работала самостоятельно."
    "Конечно, за один вечер она вряд ли успела закончить, но мне было интересно, насколько далеко продвинулась её работа."
    "Для начала решил заглянуть к медпункту."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show ns_ed_cg ed3_d3cg_08_devola_rehearsal as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Ещё на подходе я услышал несколько гитарных аккордов."
    "Звук доносился со стороны крыльца."
    "Девола сидела на скамейке возле входа, положив гитару на колени."
    "Рядом с ней лежал раскрытый гитарный чехол, а поверх него — исписанный лист бумаги."
    "Девушка сыграла несколько аккордов, остановилась и потянулась за листком."
    ns_semyon "Добрый день."
    ns_semyon "Репетируем?"
    "Девола подняла голову."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "О, Семён!"
    ns_devola "Привет!"
    "Она положила лист обратно на чехол."
    $ ns_reveal_name('devola')
    ns_devola "Ага."
    ns_devola "Пытаюсь кое-что доделать."
    ns_semyon "То самое, что вчера показывала?"
    $ ns_reveal_name('devola')
    ns_devola "Именно."
    ns_devola "Правда, пока не совсем получается."
    "Я подошёл ближе и посмотрел на исписанный лист."
    "В верхней части страницы карандашом было выведено название — «У реки»."
    ns_semyon "Уже и название есть."
    $ ns_reveal_name('devola')
    ns_devola "Оно давно было."
    ns_devola "Вот с остальным сложнее."
    "В этот момент дверь медпункта открылась."
    "На крыльцо вышла Попола с полотенцем и небольшой сумкой."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола, я на площадку пошла."
    "Сестра повернулась к ней."
    $ ns_reveal_name('devola')
    ns_devola "Хорошо."
    ns_devola "Надолго?"
    $ ns_reveal_name('popola')
    ns_popola "До ужина, наверное."
    ns_popola "Хочу сегодня ещё немного потренироваться."
    "Заметив меня возле скамейки, Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Здравствуй, Семён."
    ns_semyon "Привет."
    ns_semyon "Удачной тренировки!"
    $ ns_reveal_name('popola')
    ns_popola "Спасибо!"
    "Она посмотрела на гитару в руках сестры."
    $ ns_reveal_name('popola')
    ns_popola "Решила всё-таки сама её исполнить?"
    $ ns_reveal_name('devola')
    ns_devola "Хочу попробовать."
    ns_devola "Только пока постоянно жду, когда ты вступишь."
    "Попола рассмеялась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ну, сегодня тебе придётся справляться без меня."
    $ ns_reveal_name('devola')
    ns_devola "Вот этим и занимаюсь."
    $ ns_reveal_name('popola')
    ns_popola "Тогда удачи!"
    ns_popola "Вечером послушаю."
    "Она спустилась с крыльца и направилась по дорожке в сторону спортивной площадки."
    "Девола проводила её взглядом, после чего повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "Ну что, хочешь услышать, над чем я мучаюсь?"
    ns_semyon "Конечно."
    ns_semyon "Я, собственно, за этим и пришёл."
    "Она переложила гитарный чехол на край скамейки, освободив для меня место."
    $ ns_reveal_name('devola')
    ns_devola "Тогда садись."
    "Я устроился рядом."
    "Девола взяла лист с текстом и положила его на свободный участок скамейки между нами."
    $ ns_reveal_name('devola')
    ns_devola "Мы эту песню изначально для двух голосов придумали."
    ns_devola "Здесь я начинаю, потом Попола вступает, а припев вместе поём."
    "Она указала на несколько строчек, возле которых стояли пометки карандашом."
    $ ns_reveal_name('devola')
    ns_devola "А теперь делаю сольный вариант."
    ns_devola "Его я тебе вчера и показывала: слова те же, но нужно иначе распределить голос и гитару."
    ns_semyon "Сильно переделывать приходится?"
    $ ns_reveal_name('devola')
    ns_devola "Не столько переделывать, сколько привыкать."
    ns_devola "Я уже столько раз играла её вместе с Пополой, что руки сами всё делают."
    "Она поправила положение гитары."
    $ ns_reveal_name('devola')
    ns_devola "Послушай, пожалуйста."
    ns_devola "Особенно после первых двух строчек."
    ns_devola "Если услышишь, что там чего-то не хватает, скажи."
    ns_semyon "Хорошо."
    "Девола провела пальцами по струнам и начала играть."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    "Мелодия оказалась спокойной, с довольно простым гитарным сопровождением."
    "После нескольких вступительных аккордов Девола запела."
    $ ns_reveal_name('devola')
    ns_devola "«Тёплый ветер играет листвой, на воде засыпает дорожка…»"
    "Я прислонился к спинке скамейки и принялся слушать."
    "Первые строчки девушка исполнила вполне уверенно."
    "Однако после второй строчки её голос стих."
    "Гитара продолжала звучать, но следующая строчка почему-то так и не прозвучала."
    "Прошло несколько секунд, прежде чем Девола снова запела."
    "Теперь мне стало понятно, о чём она говорила."
    "Девушка закончила небольшой фрагмент и приглушила струны ладонью."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Ну?"
    ns_semyon "Там после первых строчек довольно большая пауза получилась."
    "Она посмотрела на лист."
    $ ns_reveal_name('devola')
    ns_devola "Вот здесь?"
    "Девола указала на строчку, возле которой было написано имя Пополы."
    ns_semyon "Наверное."
    ns_semyon "Я уже думал, что ты забыла слова."
    "Она рассмеялась."
    $ ns_reveal_name('devola')
    ns_devola "Нет."
    ns_devola "Просто здесь обычно Попола начинает петь, а я продолжаю играть."
    "Девушка взяла карандаш и обвела начало следующей строчки."
    $ ns_reveal_name('devola')
    ns_devola "Нужно самой вступать сразу."
    ns_devola "Иначе действительно получается какая-то дыра."
    ns_semyon "Может, попробуешь ещё раз именно с этого места?"
    $ ns_reveal_name('devola')
    ns_devola "Сейчас."
    "Она сыграла аккорды, подводившие к следующей строчке, и попыталась вступить."
    "Однако снова остановилась."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Вот зараза!"
    "Я невольно рассмеялся."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Чего смеёшься?"
    ns_semyon "Такое ощущение, что ты сама себя перебила."
    $ ns_reveal_name('devola')
    ns_devola "Потому что раньше мне здесь вообще петь не требовалось."
    "Она зачеркнула старую пометку возле имени сестры и поставила рядом небольшую стрелку."
    $ ns_reveal_name('devola')
    ns_devola "Так."
    ns_devola "Теперь попробуем сначала."
    "На этот раз я следил именно за тем местом, где раньше вступала Попола."
    "Девола дошла до знакомого места и, не прекращая играть, сама подхватила следующую строчку."
    "Паузы больше не было."
    "Однако через несколько мгновений моё внимание привлекли уже не аккорды, а слова песни."
    $ ns_reveal_name('devola')
    ns_devola "«Я вернусь к этой речке весной…»"
    "Я нахмурился."
    "Девушка продолжила петь, а я ещё несколько секунд пытался осмыслить услышанное."
    "Когда она закончила, я посмотрел на лежавший между нами лист."
    stop music fadeout 2
    ns_semyon "Подожди."
    ns_semyon "А зачем ты туда с веслом возвращаешься?"
    "Девола повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "С чем?"
    ns_semyon "С веслом."
    $ ns_reveal_name('devola')
    ns_devola "Весной!"
    "Я наклонился над листком."
    "Действительно, там было написано «весной»."
    ns_semyon "А-а-а…"
    "Девола расхохоталась."
    $ ns_reveal_name('devola')
    ns_devola "Семён!"
    ns_semyon "Ну а что?"
    ns_semyon "Песня про реку."
    ns_semyon "Вполне логично."
    "Она прикрыла лицо ладонью."
    $ ns_reveal_name('devola')
    ns_devola "Я вернусь к этой речке с веслом…"
    "Попытавшись пропеть эту строчку, девушка снова рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Главное — лодку не забыть."
    "Девола согнулась над гитарой от смеха."
    $ ns_reveal_name('devola')
    ns_devola "Всё!"
    ns_devola "Прекрати!"
    ns_devola "Мне ещё вечером это петь!"
    "Я поднял руки."
    ns_semyon "Молчу."
    "Девола перевела дыхание и ещё раз прочитала строчку."
    $ ns_reveal_name('devola')
    ns_devola "Всё."
    ns_devola "Иначе вечером на этом месте смеяться начну."
    "Она подчеркнула слово «весной», отложила карандаш и снова взялась за гриф."
    "Следующая попытка прошла уже без остановок."
    "Девола самостоятельно исполнила ту часть, которую обычно пела Попола, а затем перешла к припеву."
    "На знакомой строчке она посмотрела на меня, едва заметно улыбнувшись, однако продолжила петь."
    "На этот раз я совершенно отчётливо услышал слово «весной»."
    "Когда прозвучал последний аккорд, девушка приглушила струны."
    stop music fadeout 2
    $ ns_reveal_name('devola')
    ns_devola "Ну как теперь?"
    ns_semyon "Теперь всё на месте."
    ns_semyon "И паузы той больше нет."
    $ ns_reveal_name('devola')
    ns_devola "Тогда оставлю так."
    ns_semyon "Сегодня эту песню будешь исполнять?"
    "Девола задумалась."
    "Затем ещё раз просмотрела текст от начала до конца."
    $ ns_reveal_name('devola')
    ns_devola "Да."
    ns_devola "Попробую вечером спеть её одна."
    "Она поправила стрелку возле строчки, которую раньше начинала Попола."
    $ ns_reveal_name('devola')
    ns_devola "Только ещё пару раз нужно сыграть, чтобы окончательно привыкнуть."
    "Я посмотрел на часы."
    "До ужина оставалось достаточно времени."
    "Можно было ещё посидеть здесь и послушать, как она репетирует."
    "Хотя свою первоначальную задачу я, судя по всему, уже выполнил."
label ns_ed_3_02625:
    pass
    menu:
        "Предложить остаться и послушать ещё":
            jump ns_ed_3_02628
        "Пожелать удачной репетиции и попрощаться":
            jump ns_ed_3_02694
    jump ns_ed_3_02628
