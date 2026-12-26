# -*- coding: utf-8 -*-
label ns_lit_d4_n9e2:
    $ save_name = "D4-N9E2 · Не только про прибор"
    $ ns_v611_scene = "D4-N9E2"
    $ ns_d1_scene_name = "Не только про прибор"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
        # DOCX 21829: MUSIC silhouette_in_sunset, плавное появление
        $ ns_play_music('silhouette_in_sunset', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 21830
        "Девятка перестал тереть камень, но из пальцев его не выпустил."
        # DOCX 3.0: абзац 21831
        ns_nines "Знаешь, сканер обязан искать ответы."
        # DOCX 3.0: абзац 21831
        ns_nines "Чем больше данных удаётся вытянуть, тем лучше выполнена работа."
        # DOCX 3.0: абзац 21832
        "Он задумчиво провёл ногтем по мелкой гладкой выемке на боку камня."
        # DOCX 3.0: абзац 21833
        ns_nines "Только иногда находишь ответы, с которыми потом вообще не понимаешь, как жить."
        # DOCX 3.0: абзац 21834
        ns_semyon "Например?"
        # DOCX 3.0: абзац 21835
        ns_nines "Когда обрывается связь, продолжаешь слать запросы."
        # DOCX 3.0: абзац 21835
        ns_nines "Ждёшь отклика, проверяешь канал."
        # DOCX 3.0: абзац 21835
        ns_nines "А там пусто."
        # DOCX 3.0: абзац 21836
        "Он немного помолчал."
        # DOCX 3.0: абзац 21837
        ns_nines "С памятью бывает похоже."
        # DOCX 3.0: абзац 21837
        ns_nines "После стирания даже не всегда ясно, чего именно не хватает."
        # DOCX 3.0: абзац 21838
        "Я отвёл взгляд от воды."
        # DOCX 3.0: абзац 21839
        "Девятка положил камешек на ствол рядом, но ладонь оставил на коре."
        # DOCX 3.0: абзац 21840
        ns_nines "Когда я только очутился в этом лагере, старался воспринимать всё происходящее как обычный временный сбой."
        # DOCX 3.0: абзац 21840
        ns_nines "Думал, рано или поздно пойму, как сюда попал, и всё закончится."
        # DOCX 3.0: абзац 21841
        ns_semyon "А теперь не хочешь, чтобы кончилось?"
        # DOCX 3.0: абзац 21842
        ns_nines "Не знаю."
        # DOCX 3.0: абзац 21842
        ns_nines "Наверное, просто страшно потерять то, что здесь появилось."
        # DOCX 3.0: абзац 21843
        "Он глянул на прибор у своих ног."
        # DOCX 3.0: абзац 21844
        ns_nines "Допустим, мы найдём способ закрыть пересечение."
        # DOCX 3.0: абзац 21844
        ns_nines "Или кончится смена и за тобой придёт автобус."
        # DOCX 3.0: абзац 21844
        ns_nines "Что тогда?"
        # DOCX 3.0: абзац 21845
        "Я не успел ответить."
        # DOCX 3.0: абзац 21846
        ns_nines "Я ведь даже не знаю, увижу ли тебя снова."
        # DOCX 3.0: абзац 21847
        "Последние слова прозвучали заметно тише."
        # DOCX 3.0: абзац 21848
        "Я накрыл его пальцы правой ладонью."
        # DOCX 3.0: абзац 21849
        "Девятка опустил взгляд на наши руки."
        if ns_edition_flags.get('v6_closeness', 0) >= 1:
            # DOCX 3.0: абзац 21851
            "Он почти сразу развернул ладонь и переплёл свои пальцы с моими."
            # DOCX 3.0: абзац 21852
            "Я несильно сжал его руку."
            # DOCX 3.0: абзац 21853
            "Девятка придвинулся ближе."
        # DOCX 3.0: абзац 21855
        ns_semyon "Не стану обещать, что знаю, чем всё кончится."
        # DOCX 3.0: абзац 21855
        ns_semyon "Сам понятия не имею."
        # DOCX 3.0: абзац 21856
        "Девятка поднял голову."
        # DOCX 3.0: абзац 21857
        ns_semyon "Но сейчас я здесь."
        # DOCX 3.0: абзац 21857
        ns_semyon "И отворачиваться от тебя только потому, что когда-нибудь нам, может быть, придётся разойтись, я не собираюсь."
        # DOCX 3.0: абзац 21858
        ns_nines "Даже если ответ так и не найдётся?"
        # DOCX 3.0: абзац 21859
        ns_semyon "Даже если не найдётся."
        # DOCX 3.0: абзац 21860
        "Он пару мгновений молча смотрел на меня."
        # DOCX 3.0: абзац 21861
        "Потом слегка подался в мою сторону."
        # DOCX 3.0: абзац 21862
        "Я осторожно отпустил его пальцы, повернулся всем корпусом и крепко обнял здоровой правой рукой за плечи."
        # DOCX 3.0: абзац 21863
        "Девятка осторожно обнял меня в ответ, стараясь не задеть забинтованное левое запястье."
        # DOCX 21864: MUSIC a_promise_from_distant_days, плавное появление
        $ ns_play_music('a_promise_from_distant_days', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 21865
        "Девятка выдохнул мне в плечо."
        # DOCX 3.0: абзац 21866
        ns_nines "От тебя пахнет сосной."
        # DOCX 3.0: абзац 21867
        ns_semyon "А от тебя канифолью."
        # DOCX 3.0: абзац 21868
        "Он тихо рассмеялся."
        # DOCX 3.0: абзац 21869
        ns_nines "Не лучший аромат для такого момента, да?"
        # DOCX 3.0: абзац 21870
        ns_semyon "Зато невозможно перепутать тебя с кем-нибудь ещё."
        # DOCX 3.0: абзац 21871
        "Я почувствовал, как он снова засмеялся, уткнувшись лицом мне в рубашку."
        # DOCX 21872: Пауза
        # DOCX 3.0: абзац 21873
        "Когда Девятка немного отстранился, я убрал правую руку с его плеча."
        # DOCX 3.0: абзац 21874
        "Он поднял голову."
        # DOCX 3.0: абзац 21875
        "Между нами оставалось совсем немного места."
        # DOCX 3.0: абзац 21876
        "В последних лучах заката его белые волосы отливали тёплым золотом."
        # DOCX 3.0: абзац 21876
        "Одна прядь сползла на глаза, и он машинально откинул её пальцами."
        # DOCX 3.0: абзац 21877
        ns_nines "Семён… можно?"
        # DOCX 3.0: абзац 21878
        "Он замер, дожидаясь моего ответа."
        # DOCX 3.0: абзац 21879
        "Я улыбнулся."
        # DOCX 3.0: абзац 21880
        ns_semyon "Нужно."
        # DOCX 3.0: абзац 21881
        "Девятка улыбнулся в ответ."
        # DOCX 3.0: абзац 21882
        "Я наклонился к нему, а он подался навстречу."
        # DOCX 21883: HIDE 9S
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
        # DOCX 21883: CG cg_v6_n9_river_sunset
        show expression Solid("#000000") as ns_ed_frame zorder 100
        $ renpy.with_statement(Dissolve(.65), always=True)
        # DOCX 21883: Новый CG (нет в оригинальном БЛ): берег озера на закате, старый поваленный ствол; Семён и 9S в пионерской форме без повязки целуются в последнем вечернем свете
        # DOCX 21883: SET v6_closeness = v6_closeness + 1
        $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
        # DOCX 3.0: абзац 21884
        "Наши губы встретились."
        # DOCX 3.0: абзац 21884
        "Лёгкий вечерний ветер с озера успел остудить его кожу, но стоило ему податься ближе, как я уже отчётливо чувствовал его тёплое дыхание."
        # DOCX 3.0: абзац 21884
        "Мы осторожно отстранились, не отводя глаз друг от друга."
        # DOCX 21885: CG OFF
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        $ renpy.with_statement(Dissolve(.65), always=True)
        # DOCX 21885: BG берег озера, вечер
        $ ns_d1_time = "ВЕЧЕР"
        hide ns_lit_caption
        hide ns_ed_frame
        hide black
        show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_beach_sunset', 'ext_beach_sunset')) as ns_d1_bg zorder -10
        $ ns_v33_background = 'ext_beach_sunset'
        $ ns_v33_cg = None
        $ ns_room_ambience('ext_beach_sunset')
        $ renpy.with_statement(Dissolve(.75), always=True)
        # DOCX 21885: AMB тихий плеск воды, шелест камыша
        $ ns_play_ambience('ambience_lake_shore_day')
        # DOCX 21885: SHOW 9S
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
        # DOCX 3.0: абзац 21886
        "Я заметил, что галстук Девятки зажало между нами, и теперь он смешно торчал вбок."
        # DOCX 3.0: абзац 21887
        ns_semyon "Погоди."
        # DOCX 3.0: абзац 21888
        "Я поправил его правой рукой."
        # DOCX 3.0: абзац 21889
        "Девятка опустил взгляд."
        # DOCX 3.0: абзац 21890
        ns_nines "Спасибо."
        # DOCX 3.0: абзац 21891
        "Он улыбнулся и положил ладонь на ствол рядом с моей."
        # DOCX 3.0: абзац 21892
        "Некоторое время мы молча глядели на воду."
        # DOCX 3.0: абзац 21893
        ns_nines "Забавно."
        # DOCX 3.0: абзац 21894
        ns_semyon "Что именно?"
        # DOCX 3.0: абзац 21895
        ns_nines "Похоже, впервые за весь день я вообще ничего не считал."
        # DOCX 3.0: абзац 21896
        ns_semyon "Надо же."
        # DOCX 3.0: абзац 21896
        ns_semyon "Выходит, сканер всё-таки умеет выключаться."
        # DOCX 3.0: абзац 21897
        "Девятка рассмеялся."
        if ns_edition_flags.get('v6_closeness', 0) >= 2:
            # DOCX 3.0: абзац 21899
            ns_nines "Хотя на крыше тоже было здорово."
            # DOCX 3.0: абзац 21900
            ns_semyon "Даже с учётом лестницы?"
            # DOCX 3.0: абзац 21901
            ns_nines "Даже с учётом лестницы."
            # DOCX 3.0: абзац 21901
            ns_nines "Особенно когда ты заметил, что стрелка поползла вверх."
            # DOCX 3.0: абзац 21902
            "Он кивнул на прибор у своих ног."
            # DOCX 3.0: абзац 21903
            ns_nines "Обычно сразу хочется записать результат и бежать к следующей проверке."
            # DOCX 3.0: абзац 21903
            ns_nines "А сегодня первым делом захотелось показать его тебе."
            # DOCX 3.0: абзац 21904
            ns_semyon "И у тебя вышло."
            # DOCX 3.0: абзац 21904
            ns_semyon "Правда, я всё ещё уверен, что без синей изоленты ничего бы не взлетело."
            # DOCX 3.0: абзац 21905
            ns_nines "Семён!"
            # DOCX 3.0: абзац 21906
            "Я рассмеялся."
            # DOCX 3.0: абзац 21907
            "Он покачал головой и прижался плечом к моему."
            # DOCX 3.0: абзац 21908
            ns_nines "Хорошо, что мы сегодня полезли туда вместе."
            # DOCX 3.0: абзац 21909
            ns_semyon "Я тоже так думаю."
        else:
            # DOCX 3.0: абзац 21911
            "Девятка немного придвинулся ближе."
            # DOCX 3.0: абзац 21912
            ns_nines "Похоже, только рядом с тобой."
            # DOCX 3.0: абзац 21913
            "Я улыбнулся и снова взял его за руку."
        # DOCX 3.0: абзац 21915
        "На сухом стволе у самого его локтя по-прежнему лежал гладкий озерный камешек."
        # DOCX 3.0: абзац 21915
        "Прибор у ног оставался тёмным и выключенным, и Девятка даже не потянулся за ним."
        # D4-N9E3. Не только про прибор
    else:
        # DOCX 21918: MUSIC lets_be_friends, плавное появление
        $ ns_play_music('lets_be_friends', loop=True, restart=False, fadein=2.0)
        # DOCX 3.0: абзац 21919
        "Девятка провёл большим пальцем по камешку и слегка повернулся ко мне."
        # DOCX 3.0: абзац 21920
        ns_nines "Знаешь, в Бункере я не совсем понимал, что значит делить комнату с соседом."
        # DOCX 3.0: абзац 21921
        ns_semyon "Вы там разве не вместе жили?"
        # DOCX 3.0: абзац 21922
        ns_nines "У меня была отдельная комната."
        # DOCX 3.0: абзац 21922
        ns_nines "Возвращался с задания, перебирал свежие данные, занимался своими делами."
        # DOCX 3.0: абзац 21922
        ns_nines "Если никто не выходил на связь, вокруг стояла тишина."
        # DOCX 3.0: абзац 21923
        "Он посмотрел на озеро."
        # DOCX 3.0: абзац 21924
        ns_nines "А вчера мы пришли в домик."
        # DOCX 3.0: абзац 21924
        ns_nines "Ты лёг на соседнюю кровать, долго устраивал руку, чтобы не задеть запястье."
        # DOCX 3.0: абзац 21924
        ns_nines "На столе горела лампа."
        # DOCX 3.0: абзац 21925
        "Я вспомнил её мягкий жёлтый свет на стене."
        # DOCX 3.0: абзац 21926
        ns_nines "Вроде бы ерунда."
        # DOCX 3.0: абзац 21926
        ns_nines "Но в той комнате мне было куда спокойнее, чем у себя."
        # DOCX 3.0: абзац 21927
        ns_semyon "Выходит, я работаю у тебя вместо ночника?"
        # DOCX 3.0: абзац 21928
        "Девятка рассмеялся."
        # DOCX 3.0: абзац 21929
        ns_nines "Нет!"
        # DOCX 3.0: абзац 21929
        ns_nines "Скорее… Знаешь, когда рядом есть человек, на которого можно опереться."
        # DOCX 3.0: абзац 21930
        ns_semyon "Опора?"
        # DOCX 3.0: абзац 21931
        ns_nines "Да."
        # DOCX 3.0: абзац 21931
        ns_nines "Пожалуй, так точнее."
        # DOCX 3.0: абзац 21932
        "Он перекатил камешек на ладонь, подался вперёд и пустил его плашмя по воде."
        # DOCX 21933: SFX два коротких всплеска воды
        # DOCX 3.0: абзац 21934
        "Камешек дважды прыгнул по гладкой поверхности и ушёл на дно."
        # DOCX 3.0: абзац 21935
        ns_semyon "Между прочим, без такого соседа я бы вчера, глядишь, окончательно перебрался под одеяло."
        # DOCX 3.0: абзац 21935
        ns_semyon "И выползал бы оттуда исключительно к завтраку."
        # DOCX 3.0: абзац 21936
        ns_nines "Настолько не по себе было?"
        # DOCX 3.0: абзац 21937
        ns_semyon "Да уж не особенно весело."
        # DOCX 3.0: абзац 21937
        ns_semyon "Зато сегодня вдвоём собрали антенну, которая даже заработала."
        # DOCX 3.0: абзац 21938
        "Девятка улыбнулся."
        # DOCX 3.0: абзац 21939
        ns_nines "Ты всё-таки сомневался, что она заработает?"
        # DOCX 3.0: абзац 21940
        ns_semyon "До появления синей изоленты — однозначно."
        # DOCX 3.0: абзац 21941
        "Он покачал головой."
        # DOCX 3.0: абзац 21942
        ns_nines "Никогда ты мне её не забудешь."
        # DOCX 3.0: абзац 21943
        ns_semyon "Разумеется."
        # DOCX 3.0: абзац 21943
        ns_semyon "Это ключевая веха в истории нашего технического кружка."
        if ns_edition_flags.get('v6_closeness', 0) >= 1:
            # DOCX 3.0: абзац 21945
            "Девятка придвинулся ближе, не задев раскрытый чехол в песке."
            # DOCX 3.0: абзац 21946
            "Наши плечи почти соприкоснулись."
            # DOCX 3.0: абзац 21947
            "Я отметил, что теперь он гораздо реже косится на прибор у ног."
            # DOCX 3.0: абзац 21948
            ns_semyon "А ведь неплохо сегодня поработали."
            # DOCX 3.0: абзац 21949
            ns_nines "Да."
            # DOCX 3.0: абзац 21949
            ns_nines "Особенно учитывая, что утром я ещё не верил, будто выйдет вообще поймать сигнал из клуба."
            # DOCX 3.0: абзац 21950
            ns_semyon "Зато теперь есть от чего оттолкнуться."
            # DOCX 3.0: абзац 21951
            "Он кивнул и остался сидеть рядом."
        # DOCX 3.0: абзац 21953
        "Я глянул на плоские камешки у самой воды."
        # DOCX 3.0: абзац 21953
        "Пара из них по форме и правда напоминала шашки."
        # DOCX 3.0: абзац 21954
        ns_semyon "Слушай, а давай завтра после проверки в шахматы сыграем?"
        # DOCX 3.0: абзац 21955
        "Девятка мгновенно повернулся ко мне."
        # DOCX 3.0: абзац 21956
        ns_nines "Давай!"
        # DOCX 3.0: абзац 21957
        ns_semyon "Только с одним условием."
        # DOCX 3.0: абзац 21957
        ns_semyon "Без просчёта на двадцать ходов вперёд."
        # DOCX 3.0: абзац 21958
        ns_nines "А обычным способом считать можно?"
        # DOCX 3.0: абзац 21959
        ns_semyon "Обычным — пожалуйста."
        # DOCX 3.0: абзац 21959
        ns_semyon "Должен же у меня остаться хотя бы теоретический шанс."
        # DOCX 3.0: абзац 21960
        ns_nines "Ладно."
        # DOCX 3.0: абзац 21960
        ns_nines "Хотя тут многое будет зависеть от твоих ходов."
        # DOCX 3.0: абзац 21961
        "Я легонько толкнул его правым плечом."
        # DOCX 3.0: абзац 21962
        ns_semyon "Вот сейчас мог бы и проявить солидарность с товарищем."
        # DOCX 3.0: абзац 21963
        "Он рассмеялся и ответил таким же толчком."
        # DOCX 3.0: абзац 21964
        "Потом немного помолчал."
        # DOCX 3.0: абзац 21965
        ns_nines "Семён, спасибо тебе."
        # DOCX 3.0: абзац 21966
        ns_semyon "За что?"
        # DOCX 3.0: абзац 21967
        ns_nines "За то, что не начал смотреть на меня по-другому после вчерашнего."
        # DOCX 3.0: абзац 21967
        ns_nines "Я, честно говоря, не знал, как мы сегодня вообще будем говорить."
        # DOCX 3.0: абзац 21968
        ns_semyon "Девятка, мы же соседи."
        # DOCX 3.0: абзац 21968
        ns_semyon "Да и где я ещё найду человека, который умеет паять и согласен сыграть со мной в шахматы?"
        # DOCX 3.0: абзац 21969
        ns_nines "Даже если я выиграю?"
        # DOCX 3.0: абзац 21970
        ns_semyon "Тогда придётся требовать реванш."
        # DOCX 3.0: абзац 21970
        ns_semyon "Тут уж без вариантов."
        # DOCX 3.0: абзац 21971
        "Он улыбнулся."
        # DOCX 3.0: абзац 21972
        ns_nines "Договорились."
        # DOCX 3.0: абзац 21973
        "Я вытянул ноги и снова повернулся к озеру."
        # DOCX 3.0: абзац 21974
        "Сидеть тут ещё пару минут оказалось куда приятнее, чем торопиться обратно."
    # DOCX 21976: Общая ветка
    # DOCX 21977: Пауза
    # DOCX 3.0: абзац 21978
    "Озеро постепенно наливалось тёмно-синим цветом."
    # DOCX 3.0: абзац 21979
    "На противоположном берегу уже сливались отдельные кроны, а со стороны лагеря сквозь стволы пробился жёлтый свет фонарей."
    # DOCX 3.0: абзац 21980
    "Девятка глянул в сторону дорожки."
    # DOCX 3.0: абзац 21981
    ns_nines "Пожалуй, пора возвращаться."
    # DOCX 3.0: абзац 21982
    ns_semyon "Ага."
    # DOCX 3.0: абзац 21982
    ns_semyon "А то ещё будем искать тропинку впотьмах."
    # DOCX 3.0: абзац 21983
    "Он неспешно наклонился к песку, осторожно снял прибор с раскрытого чехла и бережно уложил его внутрь."
    # DOCX 21984: SFX звук застёгиваемой молнии
    # DOCX 3.0: абзац 21985
    "Затем похлопал по карману шорт с блокнотом и карандашом."
    # DOCX 3.0: абзац 21986
    ns_nines "Всё на месте."
    # DOCX 3.0: абзац 21987
    "Я поднялся со ствола, оперевшись правой ладонью о колено, и отряхнул шорты от мелкой коры."
    # DOCX 3.0: абзац 21988
    "Девятка подхватил чехол с прибором."
    # DOCX 3.0: абзац 21989
    ns_nines "Может, сначала зайдём в столовую?"
    # DOCX 3.0: абзац 21989
    ns_nines "Проверим, успеваем ли ещё поужинать."
    # DOCX 3.0: абзац 21990
    ns_semyon "Поддерживаю."
    # DOCX 3.0: абзац 21990
    ns_semyon "На чистом энтузиазме до завтра не доживу."
    # DOCX 3.0: абзац 21991
    ns_nines "А потом можно спросить у Белой, надо ли ей сегодня смотреть новые замеры."
    # DOCX 3.0: абзац 21992
    ns_semyon "Только после еды."
    # DOCX 3.0: абзац 21993
    ns_nines "Хорошо, после еды."
    # DOCX 21994: BG дорожка от озера, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_beach_sunset', 'ext_beach_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_beach_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_beach_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 21994: AMB стрекот сверчков, шелест листвы, постепенно затихающий плеск воды
    $ ns_play_ambience('ambience_lake_shore_day')
    # DOCX 3.0: абзац 21995
    "Мы не торопясь поднялись по знакомой песчаной дорожке обратно к освещённому лагерю."
    # DOCX 3.0: абзац 21996
    "У первого фонаря Девятка сбавил шаг, дожидаясь, пока я обойду выступавший из земли корень."
    # DOCX 3.0: абзац 21997
    "Дальше мы шли плечом к плечу."
    # DOCX 21998: JUMP V6D4_N9_WATCH
    jump ns_lit_d4_n9w
