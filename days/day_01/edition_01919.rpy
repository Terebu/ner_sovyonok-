# -*- coding: utf-8 -*-
label ns_ed_1_01919:
    pass
    $ save_name = "Сцена 3. Музыка из старой коробки"
    $ ns_d1_scene_name = "Сцена 3. Музыка из старой коробки"
    $ ns_v611_scene = "Сцена 3. Музыка из старой коробки"
    # Музыкальный акцент: Старый приёмник и увлечённый технический разговор с 9S.
    play music "mods/Nier sovyonok/audio/ost/coffee_jelly.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["coffee_jelly"])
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
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 2948: Переход: dissolve
    # DOCX служебная ремарка, абзац 2949: Фон: ext_houses_day — дорожка к жилому домику № 12, солнечный день (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 2950: Звук: из открытого окна домика доносится тихая музыка со слабым треском старого радио
    # DOCX 3.0: абзац 2951
    "Подходя к нашему домику, я услышал, что из открытого окна играет музыка."
    # DOCX 3.0: абзац 2952
    "Сначала она была совсем тихой, но с каждым шагом становилась разборчивее — старая мелодия, сквозь которую иногда проскакивал сухой треск эфира."
    play sound "sound/sfx/radio_squelch_1.ogg" noloop volume 0.03341950
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    # DOCX 3.0: абзац 2953
    "Я остановился у крыльца."
    # DOCX 3.0: абзац 2954
    "Девятка уже вернулся, что ли?"
    # DOCX 3.0: абзац 2955
    "Я поднялся по ступенькам и потянул ручку."
    # DOCX 3.0: абзац 2956
    "Дверь оказалась не заперта."
    play sound "sound/sfx/open_door_1.ogg" noloop volume .25
    hide ns_ed_frame
    $ ns_background('int_ns_d3_bg05_cabin_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_day')
    # DOCX служебная ремарка, абзац 2957: Переход: dissolve
    # DOCX служебная ремарка, абзац 2958: Новая сцена / фон (нет в оригинальном БЛ): интерьер пионерского домика № 12, солнечный день (описан в Сцене 3; на письменном столе стоит уже собранный советский радиоприёмник с выдвинутой телескопической антенной, рядом раскрытый блокнот и карандаш)
    # DOCX служебная ремарка, абзац 2959: Спрайт: 9S сидит за столом возле радиоприёмника (довольный, оживлённый)
    # DOCX служебная ремарка, абзац 2960: Музыка: негромкая старая песня из динамика радиоприёмника
    # DOCX 3.0: абзац 2961
    "Внутри было светло и тепло."
    # DOCX 3.0: абзац 2962
    "На столе стоял уже полностью собранный радиоприёмник, а рядом сидел 9S."
    # DOCX 3.0: абзац 2963
    "Услышав скрип двери, он сразу обернулся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2964
    ns_nines "О, Семён!"
    # DOCX 3.0: абзац 2964
    ns_nines "Смотри!"
    # DOCX 3.0: абзац 2965
    "Он покрутил регулятор громкости."
    # DOCX 3.0: абзац 2966
    "Громкость менялась без треска."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2967
    ns_nines "Работает!"
    # DOCX 3.0: абзац 2968
    "Я прикрыл дверь и подошёл к столу."
    # DOCX 3.0: абзац 2969
    "Приёмник теперь выглядел как нормальная вещь, а не как вскрытый пациент на операционном столе."
    # DOCX 3.0: абзац 2970
    "Корпус аккуратно собран, задняя крышка прикручена на все винты, ни одного лишнего провода наружу не торчит."
    # DOCX 3.0: абзац 2971
    "Из динамика спокойно шла старая песня — местами пробивалось лёгкое шипение эфира, но слушать оно вообще не мешало."
    # DOCX 3.0: абзац 2972
    "Даже с порога было видно, что 9S не просто ткнул паяльником наугад, а довёл дело до ума."
label ns_ed_1_01939:
    pass
    if not (ns_edition_flags.get('day1_radio_help', -1) == 0):
        jump ns_ed_1_01947
    # DOCX служебная ремарка, абзац 2973: IF Семён помогал диагностировать радиоприёмник утром
    # DOCX 3.0: абзац 2974
    ns_semyon "Всё-таки тот контакт?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2975
    ns_nines "Ага!"
    # DOCX 3.0: абзац 2975
    ns_nines "Перепаял — и звук больше вообще не пропадает."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2978
    ns_nines "Хорошо, что мы утром туда заглянули."
    # DOCX 3.0: абзац 2978
    ns_nines "Я бы иначе опять пошёл проверять всю схему с начала."
    # DOCX 3.0: абзац 2979
    ns_semyon "Зато теперь знаешь, куда смотреть в первую очередь."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 2980
    # LIT31: redundant observation omitted.
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2981
    ns_nines "Точно."
    jump ns_ed_1_01954
label ns_ed_1_01947:
    pass
    if not (ns_edition_flags.get('day1_radio_help', -1) == 1):
        jump ns_ed_1_01954
    # DOCX служебная ремарка, абзац 2982: END
    # DOCX служебная ремарка, абзац 2983: IF Семён не помогал с ремонтом
    # DOCX 3.0: абзац 2984
    ns_semyon "И что с ним в итоге было?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2985
    ns_nines "Трещина в пайке возле регулятора громкости."
    # DOCX 3.0: абзац 2985
    ns_nines "Пришлось снять плату, чтобы её разглядеть."
    # DOCX 3.0: абзац 2986
    "Он постучал пальцем по корпусу."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2987
    ns_nines "Самое противное, что дефект вылезал через раз."
    # DOCX 3.0: абзац 2988
    ns_semyon "Классика."
    # DOCX 3.0: абзац 2988
    ns_semyon "Особенно когда зовёшь кого-нибудь посмотреть, что штука сломана, а она назло начинает работать идеально."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2989
    ns_nines "Вот-вот!"
    # DOCX 3.0: абзац 2990
    # LIT31: redundant observation omitted.
label ns_ed_1_01954:
    pass
    # DOCX служебная ремарка, абзац 2991: END
    # DOCX 3.0: абзац 2992
    "Я снял полотенце с плеча и повесил его на спинку стула сушиться."
    # DOCX 3.0: абзац 2993
    "9S убавил громкость до нормального уровня."
    # DOCX 3.0: абзац 2995
    ns_semyon "Ну, поздравляю с победой над техникой."
    # DOCX 3.0: абзац 2996
    ns_nines "Спасибо!"
    # DOCX 3.0: абзац 2997
    "Он немного отодвинулся от стола, освобождая место."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 2998
    ns_nines "А у тебя как прогулка прошла?"
    # DOCX 3.0: абзац 2999
    "Я придвинул свободный стул и сел напротив."
    # DOCX 3.0: абзац 3000
    ns_semyon "Заглянул на спортплощадку, записался в библиотеку, помог в медпункте."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_surprised',):
        show ns_ed_nines pioneer_idle_surprised as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 3001: Спрайт: 9S — удивлённый, слегка настороженный
    # DOCX 3.0: абзац 3002
    "9S удивлённо поднял брови."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3003
    ns_nines "В медпункте?"
    # DOCX 3.0: абзац 3003
    ns_nines "Что-то случилось?"
    # DOCX 3.0: абзац 3004
    ns_semyon "Да нет, живой."
    # DOCX 3.0: абзац 3004
    ns_semyon "Помогал Деволе с Пополой бельё разбирать."
    # DOCX 3.0: абзац 3005
    "9S сразу выдохнул."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3006
    ns_nines "А, ясно."
    # DOCX 3.0: абзац 3006
    ns_nines "Они ещё утром собирались устроить там учёт."
    # DOCX 3.0: абзац 3007
    ns_semyon "Вот я под раздачу и попал."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3008
    "9S рассмеялся."
    # DOCX 3.0: абзац 3009
    ns_nines "И как тебя туда занесло?"
    # DOCX 3.0: абзац 3010
    ns_semyon "Просто руки помыть зашёл."
    # DOCX 3.0: абзац 3011
    ns_nines "И ты решил вписаться?"
    # DOCX 3.0: абзац 3012
    ns_semyon "Скорее, неосторожно предложил, как сделать проще."
    # DOCX 3.0: абзац 3013
    ns_nines "Помогло?"
    # DOCX 3.0: абзац 3014
    ns_semyon "Ещё как."
    # DOCX 3.0: абзац 3014
    ns_semyon "Через пять минут меня уже перевели из гостей в штатные грузчики."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3015
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3016
    ns_nines "Зато успел поближе познакомиться с Деволой и Пополой."
    # DOCX 3.0: абзац 3017
    ns_semyon "Это да."
    # DOCX 3.0: абзац 3019
    "Из динамика негромко играла музыка, за окном светило солнце и шумели сосны."
    # DOCX 3.0: абзац 3023
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3023
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3024
    "9S подвинул приёмник ближе к краю, чтобы не загораживать стол."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3025
    ns_nines "И как тебе у нас?"
    # DOCX 3.0: абзац 3026
    "Я задумался."
    # DOCX 3.0: абзац 3027
    "Вопрос хороший."
    # DOCX 3.0: абзац 3028
    "С одной стороны, я всё ещё не до конца понимал, куда делись старые обитатели «Совёнка» и почему здесь всё устроено по-другому."
    # DOCX 3.0: абзац 3031
    "А с другой — никто не помнил ни Слави, ни Шурика, ни Ольги Дмитриевны."
    # DOCX 3.0: абзац 3031
    "Для них я был просто новеньким Семёном."
    # DOCX 3.0: абзац 3032
    "Не приходится притворяться, будто в первый раз вижу людей, с которыми прожил уже несколько смен."
    # DOCX 3.0: абзац 3034
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 3035
    "Правда, половина здешних имён всё ещё звучит так, будто меня записали в какой-то технический кружок."
    # DOCX 3.0: абзац 3036
    ns_semyon "Пока вполне нормально."
    # DOCX 3.0: абзац 3036
    ns_semyon "Разве что к вашим именам ещё привыкаю."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX служебная ремарка, абзац 3037: Спрайт: 9S — смеётся
    # DOCX 3.0: абзац 3038
    "9S рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3039
    ns_nines "Неужели настолько странные?"
    # DOCX 3.0: абзац 3040
    ns_semyon "Не странные, просто непривычные."
    # DOCX 3.0: абзац 3041
    ns_nines "А по-моему, обычные."
    # DOCX 3.0: абзац 3042
    ns_semyon "Ну, представь, если бы тебе вместо моего имени пришлось запоминать какой-нибудь дробный индекс."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3043
    "9S моментально сделал серьёзное лицо и задумался."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3044
    ns_nines "Дробный?"
    # DOCX 3.0: абзац 3045
    ns_semyon "Именно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3046
    ns_nines "Например, семь целых две десятых?"
    # DOCX 3.0: абзац 3047
    ns_semyon "Допустим."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3049
    ns_nines "Договорились."
    # DOCX 3.0: абзац 3049
    ns_nines "Буду звать тебя семь целых две десятых."
    # DOCX 3.0: абзац 3050
    ns_semyon "Даже не думай."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3051
    "9S расхохотался ещё громче."
    # DOCX 3.0: абзац 3052
    "Я не удержался от усмешки."
    # DOCX 3.0: абзац 3053
    "Вот ведь зараза."
    # DOCX 3.0: абзац 3054
    ns_semyon "Вообще-то я предпочитаю обычное имя."
    # DOCX 3.0: абзац 3055
    ns_nines "Понял, семь целых две десятых."
    # DOCX 3.0: абзац 3056
    ns_semyon "Девятка!"
    # DOCX 3.0: абзац 3058
    "Злиться на него было невозможно."
    # DOCX 3.0: абзац 3059
    "Тем временем песня закончилась."
    play sound "sound/sfx/radio_squelch_1.ogg" noloop volume 0.06015511
    # DOCX служебная ремарка, абзац 3060: Звук: короткий голос диктора в радиоприёмнике и ровный шум эфира
    # DOCX 3.0: абзац 3061
    "Диктор что-то объявил, и снова пошло лёгкое шипение."
    # DOCX 3.0: абзац 3062
    "9S потянулся к ручке настройки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3063
    ns_nines "Интересно, сколько станций здесь вообще ловится?"
    # DOCX 3.0: абзац 3064
    "Он посмотрел на меня."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3065
    ns_nines "Покрутим?"
label ns_ed_1_01987:
    pass
    menu:
        "Давай покрутим":
            jump ns_ed_1_01990
        "Погоди, интересно, что будет дальше":
            jump ns_ed_1_02027
label ns_ed_1_01990:
    pass
    $ ns_edition_flags['day1_radio_tuning'] = 0
    # DOCX служебная ремарка, абзац 3066: CHOICE
    # DOCX служебная ремарка, абзац 3067: OPTION «Давай покрутим»
    # DOCX служебная ремарка, абзац 3068: OPTION «Погоди, интересно, что будет дальше»
    # DOCX служебная ремарка, абзац 3069: END
    # DOCX служебная ремарка, абзац 3070: Вариант 1. Поиск радиостанций
    # DOCX 3.0: абзац 3071
    ns_semyon "Давай покрутим."
    # DOCX 3.0: абзац 3072
    ns_nines "Хорошо."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3073
    "Он взялся за ручку настройки и медленно повёл стрелку по шкале."
    # DOCX служебная ремарка, абзац 3074: Звук: шипение радиоэфира, обрывки голосов и свист при перестройке частот
    # DOCX 3.0: абзац 3075
    "Голос диктора утонул в помехах."
    # DOCX 3.0: абзац 3076
    "Сначала шли одни обрывки фраз, потом сквозь шипение пробилась другая мелодия."
    # DOCX 3.0: абзац 3077
    "9S остановился и чуть повернул ручку назад."
    # DOCX 3.0: абзац 3078
    "Из динамика чисто заиграла музыка."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3079
    ns_nines "Есть первая."
    # DOCX 3.0: абзац 3080
    "Он открыл лежавший на столе блокнот и записал положение стрелки на шкале."
    # DOCX 3.0: абзац 3081
    "Видно было, что просто «покрутить радио» для него не вариант — всё надо зафиксировать и систематизировать."
    # DOCX 3.0: абзац 3082
    ns_semyon "Ты все частоты записываешь?"
    # DOCX 3.0: абзац 3083
    ns_nines "Ага."
    # DOCX 3.0: абзац 3083
    ns_nines "Чтобы потом не искать вслепую заново."
    # DOCX 3.0: абзац 3084
    ns_semyon "Логично."
    # DOCX 3.0: абзац 3085
    "9S снова взялся за настройку."
    # DOCX 3.0: абзац 3086
    "Через пару секунд поймалась ещё одна станция, но сигнал был слабый — голос диктора то и дело тонул в шипении."
    # DOCX 3.0: абзац 3087
    "9S подвигал ручку туда-сюда, но лучше не стало."
    # DOCX 3.0: абзац 3088
    "Я глянул на выдвинутую телескопическую антенну."
    # DOCX 3.0: абзац 3089
    ns_semyon "Может, антенну покрутить?"
    # DOCX 3.0: абзац 3090
    "9S посмотрел на неё, потом на меня."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3091
    ns_nines "Попробуй."
    # DOCX 3.0: абзац 3092
    "Я осторожно наклонил антенну вбок."
    # DOCX 3.0: абзац 3093
    "Шипение сразу усилилось."
    # DOCX 3.0: абзац 3094
    "Я вернул её обратно и повернул в другую сторону — треск заметно стих."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3095
    ns_nines "Стоп!"
    # DOCX 3.0: абзац 3095
    ns_nines "Вот так, не шевели."
    # DOCX 3.0: абзац 3096
    "Я замер, держа антенну кончиками пальцев."
    # DOCX 3.0: абзац 3097
    "9S подправил ручку на миллиметр, и голос диктора стал совершенно разборчивым."
    # DOCX 3.0: абзац 3098
    ns_semyon "Вроде поймали."
    # DOCX 3.0: абзац 3099
    ns_nines "Есть!"
    # Музыкальный акцент: После настройки приёмника убрать длительную техническую подложку.
    stop music fadeout 2.0
    # DOCX 3.0: абзац 3100
    "Он быстро вписал отметку в блокнот."
    # DOCX 3.0: абзац 3101
    "Я аккуратно отпустил антенну."
    # DOCX 3.0: абзац 3102
    ns_semyon "И что дальше?"
    # DOCX 3.0: абзац 3103
    "9S перевёл взгляд на окно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3104
    ns_nines "Если переставить приёмник ближе к подоконнику, может, ещё пару станций вытянем."
    # DOCX 3.0: абзац 3105
    "Он глянул на меня."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3106
    ns_nines "Перенесём?"
    # DOCX 3.0: абзац 3107
    ns_semyon "Давай."
    # DOCX 3.0: абзац 3108
    "Мы расчистили угол у окна."
    # DOCX 3.0: абзац 3109
    "9S аккуратно поднял приёмник и переставил ближе к стеклу, а я придержал антенну, чтобы не зацепилась за занавеску."
    # DOCX 3.0: абзац 3110
    "Сосед снова медленно повёл стрелку по шкале, а я возился с антенной."
    # DOCX 3.0: абзац 3111
    "Стоило наклонить её на пару сантиметров вправо — и вместо голоса шёл сплошной треск."
    # DOCX 3.0: абзац 3112
    "Стоило вернуть обратно и немного приподнять — из шипения сразу выплывали слова диктора или обрывок гитарного перебора."
    # DOCX 3.0: абзац 3113
    "Выглядели мы со стороны наверняка комично: двое взрослых парней замерли у подоконника с железным прутом и с серьёзными лицами ловят районное радио."
    # DOCX 3.0: абзац 3114
    "Я уже сам просил его чуть приподнять антенну."
    # DOCX 3.0: абзац 3114
    "Хотелось наконец поймать всё, что тут вообще можно было поймать."
    # DOCX 3.0: абзац 3115
    "Наконец прежняя станция снова зазвучала чисто."
    # DOCX 3.0: абзац 3115
    "Девятка уточнил отметку в блокноте."
    # DOCX 3.0: абзац 3116
    "Потом поймалась третья станция — с чистым, ровным сигналом."
    # DOCX 3.0: абзац 3117
    "Мы переглянулись."
    # DOCX 3.0: абзац 3118
    ns_semyon "Ещё одна."
    # DOCX 3.0: абзац 3119
    ns_nines "Ага."
    # DOCX 3.0: абзац 3120
    "Он записал частоту и пошёл дальше."
    # DOCX 3.0: абзац 3121
    "В самом конце шкалы вместо голосов полилась спокойная инструментальная мелодия — без диктора, без рекламы и почти без помех."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3122
    "9S отложил карандаш и довольно оглядел свой список."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3123
    ns_nines "Четыре станции."
    # DOCX 3.0: абзац 3123
    ns_nines "Для такого старого приёмника — отличный результат."
    # DOCX 3.0: абзац 3125
    "Он пробежал глазами по записям и закрыл блокнот."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3126
    ns_nines "Слушай, а завтра можем попробовать собрать внешнюю антенну."
    # DOCX 3.0: абзац 3126
    ns_nines "Если найдём кусок нормального провода."
    # DOCX 3.0: абзац 3127
    ns_semyon "Посмотрим."
    # DOCX 3.0: абзац 3127
    ns_semyon "Может, и выйдет."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3128
    ns_nines "Здорово!"
    # DOCX 3.0: абзац 3130
    "Такими темпами к середине недели наш домик вполне может превратиться в филиал радиорубки."
    # DOCX 3.0: абзац 3131
    "Главное, чтобы на крышу лезть не пришлось — объяснять потом командующей Белой, зачем мы тянем провод от окна до ближайшей сосны, мне точно не хотелось."
    jump ns_ed_1_02059
label ns_ed_1_02027:
    pass
    $ ns_edition_flags['day1_radio_tuning'] = 1
    # DOCX служебная ремарка, абзац 3134: Вариант 2. Послушать передачу
    # DOCX 3.0: абзац 3135
    ns_semyon "Погоди, интересно, что будет дальше."
    # DOCX 3.0: абзац 3136
    "9S убрал руку от ручки настройки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3137
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 3138
    "После объявления диктора заиграла следующая песня."
    # DOCX 3.0: абзац 3139
    "Я откинулся на спинку стула."
    # DOCX 3.0: абзац 3140
    "Музыка спокойно заполнила комнату, изредка похрустывая от помех."
    # DOCX 3.0: абзац 3141
    "9S слушал внимательно, и я тоже не стал лезть с разговорами."
    # DOCX 3.0: абзац 3142
    "Солнце светило прямо на стол."
    # DOCX 3.0: абзац 3142
    "За окном иногда проходили пионеры, но в домик никто не заглядывал."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3143
    ns_nines "А тебе вообще какая музыка нравится?"
    # DOCX 3.0: абзац 3144
    "Я повернул голову к нему."
    # DOCX 3.0: абзац 3145
    ns_semyon "Разная."
    # DOCX 3.0: абзац 3145
    ns_semyon "Под настроение."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3146
    ns_nines "Например?"
    # DOCX 3.0: абзац 3147
    "Я задумался."
    # DOCX 3.0: абзац 3148
    "Вот ведь вопрос."
    # DOCX 3.0: абзац 3149
    "Назовёшь какую-нибудь современную группу — и придётся объяснять, откуда я её взял и почему про неё здесь никто не слышал."
    # DOCX 3.0: абзац 3150
    "Лучше не усложнять."
    # DOCX 3.0: абзац 3151
    ns_semyon "Иногда хочется чего-нибудь спокойного."
    # DOCX 3.0: абзац 3151
    ns_semyon "Особенно под вечер."
    # DOCX 3.0: абзац 3152
    "9S кивнул."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3153
    ns_nines "Мне тоже спокойная нравится."
    # DOCX 3.0: абзац 3154
    "Он глянул на приёмник."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3155
    ns_nines "Правда, я пока не очень хорошо разбираюсь в жанрах."
    # DOCX 3.0: абзац 3156
    ns_semyon "Да и необязательно в них разбираться."
    # DOCX 3.0: абзац 3156
    ns_semyon "Нравится — значит, слушаешь."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3157
    ns_nines "Наверное, ты прав."
    # DOCX 3.0: абзац 3158
    "Мы снова замолчали и просто слушали передачу."
    # DOCX 3.0: абзац 3160
    "Иногда ровно этого и не хватает: просто сидеть на стуле, никуда не бежать, никому ничего не доказывать и не придумывать тему для разговора."
    # DOCX 3.0: абзац 3161
    "Потом началась более бодрая песня с чётким ритмом."
    # DOCX 3.0: абзац 3162
    "Я заметил, как 9S машинально начал отстукивать такт пальцем по столешнице — сначала еле заметно, потом всё увереннее."
    # DOCX 3.0: абзац 3163
    "Я покосился на его руку."
    # DOCX 3.0: абзац 3164
    ns_semyon "А говорил, танцевать не умеешь."
    # DOCX служебная ремарка, абзац 3165: Спрайт: 9S — смущённо замирает
    # DOCX 3.0: абзац 3166
    "9S моментально убрал руку со стола и повернулся ко мне."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3167
    ns_nines "Это же не танец!"
    # DOCX 3.0: абзац 3168
    ns_semyon "Все так сначала говорят."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_shy_embarrassed',):
        show ns_ed_nines pioneer_shy_embarrassed as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3169
    "Он смущённо усмехнулся."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3170
    ns_nines "Тогда, может, к концу смены и научусь."
    # DOCX 3.0: абзац 3171
    ns_semyon "Только на меня как на тренера не рассчитывай."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3172
    ns_nines "Договорились."
    # DOCX 3.0: абзац 3173
    "Мы дослушали песню почти в полной тишине."
    # DOCX 3.0: абзац 3174
    "Не думал, что Девятка досидит до конца песни без комментариев."
    # DOCX 3.0: абзац 3177
    "Утром я ещё гадал, куда меня поселят."
    # DOCX 3.0: абзац 3178
    "Теперь сумка под кроватью, книжка на тумбочке, да и музыку есть на чём послушать."
    # DOCX 3.0: абзац 3179
    "С таким соседом, пожалуй, жить можно."
    # DOCX 3.0: абзац 3181
    "На полчаса я даже перестал думать, куда меня выкинет автобус в конце недели."
    jump ns_ed_1_02059
label ns_ed_1_02059:
    pass
    # DOCX служебная ремарка, абзац 3183: Общая сцена
    # DOCX служебная ремарка, абзац 3184: Спрайт: 9S смотрит на наручные часы
    # DOCX 3.0: абзац 3185
    "9S глянул на часы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3186
    ns_nines "Ого."
    # DOCX 3.0: абзац 3186
    ns_nines "Скоро обед."
    # DOCX 3.0: абзац 3188
    "Утро и правда пролетело незаметно."
    # DOCX 3.0: абзац 3189
    ns_semyon "Ты после обеда опять в клуб?"
    # DOCX 3.0: абзац 3190
    "9S посмотрел на радиоприёмник, прикидывая планы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3191
    ns_nines "Пока не знаю."
    # DOCX 3.0: абзац 3191
    ns_nines "Срочную работу я закрыл."
    # DOCX 3.0: абзац 3191
    ns_nines "Может, просто передохну немного."
    # DOCX служебная ремарка, абзац 3192: Звук: щелчок выключателя, музыка из радиоприёмника замолкает
    # DOCX 3.0: абзац 3193
    "Он выключил приёмник."
    # DOCX 3.0: абзац 3194
    "В комнате сразу стало тихо — остались только обычные звуки лагеря за окном."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3195
    ns_nines "Если захочешь послушать, включай смело."
    # DOCX 3.0: абзац 3195
    ns_nines "Теперь он общий."
    # DOCX 3.0: абзац 3196
    ns_semyon "А если снова сломается?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 3197
    "9S усмехнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3198
    ns_nines "Значит, будет повод снова залезть внутрь."
    # DOCX 3.0: абзац 3199
    ns_semyon "Удобная философия."
    # DOCX 3.0: абзац 3200
    ns_nines "Только специально его не ломай."
    # DOCX 3.0: абзац 3201
    ns_semyon "Даже в мыслях не было."
    # DOCX 3.0: абзац 3202
    "Я встал и подошёл к окну."
    # DOCX 3.0: абзац 3203
    "На дорожках между домиками уже заметно прибавилось народу — пионеры потихоньку тянулись к столовой."
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.02
    # DOCX служебная ремарка, абзац 3204: Звук: громкий сигнал пионерского горна со стороны площади
    # DOCX 3.0: абзац 3205
    "С площади грянул горн на обед."
    # DOCX 3.0: абзац 3206
    "9S поднялся со стула."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3207
    ns_nines "Ну вот."
    # DOCX 3.0: абзац 3207
    ns_nines "Идём?"
    # DOCX 3.0: абзац 3208
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 3209
    "Он взял ключ со стола."
    # DOCX 3.0: абзац 3210
    "Я ещё раз глянул на приёмник — отличная штука, вечером в домике точно не будет тоскливо."
    play sound "sound/sfx/open_door_1.ogg" noloop volume .25
    # DOCX служебная ремарка, абзац 3212: Переход: dissolve
    # DOCX служебная ремарка, абзац 3213: Фон: ext_houses_day — крыльцо домика № 12 и дорожка к столовой, солнечный полдень (стандартный фон БЛ)
    # DOCX 3.0: абзац 3214
    "Мы вышли на крыльцо."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX 3.0: абзац 3215
    "Пока 9S запирал дверь, я оглядел соседние домики."
    # DOCX 3.0: абзац 3221
    "Я поправил воротник рубашки."
    # DOCX 3.0: абзац 3223
    "9S убрал ключ в карман."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 3224
    ns_nines "Семён?"
    # DOCX 3.0: абзац 3225
    ns_semyon "Да иду я, иду."
    # DOCX 3.0: абзац 3226
    "Я поравнялся с ним, и мы пошли к столовой."
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    jump ns_ed_1_02096
