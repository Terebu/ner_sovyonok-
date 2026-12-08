# -*- coding: utf-8 -*-
label ns_ed_3_02199:
    pass
    $ save_name = "Слияние веток"
    $ ns_d1_scene_name = "Слияние веток"
    $ ns_v611_scene = "Слияние веток"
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
    "21O разделила выбранные книги на несколько небольших стопок."
    "Первый том она положила поверх остальных произведений для чтения вслух."
    "Второй разместила среди книг, предназначенных для свободного просмотра."
    ns_semyon "Это всё под навес мастерской понесём?"
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "9S утром освободил там стол."
    "Она отделила четыре книги, среди которых оказались оба тома."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Можешь взять эти?"
    ns_twentyone "Остальные я принесу сама."
    ns_twentyone "Заодно заберу журнал выдачи."
    "Я сложил книги так, чтобы отремонтированный том оказался сверху и на него ничего не давило."
    ns_semyon "Куда именно положить?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "На свободный стол у стены под навесом."
    ns_twentyone "Подальше от инструментов."
    ns_twentyone "Если 9S будет там, предупреди его."
    ns_semyon "Хорошо."
    "Она положила поверх книг лист с названиями выбранных произведений."
    $ ns_reveal_name('twentyone')
    ns_twentyone "И это оставь рядом, пожалуйста."
    "Я придержал лист ладонью."
    ns_semyon "Доставим в лучшем виде."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O улыбнулась и открыла передо мной дверь."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Спасибо, Семён."
    ns_semyon "Не за что."
    ns_semyon "Увидимся вечером."
    $ ns_reveal_name('twentyone')
    ns_twentyone "До встречи."
    hide ns_ed_frame
    $ ns_background('ext_library_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Спустившись с крыльца, я перехватил книги поудобнее и направился к мастерской."
    "После прохладной библиотеки солнце показалось особенно жарким."
    "Ветер несколько раз пытался приподнять лежавший сверху лист, поэтому остаток пути мне пришлось придерживать его большим пальцем."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg04_workshop_awning_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Под навесом мастерской действительно стоял свободный стол."
    "На противоположной стороне лежали инструменты и несколько деревянных деталей, однако поверхность возле стены была чистой."
    "Из открытой двери показался Девятка."
    "Заметив меня с книгами, он подошёл ближе."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, это для вечерних чтений?"
    ns_semyon "Ага."
    ns_semyon "21O попросила оставить здесь."
    "Он указал на свободный стол."
    $ ns_reveal_name('nines')
    ns_nines "Вот сюда."
    ns_nines "Я специально освободил."
    "Я подошёл к столу и осторожно опустил книги."
    "Сняв лежавший сверху лист, разложил оба тома рядом, а остальные сборники положил возле них."
    "Затем прижал край листа одной из книг, чтобы его не унесло ветром."
    ns_semyon "Вот эти для чтения, а второй том — чтобы желающие могли посмотреть самостоятельно."
    ns_semyon "21O ещё остальные принесёт."
    "Девятка заглянул в список."
    $ ns_reveal_name('nines')
    ns_nines "Понятно."
    ns_nines "Тогда пока ничего сюда больше ставить не буду."
    "Он отодвинул пустую коробку, стоявшую на соседнем краю стола."
    "Я ещё раз посмотрел на отремонтированный том."
    "Обложка лежала ровно, ни одна книга на неё не давила."
    ns_semyon "Всё."
    ns_semyon "Груз доставлен."
    $ ns_reveal_name('nines')
    ns_nines "Спасибо!"
    ns_semyon "Тогда увидимся вечером."
    $ ns_reveal_name('nines')
    ns_nines "Ага!"
    "Он вернулся в мастерскую."
    "Я же вышел из-под навеса и посмотрел на часы."
    "До ужина ещё оставалось время, но возвращаться в библиотеку за следующей партией книг не требовалось."
    "О ней 21O собиралась позаботиться сама."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я направился по основной аллее в сторону площади."
    "Руки наконец были свободны."
    "Интересно, что всё-таки выберут для вечерних чтений?"
    "Вчера меня гораздо больше занимало количество зрительских мест, а сегодня уже хотелось узнать, что именно будут читать сидящим на этих местах людям."
    "Пожалуй, теперь у меня появился ещё один повод прийти на эстраду."
    jump ns_ed_3_03008
    jump ns_ed_3_02250
