# -*- coding: utf-8 -*-
label ns_ed_3_05438:
    pass
    $ save_name = "D3-07E — Нет готового ответа"
    $ ns_d1_scene_name = "D3-07E — Нет готового ответа"
    $ ns_v611_scene = "D3-07E"
    # Музыкальный акцент: Неготовый ответ 21O.
    play music "mods/Nier sovyonok/audio/ost/green_tea.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["green_tea"])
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
    "Я убрал правую руку с перил и повернулся к Девятке, ожидавшему меня возле двери."
    ns_semyon "Пойдём."
    ns_semyon "Только не спеша."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    "Мы спустились с крыльца и направились по основной аллее."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Когда проходили мимо мастерской, я заметил свет под навесом."
    "Возле одного из длинных столов стояла 21O. Она складывала оставшиеся после вечерних чтений карточки в картонную коробку."
    ns_semyon "Девятка, давай на минутку остановимся."
    "Он проследил за моим взглядом."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Конечно."
    "Мы свернули с дорожки и подошли к навесу."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg04_workshop_awning_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    "Услышав наши шаги, 21O подняла голову."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Семён?"
    ns_twentyone "Как твоё запястье?"
    "Я показал ей повязку."
    ns_semyon "Уже обработали."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    "Она положила последнюю карточку в коробку и закрыла крышку."
    "Затем заметила, что я смотрю на скамейку возле стола."
    "21O отодвинула стоявшую на ней соседнюю коробку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хочешь присесть?"
    ns_semyon "Если можно."
    "Я посмотрел на Девятку."
    ns_semyon "Подождёшь немного?"
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Я у входа постою."
    "Девятка отошёл к деревянной опоре навеса, а я устроился на освободившемся месте."
    "21O села рядом."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хочешь о чём-нибудь поговорить?"
    "Я посмотрел на свои руки."
    ns_semyon "Только давай сегодня без вопросов, на которые от меня ждут правильного ответа."
    "Она немного повернулась ко мне."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Можем вообще не разговаривать."
    ns_semyon "Давай пока так."
    "Я откинулся на спинку скамейки."
    "Несколько минут мы просидели в тишине."
    "Из мастерской доносилось тихое тиканье настенных часов."
    "На столе лежала забытая кем-то бумажная закладка."
    "Ветер время от времени приподнимал её край, пока 21O не наклонилась вперёд и не прижала его пустой коробкой."
    "После этого она снова устроилась на скамейке."
    "Я посмотрел на её руки."
    ns_semyon "Помнишь, как ты остановила меня перед той решёткой?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Конечно."
    ns_semyon "Ты ведь могла просто сказать, чтобы я шёл за тобой."
    ns_semyon "Но вместо этого показала, куда поставить ногу."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Мне было важно, чтобы ты сам увидел опору."
    "Я опустил взгляд на свои ботинки."
    "На подошвах ещё оставалась светлая бетонная пыль."
    ns_semyon "Вот бы завтра с остальным так же получилось."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_reserved_thoughtful',):
        show ns_ed_twentyone pioneer_reserved_thoughtful as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O задумалась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Завтра мы сможем сравнить ваши наблюдения со схемой лагеря."
    ns_twentyone "Посмотреть, какие участки действительно совпадают."
    ns_semyon "А если ничего не поймём?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Значит, оставим вопрос открытым."
    "Она посмотрела на меня."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Необязательно находить ответ только потому, что очень хочется его получить."
    ns_semyon "Даже если этот вопрос касается тебя самого?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Даже тогда."
    "Я немного помолчал."
    "Пожалуй, именно это давалось мне труднее всего."
    "Хотелось немедленно разобраться во всём произошедшем, получить исчерпывающие объяснения и наконец перестать думать о том, что может случиться завтра."
    "Однако даже Девятка, который явно разбирался в том оборудовании лучше меня, не мог сказать, почему я оказался в городе."
    ns_semyon "Ладно."
    ns_semyon "Попробуем завтра."
    "21O кивнула."
    "Мы снова замолчали."
    "Никто не требовал от меня немедленно определиться с тем, как теперь относиться к остальным обитателям лагеря."
    "Да и сама 21O не пыталась продолжить разговор только ради того, чтобы заполнить тишину."
    "Я посмотрел в сторону Девятки."
    "Он по-прежнему стоял возле входа под навес, прислонившись плечом к деревянной опоре."
    "Заметив мой взгляд, он помахал мне рукой."
    "Я поднялся со скамейки."
    ns_semyon "Ладно."
    ns_semyon "Пора домой."
    ns_semyon "Спасибо, что позволила просто посидеть."
    if renpy.showing('ns_d1_twentyone') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twentyone') != ('pioneer_relaxed_subtle_smile',):
        show ns_ed_twentyone pioneer_relaxed_subtle_smile as ns_d1_twentyone at renpy.get_at_list('ns_d1_twentyone')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "21O улыбнулась."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Приходи."
    ns_twentyone "Для этого необязательно брать книгу."
    ns_semyon "Буду иметь в виду."
    "Она осталась под навесом и придвинула к себе вторую коробку, которую ещё предстояло разобрать."
    "Я остановился возле стола."
    ns_semyon "Спокойной ночи."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Спокойной ночи, Семён."
    "Подойдя к Девятке, я ещё раз оглянулся."
    "21O открыла коробку и принялась разбирать её содержимое."
    $ ns_reveal_name('nines')
    ns_nines "Отдохнул?"
    ns_semyon "Немного."
    ns_semyon "Пойдём."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы вернулись на основную аллею."
    "До нашего домика оставалось совсем недалеко."
    jump ns_ed_3_05693
    jump ns_ed_3_05508
