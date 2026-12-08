# -*- coding: utf-8 -*-
label ns_ed_3_01075:
    pass
    $ save_name = "D3-03B — Он всё равно прочитал"
    $ ns_d1_scene_name = "D3-03B — Он всё равно прочитал"
    $ ns_v611_scene = "D3-03B"
    # Музыкальный акцент: Публичное чтение 9S: музыка не заслоняет рассказ.
    stop music fadeout 2.0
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
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я обошёл зрительские ряды и направился к боковой части сцены."
    "Два стула, которые мы оставили утром, по-прежнему стояли возле стены."
    "А вот провод теперь был аккуратно уложен вдоль края эстрады."
    "Я даже специально посмотрел под ноги, проходя мимо ступенек."
    "Ничего."
    "Прогресс налицо."
    "Самого Девятки поблизости не оказалось."
    "Я уже собирался сходить за ним в мастерскую, когда услышал знакомый голос со стороны сцены."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Семён!"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Он спускался по ступенькам, держа под мышкой какую-то книгу."
    "Подойдя ближе, сосед указал на стулья."
    $ ns_reveal_name('nines')
    ns_nines "С проводом закончил."
    ns_nines "Теперь их можно переносить."
    ns_semyon "Оборудование тоже проверил?"
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Всё работает."
    ns_nines "Только перед вечерними чтениями ещё раз посмотрю."
    "Я обратил внимание на книгу в его руках."
    "Тёмная обложка показалась знакомой."
    ns_semyon "Погоди."
    ns_semyon "Это же твой слон?"
    "Девятка приподнял книгу, позволяя мне прочитать название."
    "«Чёрный слон»."
    $ ns_reveal_name('nines')
    ns_nines "Да!"
    ns_nines "Сегодня 21O попросила принести что-нибудь для чтений."
    ns_nines "Я предложил этот рассказ."
    ns_semyon "И будешь читать перед всеми?"
    $ ns_reveal_name('nines')
    ns_nines "Сегодня согласился."
    ns_nines "Правда, сначала хочу попробовать прочитать отрывок вслух."
    ns_nines "Послушать, как он вообще звучит со сцены."
    "Он посмотрел в сторону зрительских рядов."
    "На одной из скамеек сидели несколько пионеров с книгами, а возле ступенек стояла 21O с раскрытой тетрадью."
    $ ns_reveal_name('nines')
    ns_nines "Она предложила сейчас устроить небольшую пробу."
    ns_nines "Кто уже пришёл со своими книгами, сможет почитать перед остальными."
    ns_semyon "А вечером уже перед всем лагерем?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Если, конечно, ничего не перепутаю."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_neutral',):
        show ns_ed_nines pioneer_reading_neutral as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Он открыл книгу на отмеченной закладкой странице."
    $ ns_reveal_name('nines')
    ns_nines "Вчера тебе понравилось начало, поэтому решил взять именно этот рассказ."
    "Я вспомнил смотрителя станции, который совершенно спокойно отнёсся к появлению слона на платформе."
    ns_semyon "Только ты мне, помнится, обещал не читать дальше без меня."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Поэтому я и выбрал тот же рассказ."
    ns_nines "Будет возможность вместе узнать, что дальше произошло."
    ns_semyon "Смотри, я запомнил."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Он рассмеялся и закрыл книгу, оставив закладку на прежнем месте."
    "Со стороны сцены нас окликнула 21O."
    show ns_ed_nines pioneer_idle_happy as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "9S, через несколько минут можешь начинать."
    ns_twentyone "Первый участник уже заканчивает."
    "Сосед повернулся к ней."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо!"
    ns_nines "Сейчас подойду."
    "Затем снова посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Придёшь послушать?"
    "Я перевёл взгляд на два оставшихся стула."
    "Перенести их нужно было к дальнему краю зрительских рядов, где ещё утром оставили место для дополнительных сидений."
    "Неподалёку стоял пионер, помогавший нам расставлять скамейки."
    "Он как раз закончил относить пустую коробку к стене."
    "Можно было попросить его помочь со стульями и успеть к началу чтения."
    "С другой стороны, я ведь сам вернулся сюда, чтобы закончить эту работу."
label ns_ed_3_01121:
    pass
    menu:
        "С самого начала":
            jump ns_ed_3_01124
        "Последняя страница отрывка":
            jump ns_ed_3_01239
    jump ns_ed_3_01124
