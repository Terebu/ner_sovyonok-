# -*- coding: utf-8 -*-
label ns_ed_3_05371:
    pass
    $ save_name = "D3-07D — Снова косички"
    $ ns_d1_scene_name = "D3-07D — Снова косички"
    $ ns_v611_scene = "D3-07D"
    # Музыкальный акцент: Возвращение к привычному облику 6O.
    play music "mods/Nier sovyonok/audio/ost/bloom.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["bloom"])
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
    "Я убрал правую руку с перил и посмотрел на Девятку, ожидавшего меня возле двери."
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
    "Девушка сидела одна."
    "Я узнал её по двум косичкам, лежавшим у неё на плечах."
    ns_semyon "Девятка, подожди."
    ns_semyon "Это ведь 6O?"
    "Он посмотрел в сторону скамейки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Да, похоже на неё."
    ns_semyon "Давай подойдём."
    "Мы свернули к площади."
    hide ns_ed_frame
    $ ns_background('ext_square_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Услышав наши шаги, 6O подняла голову."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Семён!"
    "Она сразу поднялась со скамейки и сделала шаг навстречу, однако, заметив повязку на моём запястье, остановилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Как рука?"
    "Я немного приподнял её."
    ns_semyon "Уже лучше."
    ns_semyon "Попола обработала."
    "Девушка заметно расслабилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо…"
    "Я посмотрел на неё."
    "Теперь на 6O снова была привычная пионерская форма."
    ns_semyon "Снова косички."
    "Она удивлённо коснулась одной из них."
    $ ns_reveal_name('sixo')
    ns_sixo "А…"
    ns_sixo "Да."
    ns_sixo "Уже успела привести себя в порядок."
    ns_semyon "Тебе так привычнее."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O улыбнулась и посмотрела на освободившееся место на скамейке."
    $ ns_reveal_name('sixo')
    ns_sixo "Хочешь посидеть?"
    "Я повернулся к Девятке."
    ns_semyon "Не возражаешь, если немного задержимся?"
    show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Конечно."
    ns_nines "Я здесь подожду."
    "Он устроился на ближайшей скамейке, а я сел рядом с 6O."
    "Девушка принялась перебирать кончик косички."
    "Некоторое время мы сидели молча."
    "Я посмотрел на фонарь."
    "Свет падал на наши ноги и на дорожку перед скамейкой."
    "Никаких серых стен, обломков или металлических ограждений."
    "Просто площадь."
    ns_semyon "Хотел ещё раз сказать тебе спасибо."
    ns_semyon "Теперь уже спокойно."
    "6O посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "За что?"
    ns_semyon "За то, что дорогу показала."
    ns_semyon "Если бы не твой столбик возле ограды, я бы полез прямо через обломки."
    "Она опустила взгляд."
    $ ns_reveal_name('sixo')
    ns_sixo "Я так боялась, что ты меня не услышишь…"
    ns_semyon "Услышал."
    ns_semyon "Ты ведь всё довольно понятно объяснила."
    ns_semyon "Сначала к столбику, потом налево."
    "Девушка подняла голову и улыбнулась."
    $ ns_reveal_name('sixo')
    ns_sixo "Почти как сегодня с карточками."
    ns_semyon "Только загадок поменьше хотелось бы."
    "Она негромко рассмеялась."
    ns_semyon "А ещё желательно, чтобы никто не ходил следом и не повторял одно и то же слово."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_shy_upset',):
        show ns_ed_sixo pioneer_shy_upset as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O перестала улыбаться."
    "Её пальцы снова принялись перебирать кончик косички."
    "Я понял, что напоминать об этом, наверное, не стоило."
    ns_semyon "Ты сама-то как?"
    $ ns_reveal_name('sixo')
    ns_sixo "До сих пор страшновато."
    "Она посмотрела на меня."
    $ ns_reveal_name('sixo')
    ns_sixo "А тебе?"
    ns_semyon "Тоже."
    "Девушка немного помедлила."
    ns_sixo "Даже сейчас?"
    ns_semyon "Ага."
    ns_semyon "Хотя вроде уже всё закончилось."
    "Она кивнула."
    ns_sixo "У меня так же."
    "Мы ещё немного посидели."
    "С площади хорошо просматривались освещённые дорожки."
    "Время от времени по одной из них проходил кто-нибудь из пионеров."
    "Я невольно прислушивался к их шагам."
    "Обыкновенные человеческие шаги."
    "Без металлического стука."
    "В какой-то момент 6O перестала перебирать волосы и положила руки на колени."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, а завтра мы ещё поговорим?"
    ns_semyon "Давай."
    ns_semyon "Сегодня у меня уже голова плохо соображает."
    $ ns_reveal_name('sixo')
    ns_sixo "У меня тоже."
    "Она улыбнулась."
    "Я посмотрел на Девятку."
    "Он по-прежнему ждал нас на соседней скамейке."
    ns_semyon "Наверное, действительно пора домой."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я поднялся, стараясь не опираться на повреждённую руку."
    "6O встала следом."
    "Девятка тоже поднялся и подошёл к нам."
    $ ns_reveal_name('nines')
    ns_nines "Ну что, теперь домой?"
    ns_semyon "Да."
    ns_semyon "Пойдём."
    "До развилки мы шли втроём."
    "6O держалась рядом со мной, время от времени поглядывая на освещённые окна домиков."
    "Добравшись до поворота, она остановилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Мне сюда."
    ns_sixo "Спокойной ночи, Семён."
    ns_semyon "Спокойной."
    "Девушка помахала нам рукой и свернула к своему домику."
    "Я проводил её взглядом."
    "Теперь в темноте особенно хорошо были видны две знакомые светлые косички."
    "Мне стало немного спокойнее."
    "Мы с Девяткой пошли дальше по освещённой дорожке."
    jump ns_ed_3_05693
    jump ns_ed_3_05438
