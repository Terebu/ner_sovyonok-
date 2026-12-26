# -*- coding: utf-8 -*-
label ns_lit_d5_n9rb:
    $ save_name = "D5-N9RB · Переждать ливень в клубе"
    $ ns_v611_scene = "D5-N9RB"
    $ ns_d1_scene_name = "Переждать ливень в клубе"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 28960
    "Девятка сдвинул свою кружку к моей, освобождая край верстака."
    # DOCX 3.0: абзац 28961
    ns_nines "Семён, проход мы сегодня закрыли."
    # DOCX 3.0: абзац 28961
    ns_nines "Антенна держит фон, и пока показания не выходят за пределы нормы."
    # DOCX 3.0: абзац 28962
    ns_semyon "Да."
    # DOCX 3.0: абзац 28962
    ns_semyon "Что-то не так?"
    # DOCX 3.0: абзац 28963
    ns_nines "Нет."
    # DOCX 3.0: абзац 28963
    ns_nines "Я сейчас про другое."
    # DOCX 3.0: абзац 28964
    "Он медленно провёл пальцем по остывшей ручке кружки."
    # DOCX 3.0: абзац 28965
    ns_nines "Что будет, когда нам придётся отсюда уйти?"
    # DOCX 3.0: абзац 28966
    "Я посмотрел на него."
    # DOCX 3.0: абзац 28967
    ns_semyon "Ты про конец смены?"
    # DOCX 3.0: абзац 28968
    ns_nines "Угу."
    # DOCX 3.0: абзац 28969
    "Он повернулся к окну, где по стеклу тянулись длинные косые дорожки воды."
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
    # DOCX 3.0: абзац 28973
    "Он ненадолго замолчал."
    # DOCX 3.0: абзац 28974
    ns_nines "Пустые коробки домов, выбитые стёкла."
    # DOCX 3.0: абзац 28974
    ns_nines "Там ведь когда-то тоже жили люди."
    # DOCX 3.0: абзац 28974
    ns_nines "А теперь даже непонятно, осталось ли хоть что-то от их обычной жизни."
    # DOCX 3.0: абзац 28975
    "Я обвёл глазами мастерскую."
    # DOCX 3.0: абзац 28975
    "На соседнем верстаке стояла жестяная банка с обгрызенными карандашами, на спинке стула висела чья-то забытая пионерская косынка, а с наших рубашек у двери всё ещё редкими каплями стекала вода."
    # DOCX 3.0: абзац 28976
    ns_semyon "Глянь, сколько грязи мы с улицы натащили."
    # DOCX 3.0: абзац 28977
    "Девятка опустил взгляд."
    # DOCX 3.0: абзац 28977
    "У самого порога действительно натекла небольшая тёмная лужица."
    # DOCX 3.0: абзац 28978
    ns_nines "Ой."
    # DOCX 3.0: абзац 28978
    ns_nines "Надо будет вытереть."
    # DOCX 3.0: абзац 28979
    ns_semyon "Обязательно вытрем."
    # DOCX 3.0: абзац 28979
    ns_semyon "Но я не о том."
    # DOCX 3.0: абзац 28980
    "Я кивнул на подсыхающую коробку с шахматами."
    # DOCX 3.0: абзац 28981
    ns_semyon "Мы сегодня играли в яблоневом саду, потом торчали на причале и смотрели на мальков."
    # DOCX 3.0: абзац 28981
    ns_semyon "Попали под ливень, а теперь сидим в чужих рабочих халатах и пьём тёплый компот."
    # DOCX 3.0: абзац 28982
    "Девятка покосился на свои подвёрнутые рукава."
    # DOCX 3.0: абзац 28983
    ns_semyon "Понятия не имею, как устроен этот лагерь и почему вокруг творится вся эта чертовщина."
    # DOCX 3.0: абзац 28983
    ns_semyon "Но компот — настоящий."
    # DOCX 3.0: абзац 28983
    ns_semyon "И в шахматы ты мне проиграл вполне по-настоящему."
    # DOCX 3.0: абзац 28984
    "Он улыбнулся — живо, без всякого напряжения."
    # DOCX 3.0: абзац 28985
    ns_nines "Вот последний пункт я бы оспорил."
    # DOCX 3.0: абзац 28986
    ns_semyon "Поздно."
    # DOCX 3.0: абзац 28986
    ns_semyon "Итог партии обжалованию не подлежит."
    # DOCX 3.0: абзац 28987
    "Девятка тихо рассмеялся, но через пару мгновений взгляд его снова стал серьёзным."
    # DOCX 3.0: абзац 28988
    ns_nines "Просто хочется знать, что всё это не исчезнет без следа."
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 28990
            "Девятка придвинул свой стул ближе к моему."
            # DOCX 3.0: абзац 28991
            ns_nines "Знаешь, я боюсь не столько самого возвращения, сколько того, что могу забыть нас."
            # DOCX 3.0: абзац 28992
            "Я повернулся к нему."
            # DOCX 3.0: абзац 28993
            ns_nines "Совсем не хочется однажды проснуться и понять, что в голове не осталось ни тебя, ни наших разговоров."
            # DOCX 3.0: абзац 28994
            "Он положил ладонь на край стола рядом с моей рукой."
            # DOCX 3.0: абзац 28995
            ns_nines "Даже сегодняшнюю партию жалко потерять."
            # DOCX 3.0: абзац 28995
            ns_nines "Хотя ладью ты у меня забрал совершенно бессовестно."
            # DOCX 3.0: абзац 28996
            "Я накрыл его ладонь своей правой рукой."
            # DOCX 3.0: абзац 28997
            ns_semyon "Мне тоже не хочется ничего из этого забывать."
            # DOCX 3.0: абзац 28998
            "Девятка развернул ладонь и осторожно сжал мои пальцы."
        else:
            # DOCX 3.0: абзац 29000
            "Девятка посмотрел на книгу, лежавшую рядом с коробкой шахмат."
            # DOCX 3.0: абзац 29001
            ns_nines "Как думаешь, если мы вернёмся каждый в свой мир, хоть что-то из этого останется?"
            # DOCX 3.0: абзац 29002
            ns_semyon "Память?"
            # DOCX 3.0: абзац 29003
            ns_nines "Да."
            # DOCX 3.0: абзац 29003
            ns_nines "Особенно о тех, с кем здесь познакомились."
            # DOCX 3.0: абзац 29004
            "Он поднял взгляд на меня."
            # DOCX 3.0: абзац 29005
            ns_nines "Я очень хочу помнить тебя, Семён."
            # DOCX 3.0: абзац 29006
            "Я сдвинулся ближе."
            # DOCX 3.0: абзац 29007
            ns_semyon "А я — тебя."
            # DOCX 3.0: абзац 29008
            "Он улыбнулся и положил ладонь рядом с моей."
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
        # DOCX 3.0: абзац 29013
        "Он опустил глаза на наши руки."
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
        # DOCX 3.0: абзац 29018
        "Девятка задумчиво кивнул."
        # DOCX 3.0: абзац 29019
        ns_nines "Значит, обратно к такой привычке возвращаться не хочется."
        # DOCX 3.0: абзац 29020
        ns_semyon "Мне тоже."
        # DOCX 3.0: абзац 29021
        "Я посмотрел на мокрое оконное стекло."
        # DOCX 3.0: абзац 29022
        ns_semyon "Как минимум научусь выключать будильник только тогда, когда уже встал с кровати."
        # DOCX 3.0: абзац 29023
        ns_nines "А чай перестанешь забывать?"
        # DOCX 3.0: абзац 29024
        ns_semyon "Давай без невыполнимых требований."
        # DOCX 3.0: абзац 29025
        "Он рассмеялся."
    else:
        # DOCX 3.0: абзац 29027
        "Девятка посмотрел на коробку с шахматами."
        # DOCX 3.0: абзац 29028
        ns_nines "Если бы мне велели написать отчёт о сегодняшнем дне, я бы даже не знал, с какой строчки начать."
        # DOCX 3.0: абзац 29029
        ns_semyon "«Прибыл в яблоневый сад. Потерял ладью в результате коварного манёвра противника»."
        # DOCX 3.0: абзац 29030
        ns_nines "Очень смешно."
        # DOCX 3.0: абзац 29031
        ns_nines "Просто некоторые вещи никак не влезают в формуляр."
        # DOCX 3.0: абзац 29031
        ns_nines "Например, почему мне вообще понравилось проигрывать тебе партию."
        # DOCX 3.0: абзац 29032
        ns_semyon "Потому что я не потребовал объяснительную в двух экземплярах?"
        # DOCX 3.0: абзац 29033
        ns_nines "И поэтому тоже."
        # DOCX 3.0: абзац 29034
        "Он ненадолго замолчал."
        # DOCX 3.0: абзац 29035
        ns_nines "Хочется унести с собой именно такие воспоминания."
        # DOCX 3.0: абзац 29035
        ns_nines "Не только сухие сводки по лагерю и графики замеров."
        # DOCX 3.0: абзац 29036
        "Я посмотрел на потрёпанную обложку «Чёрного слона»."
        # DOCX 3.0: абзац 29037
        ns_semyon "Тогда давай придумаем пароль."
        # DOCX 3.0: абзац 29038
        ns_nines "Пароль?"
        # DOCX 3.0: абзац 29039
        ns_semyon "На случай, если когда-нибудь снова столкнёмся и не сразу друг друга узнаем."
        # DOCX 3.0: абзац 29040
        "Девятка с интересом повернулся ко мне."
        # DOCX 3.0: абзац 29041
        ns_nines "И какой?"
        # DOCX 3.0: абзац 29042
        ns_semyon "«Жёлудь на c4»."
        # DOCX 3.0: абзац 29043
        "Он рассмеялся."
        # DOCX 3.0: абзац 29044
        ns_nines "Так себе шифр с точки зрения безопасности."
        # DOCX 3.0: абзац 29045
        ns_semyon "Зато точно никто не брякнет такое случайно посреди обычного разговора."
        # DOCX 3.0: абзац 29046
        ns_nines "С этим не поспоришь."
        # DOCX 3.0: абзац 29047
        "Он поднял свою кружку."
        # DOCX 3.0: абзац 29048
        ns_nines "Ладно."
        # DOCX 3.0: абзац 29048
        ns_nines "Постараюсь запомнить."
        # DOCX 3.0: абзац 29049
        ns_semyon "И я."
    # DOCX 29051: Пауза
    # DOCX 3.0: абзац 29052
    "Я вдруг поймал себя на том, что по крыше больше не стучит сплошной ливень."
    # DOCX 3.0: абзац 29052
    "За окном заметно посветлело."
    # DOCX 29053: SFX редкие капли воды в водосточной трубе
    # DOCX 3.0: абзац 29054
    "Девятка повернул голову к окну."
    # DOCX 3.0: абзац 29055
    ns_nines "Похоже, выдохся."
    # DOCX 3.0: абзац 29056
    "Я присмотрелся к размытой дорожке: по лужам ещё расходились редкие круги, но сплошная стена дождя уже ушла."
    # DOCX 3.0: абзац 29057
    ns_semyon "Как раз успели отогреться."
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 29059
        "Девятка разжал пальцы и потянулся за кружкой."
    # DOCX 3.0: абзац 29061
    "Мы допили остатки компота."
    # DOCX 3.0: абзац 29061
    "Девятка собрал обе кружки, отнёс их к раковине, сполоснул и выставил сушиться рядом с остальной посудой."
    # DOCX 3.0: абзац 29061
    "Я плотно закрутил крышку термоса и вернул его на столик у окна."
    # DOCX 3.0: абзац 29062
    ns_semyon "Так."
    # DOCX 3.0: абзац 29062
    ns_semyon "Осталось ликвидировать следы нашего вторжения."
    # DOCX 3.0: абзац 29063
    "Я кивнул на натекшую у входа воду."
    # DOCX 3.0: абзац 29063
    "Девятка огляделся и вытащил из-под раковины половую тряпку."
    # DOCX 3.0: абзац 29064
    ns_nines "Сейчас уберу."
    # DOCX 3.0: абзац 29065
    "Пока он вытирал пол у порога, я подошёл к крючкам и пощупал свою рубашку."
    # DOCX 3.0: абзац 29065
    "Ткань оставалась влажной и прохладной, но вода с неё уже не капала."
    # DOCX 3.0: абзац 29066
    ns_semyon "До конца не высохли."
    # DOCX 3.0: абзац 29067
    "Девятка выжал тряпку над ведром и аккуратно повесил её на край."
    # DOCX 3.0: абзац 29068
    ns_nines "На улице тепло."
    # DOCX 3.0: абзац 29068
    ns_nines "Пока идём, досохнут прямо на нас."
    # DOCX 3.0: абзац 29069
    ns_semyon "Тогда возвращаем товарищу завхозу спецодежду."
    # DOCX 3.0: абзац 29070
    "Он взглянул на подвёрнутые рукава своего халата."
    # DOCX 3.0: абзац 29071
    ns_nines "А я уже почти сроднился."
    # DOCX 3.0: абзац 29072
    "Мы переоделись в свои рубашки и развесили рабочие халаты на освободившиеся крючки, чтобы потом их можно было убрать обратно в шкаф."
    # DOCX 3.0: абзац 29072
    "Девятка забрал со стола «Чёрного слона», сразу проверив, на месте ли обе закладки."
    # DOCX 3.0: абзац 29072
    "Я подхватил коробку с шахматами правой рукой — размокший картон по углам уже начал схватываться."
    # DOCX 3.0: абзац 29073
    ns_semyon "Ничего не забыли?"
    # DOCX 3.0: абзац 29074
    "Девятка ещё раз окинул взглядом верстак и книгу."
    # DOCX 3.0: абзац 29075
    ns_nines "Всё при нас."
    # DOCX 3.0: абзац 29076
    "Он подошёл к двери и приоткрыл её."
    # DOCX 29077: BG технический кружок, вид снаружи, после дождя
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_clubs_day', 'ext_clubs_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_clubs_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_clubs_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29077: Новый фон (нет в оригинальном БЛ): крыльцо технического кружка сразу после летнего ливня, мокрые доски, блестящие лужи на грунтовой дорожке и пробивающееся сквозь тучи солнце
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_literary_placeholder'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_literary_placeholder')
    show expression Solid("#000000") as ns_d1_bg zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 29077: AMB капли с мокрой листвы, пение птиц
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 29078
    "Снаружи сразу ударил свежий запах мокрой земли и разогретой сосновой хвои."
    # DOCX 3.0: абзац 29078
    "С края крыши всё ещё срывались тяжёлые капли, поэтому мы обогнули навес сбоку и спустились с крыльца в обход главной лужи."
    # DOCX 3.0: абзац 29078
    "Девятка глянул вдоль тропинки."
    # DOCX 3.0: абзац 29079
    ns_nines "Вернёмся к берегу?"
    # DOCX 3.0: абзац 29080
    ns_semyon "Давай."
    # DOCX 3.0: абзац 29080
    ns_semyon "Только на этот раз шагом."
    # DOCX 3.0: абзац 29081
    "Он улыбнулся."
    # DOCX 3.0: абзац 29082
    ns_nines "Согласен."
    # DOCX 3.0: абзац 29082
    ns_nines "Второго такого забега книга точно не переживёт."
    # DOCX 3.0: абзац 29083
    "Я посмотрел на влажные углы картона."
    # DOCX 3.0: абзац 29084
    ns_semyon "И шахматы тоже."
    # DOCX 3.0: абзац 29085
    "Мы двинулись по дорожке к озеру — впереди она огибала сосны возле знакомого лесного поворота."
    # DOCX 3.0: абзац 29085
    "Я перешагнул через неглубокую лужу и поравнялся с Девяткой."
    # DOCX 3.0: абзац 29085
    "За спиной вода из водостока ещё отстукивала редкие капли по жести, но у самого поворота этот звук уже потонул в шелесте мокрого леса."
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
