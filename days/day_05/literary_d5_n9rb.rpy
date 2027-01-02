# -*- coding: utf-8 -*-
label ns_lit_d5_n9rb:
    $ save_name = "D5-N9RB · Переждать ливень в клубе"
    $ ns_v611_scene = "D5-N9RB"
    $ ns_d1_scene_name = "Переждать ливень в клубе"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 28961
    ns_nines "Семён, проход мы сегодня закрыли."
    # DOCX 3.0: абзац 28961
    ns_nines "Стабилизатор держит фон, показатели в пределах нормы."
    # DOCX 3.0: абзац 28962
    ns_semyon "Да."
    # DOCX 3.0: абзац 28962
    ns_semyon "Что-то не так?"
    # DOCX 3.0: абзац 28963
    ns_nines "Нет."
    # DOCX 3.0: абзац 28963
    ns_nines "Я сейчас про другое."
    # DOCX 3.0: абзац 28965
    ns_nines "Что будет, когда нам придётся отсюда уйти?"
    # DOCX 3.0: абзац 28967
    ns_semyon "Ты про конец смены?"
    # DOCX 3.0: абзац 28968
    ns_nines "Угу."
    # DOCX 3.0: абзац 28970
    ns_nines "Мы до сих пор не знаем, как именно сюда попали."
    # DOCX 3.0: абзац 28970
    ns_nines "И понятия не имеем, где окажемся, когда смена закончится."
    # DOCX 3.0: абзац 28971
    ns_semyon "Ну, чемоданы собирать пока рановато."
    # DOCX 3.0: абзац 28972
    ns_nines "Понятно."
    # DOCX 3.0: абзац 28972
    ns_nines "Просто я иногда вспоминаю тот разрушенный город."
    # DOCX 3.0: абзац 28974
    ns_nines "Пустые коробки домов, выбитые стёкла."
    # DOCX 3.0: абзац 28974
    ns_nines "Там ведь когда-то тоже жили люди."
    # DOCX 3.0: абзац 28974
    ns_nines "А теперь даже непонятно, осталось ли хоть что-то от их обычной жизни."
    # DOCX 3.0: абзац 28975
    "На верстаке стояла банка с обгрызенными карандашами, на спинке стула висела забытая косынка."
    # DOCX 3.0: абзац 28975
    "С рубашек у двери стекали капли."
    # DOCX 3.0: абзац 28976
    ns_semyon "Глянь, сколько грязи мы с улицы натащили."
    # DOCX 3.0: абзац 28977
    "У порога натекла лужица."
    # DOCX 3.0: абзац 28978
    ns_nines "Ой."
    # DOCX 3.0: абзац 28978
    ns_nines "Надо будет вытереть."
    # DOCX 3.0: абзац 28979
    ns_semyon "Обязательно вытрем."
    # DOCX 3.0: абзац 28979
    ns_semyon "Но я не о том."
    # DOCX 3.0: абзац 28981
    ns_semyon "Вот мы сидим в чужих халатах и пьём компот после ливня."
    # DOCX 3.0: абзац 28983
    ns_semyon "Понятия не имею, как устроен этот лагерь и почему вокруг творится вся эта чертовщина."
    # DOCX 3.0: абзац 28983
    ns_semyon "Но компот — настоящий."
    # DOCX 3.0: абзац 28983
    ns_semyon "И в шахматы ты мне проиграл вполне по-настоящему."
    # DOCX 3.0: абзац 28985
    ns_nines "Вот последний пункт я бы оспорил."
    # DOCX 3.0: абзац 28986
    ns_semyon "Поздно."
    # DOCX 3.0: абзац 28986
    ns_semyon "Итог партии обжалованию не подлежит."
    # DOCX 3.0: абзац 28987
    "Девятка рассмеялся, затем посерьёзнел."
    # DOCX 3.0: абзац 28988
    ns_nines "Просто хочется знать, что всё это не исчезнет без следа."
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 28990
            "Девятка придвинул свой стул ближе к моему."
            # DOCX 3.0: абзац 28991
            ns_nines "Знаешь, я боюсь не столько самого возвращения, сколько того, что могу забыть нас."
            # DOCX 3.0: абзац 28993
            ns_nines "Совсем не хочется однажды проснуться и понять, что в голове не осталось ни тебя, ни наших разговоров."
            # DOCX 3.0: абзац 28995
            ns_nines "Даже сегодняшнюю партию жалко потерять."
            # DOCX 3.0: абзац 28995
            ns_nines "Хотя ладью ты у меня забрал совершенно бессовестно."
            # DOCX 3.0: абзац 28996
            "Я взял его за руку правой ладонью."
            # DOCX 3.0: абзац 28997
            ns_semyon "Мне тоже не хочется ничего из этого забывать."
        else:
            # DOCX 3.0: абзац 29001
            ns_nines "Как думаешь, если мы вернёмся каждый в свой мир, хоть что-то из этого останется?"
            # DOCX 3.0: абзац 29002
            ns_semyon "Память?"
            # DOCX 3.0: абзац 29003
            ns_nines "Да."
            # DOCX 3.0: абзац 29003
            ns_nines "Особенно о тех, с кем здесь познакомились."
            # DOCX 3.0: абзац 29005
            ns_nines "Я очень хочу помнить тебя, Семён."
            # DOCX 3.0: абзац 29007
            ns_semyon "А я — тебя."
            # DOCX 3.0: абзац 29008
            "Я взял его за руку."
        # DOCX 3.0: абзац 29010
        "Какое-то время мы сидели молча, слушая, как за окном стихает вода."
        # DOCX 3.0: абзац 29011
        ns_semyon "Я не могу обещать, что после лагеря мы всё сохраним в голове."
        # DOCX 3.0: абзац 29011
        ns_semyon "Сам не представляю, как это работает."
        # DOCX 3.0: абзац 29012
        ns_nines "Понимаю."
        # DOCX 3.0: абзац 29014
        ns_nines "Просто не хочется снова просыпаться с одной-единственной мыслью — какие задачи нужно закрыть за день."
        # DOCX 3.0: абзац 29014
        ns_nines "И так по кругу."
        # DOCX 3.0: абзац 29015
        ns_semyon "Знакомое чувство."
        # DOCX 3.0: абзац 29015
        ns_semyon "У меня до лагеря многое тоже шло на чистом автомате."
        # DOCX 3.0: абзац 29016
        ns_nines "Даже без приказов сверху?"
        # DOCX 3.0: абзац 29017
        ns_semyon "Для автомата приказы вообще не обязательны."
        # DOCX 3.0: абзац 29017
        ns_semyon "Достаточно один раз привыкнуть жить по инерции."
        # DOCX 3.0: абзац 29019
        ns_nines "Значит, обратно к такой привычке возвращаться не хочется."
        # DOCX 3.0: абзац 29020
        ns_semyon "Мне тоже."
        # DOCX 3.0: абзац 29022
        ns_semyon "Как минимум научусь выключать будильник только тогда, когда уже встал с кровати."
        # DOCX 3.0: абзац 29023
        ns_nines "А чай перестанешь забывать?"
        # DOCX 3.0: абзац 29024
        ns_semyon "Давай без невыполнимых требований."
    else:
        # DOCX 3.0: абзац 29028
        ns_nines "Если бы мне велели написать отчёт о сегодняшнем дне, я бы даже не знал, с какой строчки начать."
        # DOCX 3.0: абзац 29029
        ns_semyon "«Прибыл в яблоневый сад. Потерял ладью в результате коварного манёвра противника»."
        # DOCX 3.0: абзац 29031
        ns_nines "Просто некоторые вещи никак не влезают в формуляр."
        # DOCX 3.0: абзац 29031
        ns_nines "Например, почему мне вообще понравилось проигрывать тебе партию."
        # DOCX 3.0: абзац 29032
        ns_semyon "Потому что я не потребовал объяснительную в двух экземплярах?"
        # DOCX 3.0: абзац 29033
        ns_nines "И поэтому тоже."
        # DOCX 3.0: абзац 29035
        ns_nines "Хочется унести с собой именно такие воспоминания."
        # DOCX 3.0: абзац 29035
        ns_nines "Не только сухие сводки по лагерю и графики замеров."
        # DOCX 3.0: абзац 29037
        ns_semyon "Тогда давай придумаем пароль."
        # DOCX 3.0: абзац 29038
        ns_nines "Пароль?"
        # DOCX 3.0: абзац 29039
        ns_semyon "На случай, если когда-нибудь снова столкнёмся и не сразу друг друга узнаем."
        # DOCX 3.0: абзац 29041
        ns_nines "И какой?"
        # DOCX 3.0: абзац 29042
        ns_semyon "«Жёлудь на c4»."
        # DOCX 3.0: абзац 29044
        ns_nines "Так себе шифр с точки зрения безопасности."
        # DOCX 3.0: абзац 29045
        ns_semyon "Зато точно никто не брякнет такое случайно посреди обычного разговора."
        # DOCX 3.0: абзац 29046
        ns_nines "С этим не поспоришь."
        # DOCX 3.0: абзац 29048
        ns_nines "Ладно."
        # DOCX 3.0: абзац 29048
        ns_nines "Постараюсь запомнить."
        # DOCX 3.0: абзац 29049
        ns_semyon "И я."
    # DOCX 29051: Пауза
    # DOCX 3.0: абзац 29052
    "Ливень заметно стих, за окном посветлело."
    # DOCX 29053: SFX редкие капли воды в водосточной трубе
    # DOCX 3.0: абзац 29055
    ns_nines "Похоже, выдохся."
    # DOCX 3.0: абзац 29056
    "На лужах ещё расходились редкие круги."
    # DOCX 3.0: абзац 29057
    ns_semyon "Как раз успели отогреться."
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 29059
        "Девятка разжал пальцы и потянулся за кружкой."
    # DOCX 3.0: абзац 29061
    "Мы допили компот."
    # DOCX 3.0: абзац 29061
    "Девятка сполоснул кружки и выставил сушиться."
    # DOCX 3.0: абзац 29062
    ns_semyon "Так."
    # DOCX 3.0: абзац 29062
    ns_semyon "Осталось ликвидировать следы нашего вторжения."
    # DOCX 3.0: абзац 29063
    "Девятка достал тряпку из-под раковины."
    # DOCX 3.0: абзац 29065
    "Пока он вытирал пол, я пощупал рубашку."
    # DOCX 3.0: абзац 29065
    "Она оставалась влажной, но уже не капала."
    # DOCX 3.0: абзац 29066
    ns_semyon "До конца не высохли."
    # DOCX 3.0: абзац 29067
    "Девятка выжал тряпку и повесил на край ведра."
    # DOCX 3.0: абзац 29068
    ns_nines "На улице тепло."
    # DOCX 3.0: абзац 29068
    ns_nines "Пока идём, досохнут прямо на нас."
    # DOCX 3.0: абзац 29069
    ns_semyon "Тогда возвращаем товарищу завхозу спецодежду."
    # DOCX 3.0: абзац 29071
    ns_nines "А я уже почти сроднился."
    # DOCX 3.0: абзац 29072
    "Мы надели свои рубашки, халаты развесили на крючках."
    # DOCX 3.0: абзац 29072
    "Девятка забрал «Чёрного слона», проверив обе закладки; я подхватил подсохшую деревянную коробку с шахматами."
    # DOCX 3.0: абзац 29076
    "Он подошёл к двери и приоткрыл её."
    # DOCX 29077: BG технический кружок, вид снаружи, после дождя
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_ns_d5_clubs_porch_after_rain', 'ext_ns_d5_clubs_porch_after_rain')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_ns_d5_clubs_porch_after_rain'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_ns_d5_clubs_porch_after_rain')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29077: Новый фон (нет в оригинальном БЛ): крыльцо технического кружка сразу после летнего ливня, мокрые доски, блестящие лужи на грунтовой дорожке и пробивающееся сквозь тучи солнце
    # DOCX 29077: AMB капли с мокрой листвы, пение птиц
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 29078
    "Пахло мокрой землёй и разогретой хвоей."
    # DOCX 3.0: абзац 29078
    "Мы обошли навес, чтобы не попасть под капли с крыши."
    # DOCX 3.0: абзац 29079
    ns_nines "Вернёмся к берегу?"
    # DOCX 3.0: абзац 29080
    ns_semyon "Давай."
    # DOCX 3.0: абзац 29080
    ns_semyon "Только на этот раз шагом."
    # DOCX 3.0: абзац 29082
    ns_nines "Согласен."
    # DOCX 3.0: абзац 29082
    ns_nines "Второго такого забега книга точно не переживёт."
    # DOCX 3.0: абзац 29084
    ns_semyon "И шахматы тоже."
    # DOCX 3.0: абзац 29085
    "Мы направились к озеру."
    # DOCX 3.0: абзац 29085
    "Дорожка огибала сосны у лесного поворота; шум водостока потонул в шелесте мокрого леса."
    # DOCX 29086: HIDE 9S
    hide ns_d1_nines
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
    # DOCX 29086: JUMP V6D5_N9_SEAM
    jump ns_lit_d5_n9seam
