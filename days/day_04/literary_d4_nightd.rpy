# -*- coding: utf-8 -*-
label ns_lit_d4_nightd:
    $ save_name = "D4-NIGHTD · Новый сигнал на старой частоте"
    $ ns_v611_scene = "D4-NIGHTD"
    $ ns_d1_scene_name = "Новый сигнал на старой частоте"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "b2":
        # DOCX 3.0: абзац 26060
        "Я опустил взгляд на бинт на левом запястье."
        # DOCX 3.0: абзац 26060
        "Вчерашняя вылазка в город до сих пор напоминала о себе тупой ноющей тягой."
        # DOCX 3.0: абзац 26061
        ns_semyon "Слушай, может, позовём с собой 2B?"
        # DOCX 3.0: абзац 26062
        "Девятка оторвался от светящегося дисплея."
        # DOCX 3.0: абзац 26063
        ns_nines "Думаешь, нам понадобится силовое прикрытие?"
        # DOCX 3.0: абзац 26064
        ns_semyon "Очень надеюсь, что нет."
        # DOCX 3.0: абзац 26064
        ns_semyon "Просто с ней рядом мне будет куда спокойнее."
        # DOCX 3.0: абзац 26065
        ns_nines "Понимаю."
        # DOCX 3.0: абзац 26065
        ns_nines "В таких ситуациях она ориентируется быстрее кого угодно."
        # DOCX 3.0: абзац 26066
        "Он на миг прикинул что-то в уме."
        # DOCX 3.0: абзац 26067
        ns_nines "Хорошо, утром поговорим с ней."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "n9":
        # DOCX 3.0: абзац 26069
        "Я посмотрел на Девятку: несмотря на поздний час, он всё ещё не сводил внимательного взгляда с показаний прибора."
        # DOCX 3.0: абзац 26070
        ns_semyon "Думаю, втроём мы отлично справимся."
        # DOCX 3.0: абзац 26071
        ns_nines "Не хочешь взять кого-нибудь ещё?"
        # DOCX 3.0: абзац 26072
        ns_semyon "Не вижу смысла."
        # DOCX 3.0: абзац 26072
        ns_semyon "Тебе я доверяю, да и Белая будет рядом."
        # DOCX 3.0: абзац 26073
        "Девятка коротко улыбнулся."
        # DOCX 3.0: абзац 26074
        ns_nines "Тогда давай сразу договоримся об одном: у поворота не расходиться ни на шаг."
        # DOCX 3.0: абзац 26075
        ns_semyon "Даже если прибор вдруг покажет что-то до ужаса интересное?"
        # DOCX 3.0: абзац 26076
        ns_nines "Особенно в таком случае."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "a2":
        # DOCX 3.0: абзац 26078
        "В памяти всплыл сегодняшний разговор с A2."
        # DOCX 3.0: абзац 26079
        ns_semyon "Пожалуй, стоит позвать ещё и A2."
        # DOCX 3.0: абзац 26080
        ns_nines "A2?"
        # DOCX 3.0: абзац 26081
        ns_semyon "Ага."
        # DOCX 3.0: абзац 26081
        ns_semyon "Она соображает быстро."
        # DOCX 3.0: абзац 26081
        ns_semyon "И если увидит, что мы творим какую-нибудь ерунду, сразу скажет об этом прямым текстом."
        # DOCX 3.0: абзац 26082
        "Девятка усмехнулся."
        # DOCX 3.0: абзац 26083
        ns_nines "Скорее всего, даже раньше, чем мы успеем её сотворить."
        # DOCX 3.0: абзац 26084
        ns_semyon "Вот именно это нам и нужно."
        # DOCX 3.0: абзац 26085
        ns_nines "Ладно."
        # DOCX 3.0: абзац 26085
        ns_nines "Утром предложим ей пойти с нами."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "o6":
        # DOCX 3.0: абзац 26087
        "Я посмотрел на зелёную точку, упрямо вспыхивавшую в верхней части экрана."
        # DOCX 3.0: абзац 26088
        ns_semyon "Слушай, а если позвать 6O?"
        # DOCX 3.0: абзац 26088
        ns_semyon "Она сегодня подметила пару деталей, мимо которых я сам прошёл бы и не моргнул."
        # DOCX 3.0: абзац 26089
        ns_nines "Она действительно хорошо держит связь и могла бы помочь с наблюдением."
        # DOCX 3.0: абзац 26090
        ns_semyon "Только тащить её вплотную к границе не хочется, если там вдруг окажется небезопасно."
        # DOCX 3.0: абзац 26091
        ns_nines "Само собой."
        # DOCX 3.0: абзац 26091
        ns_nines "Чтобы вести наблюдение, подходить вплотную вовсе не обязательно."
        # DOCX 3.0: абзац 26092
        ns_semyon "Тогда утром спросим, захочет ли она присоединиться."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "o21":
        # DOCX 3.0: абзац 26094
        "Я попробовал удержать в памяти длинную строку координат, но уже на середине благополучно запутался в цифрах."
        # DOCX 3.0: абзац 26095
        ns_semyon "Нам бы пригодилась 21O."
        # DOCX 3.0: абзац 26096
        "Девятка поднял на меня взгляд."
        # DOCX 3.0: абзац 26097
        ns_nines "Чтобы вести протокол?"
        # DOCX 3.0: абзац 26098
        ns_semyon "И это тоже."
        # DOCX 3.0: абзац 26098
        ns_semyon "Кто-то должен спокойно фиксировать всё происходящее, пока ты уткнёшься в прибор, а я пытаюсь понять, что вообще творится вокруг."
        # DOCX 3.0: абзац 26099
        ns_nines "Разумно."
        # DOCX 3.0: абзац 26099
        ns_nines "Потом сможем сверить логи прибора с её записями."
        # DOCX 3.0: абзац 26100
        ns_semyon "Лишь бы число цифр в итоговом отчёте не превысило количество сосен в лесу."
        # DOCX 3.0: абзац 26101
        ns_nines "Вот тут я ничего гарантировать не берусь."
        # DOCX 3.0: абзац 26102
        "Я тихо рассмеялся."
        # DOCX 3.0: абзац 26103
        ns_semyon "Ладно, утром предложим ей пойти с нами."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "white":
        # DOCX 3.0: абзац 26105
        "Я вспомнил, сколько сил Белая сегодня потратила, выстраивая правила безопасности для всего лагеря."
        # DOCX 3.0: абзац 26106
        ns_semyon "Думаю, пока остановимся на нашей тройке."
        # DOCX 3.0: абзац 26107
        "Девятка согласно кивнул."
        # DOCX 3.0: абзац 26108
        ns_nines "Лишние наблюдатели и правда могут только мешать."
        # DOCX 3.0: абзац 26109
        ns_semyon "Белой я доверяю."
        # DOCX 3.0: абзац 26109
        ns_semyon "Но давай сперва покажем ей запись и послушаем, что она сама скажет."
        # DOCX 3.0: абзац 26110
        ns_nines "Согласен."
        # DOCX 3.0: абзац 26110
        ns_nines "Вполне вероятно, она сразу заметит то, мимо чего мы прошли."
        # DOCX 3.0: абзац 26111
        ns_semyon "Вот утром и проверим."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "dev":
        # DOCX 3.0: абзац 26113
        "Очередная вспышка зелёного маркера напомнила о сегодняшнем вечере."
        # DOCX 3.0: абзац 26114
        ns_semyon "Может, предложим Деволе пойти с нами?"
        # DOCX 3.0: абзац 26115
        ns_nines "Думаешь, она согласится?"
        # DOCX 3.0: абзац 26116
        ns_semyon "Не знаю."
        # DOCX 3.0: абзац 26116
        ns_semyon "Но сегодня её компания мне здорово помогла не закипеть."
        # DOCX 3.0: абзац 26117
        "Я снова глянул на мигающий экран."
        # DOCX 3.0: абзац 26118
        ns_semyon "Когда начинаешь слишком глубоко накручивать себя, рядом с ней проще держать голову холодной."
        # DOCX 3.0: абзац 26118
        ns_semyon "Завтра это точно не помешает."
        # DOCX 3.0: абзац 26119
        "Девятка кивнул."
        # DOCX 3.0: абзац 26120
        ns_nines "Значит, спросим её утром."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "pop":
        # DOCX 3.0: абзац 26122
        "Я поймал себя на том, что снова машинально поправляю край бинта на запястье."
        # DOCX 3.0: абзац 26123
        ns_semyon "Я бы ещё позвал Пополу."
        # DOCX 3.0: абзац 26124
        ns_nines "На случай, если кому-то потребуется медицинская помощь?"
        # DOCX 3.0: абзац 26125
        ns_semyon "Не только."
        # DOCX 3.0: абзац 26125
        ns_semyon "Она умеет замечать мелочи, мимо которых остальные пролетают на скорости."
        # DOCX 3.0: абзац 26125
        ns_semyon "И вовремя притормозит, если кто-то из нас начнёт рубить сплеча."
        # DOCX 3.0: абзац 26126
        "Девятка перевёл взгляд на дисплей."
        # DOCX 3.0: абзац 26127
        ns_nines "Учитывая, сколько у нас сейчас голых догадок, такой человек точно не будет лишним."
        # DOCX 3.0: абзац 26128
        ns_semyon "Договорились, утром поговорим с ней."
    # DOCX 26129: Пауза
    # DOCX 3.0: абзац 26130
    "Девятка ещё раз сверил показания на экране."
    # DOCX 3.0: абзац 26130
    "Зелёный маркер вспыхнул строго в срок, через четыре секунды."
    # DOCX 26131: SFX тихий электронный импульс
    # DOCX 3.0: абзац 26132
    ns_nines "Оставлю запись работать до утра."
    # DOCX 3.0: абзац 26132
    ns_nines "Если текст или координаты собьются, мы точно будем знать время."
    # DOCX 3.0: абзац 26133
    "Он нажал боковую клавишу и переключил режим."
    # DOCX 3.0: абзац 26133
    "Дисплей погас."
    # DOCX 3.0: абзац 26133
    "Через четыре секунды привычный писк не прозвучал."
    # DOCX 3.0: абзац 26134
    ns_semyon "Вырубил?"
    # DOCX 3.0: абзац 26135
    ns_nines "Только подсветку и звук."
    # DOCX 3.0: абзац 26135
    ns_nines "Приёмник продолжает писать всё в память."
    # DOCX 3.0: абзац 26136
    ns_semyon "Удобная штука."
    # DOCX 3.0: абзац 26136
    ns_semyon "И спать не мешает."
    # DOCX 3.0: абзац 26137
    "Девятка достал чехол, раскрыл его и бережно уложил внутрь прибор."
    # DOCX 3.0: абзац 26137
    "Я подвинул ключ обратно поближе к настольной лампе, чтобы в темноте не шарить по всей тумбочке."
    # DOCX 3.0: абзац 26138
    ns_nines "Кстати, я ещё на несколько минут выйду."
    # DOCX 3.0: абзац 26138
    ns_nines "Хочу сверить пару отметок перед сном."
    # DOCX 3.0: абзац 26139
    "Я сразу вскинул на него взгляд."
    # DOCX 3.0: абзац 26140
    ns_semyon "Только не говори, что собрался один к повороту."
    # DOCX 3.0: абзац 26141
    ns_nines "Нет, конечно."
    # DOCX 3.0: абзац 26141
    ns_nines "Никуда за жилую зону не пойду."
    # DOCX 3.0: абзац 26142
    "Он аккуратно застегнул чехол."
    # DOCX 26143: SFX звук застёгиваемой молнии
    # DOCX 3.0: абзац 26144
    ns_nines "Дело на пять минут, потом сразу обратно."
    # DOCX 26145: SHOW 9S, улыбка
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(.5)
    if renpy.showing('ns_d1_twob'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twob as ns_d1_twob at Transform(xpos=(.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twob as ns_d1_twob at ns_middle((.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_nines'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_nines as ns_d1_nines at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_nines as ns_d1_nines at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_a2'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_a2 as ns_d1_a2 at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_a2 as ns_d1_a2 at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_sixo'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_sixo as ns_d1_sixo at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_sixo as ns_d1_sixo at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_twentyone'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_twentyone as ns_d1_twentyone at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_twentyone as ns_d1_twentyone at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_white'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_white as ns_d1_white at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_white as ns_d1_white at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_devola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_devola as ns_d1_devola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_devola as ns_d1_devola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    if renpy.showing('ns_d1_popola'):
        if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
            show ns_ed_popola as ns_d1_popola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
        else:
            show ns_ed_popola as ns_d1_popola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 26146
    ns_nines "Не ночевать же мне на крыльце в обнимку с прибором."
    jump ns_lit_d4_nighte
