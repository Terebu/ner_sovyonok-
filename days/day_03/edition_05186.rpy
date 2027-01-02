# -*- coding: utf-8 -*-
label ns_ed_3_05186:
    pass
    $ save_name = "D3-07A — Просьба вместо приказа"
    $ ns_d1_scene_name = "D3-07A — Просьба вместо приказа"
    $ ns_v611_scene = "D3-07A"
    # Музыкальный акцент: Личный разговор после пережитой опасности.
    play music "mods/Nier sovyonok/audio/ost/this_feeling.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["this_feeling"])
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
    # DOCX служебная ремарка, абзац 16139: Вариант: 2B
    # DOCX служебная ремарка, абзац 16140: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью / SFX: тихий ночной лагерь, редкие голоса вдалеке
    # DOCX 3.0: абзац 16142
    "Девятка уже ждал на крыльце."
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16143
    ns_nines "Ну что, домой?"
    # DOCX 3.0: абзац 16144
    ns_semyon "Да, пошли."
    # DOCX 3.0: абзац 16145
    "Я спустился по ступенькам, придерживая перевязанное запястье у живота, и Девятка пошёл рядом."
    # DOCX служебная ремарка, абзац 16146: Переход: dissolve / Фон: ext_path_night — освещённая ночная аллея
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16148
    "У освещённого поворота я заметил знакомую фигуру."
    # DOCX служебная ремарка, абзац 16149: Спрайт: 2B (стандартная белая пионерская форма, без повязки, поправляет галстук)
    # DOCX 3.0: абзац 16150
    "2B стояла прямо под фонарём и поправляла пионерский галстук — на ней снова была обычная белая рубашка."
    # DOCX 3.0: абзац 16151
    "Недавно я видел её в чёрном платье посреди мёртвой улицы."
    # DOCX 3.0: абзац 16151
    # LIT31: redundant observation omitted.
    # DOCX 3.0: абзац 16152
    "Заметив нас, она шагнула навстречу."
    show ns_ed_twob pioneer_relaxed_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16153
    ns_twob "Семён, как рука?"
    # DOCX 3.0: абзац 16155
    ns_semyon "Попола всё обработала."
    # DOCX 3.0: абзац 16155
    ns_semyon "Жить можно."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16156
    ns_twob "Хорошо."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16158
    ns_twob "Вы в домик?"
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.28)
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16159
    ns_nines "Ага."
    # DOCX 3.0: абзац 16160
    "Она отступила на шаг, уступая дорогу."
    # DOCX 3.0: абзац 16161
    "Я прошёл мимо, но через пару шагов притормозил."
    # DOCX 3.0: абзац 16162
    ns_semyon "2B, подожди."
    # DOCX 3.0: абзац 16165
    ns_semyon "Пройдёшься с нами?"
    # DOCX 3.0: абзац 16165
    ns_semyon "Хотя бы до следующей развилки."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16167
    ns_twob "Конечно."
    # DOCX 3.0: абзац 16168
    "Она поравнялась со мной, и мы двинулись дальше втроём."
    # DOCX 3.0: абзац 16169
    "Какое-то время шли в полной тишине — говорить сейчас вообще не хотелось."
    # DOCX 3.0: абзац 16170
    "Хватало того, что с одного бока звучат шаги Девятки, а с другого — шаги 2B."
    # DOCX 3.0: абзац 16171
    "У следующего фонаря я сам не заметил, как сбавил темп."
    # DOCX 3.0: абзац 16172
    "Дальше тянулся тёмный, плохо освещённый прогон аллеи."
    # DOCX 3.0: абзац 16173
    "Ничего странного там не виднелось, но мне всё равно захотелось лишнюю пару секунд постоять в круге света."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16175
    ns_twob "Постоим немного?"
    # DOCX 3.0: абзац 16177
    ns_semyon "Нет, нормально."
    # DOCX 3.0: абзац 16177
    ns_semyon "Только давайте не спешить."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16178
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 16179
    "Девятка тоже сбавил шаг."
    # DOCX 3.0: абзац 16180
    "Мы спокойно прошли тёмный отрезок и снова вышли под жёлтый фонарь."
    # DOCX 3.0: абзац 16181
    "На миг стало даже неловко за собственную осторожность, но ни 2B, ни Девятка словом об этом не обмолвились."
label ns_ed_3_05226:
    pass
    if not (ns_edition_flags.get('day3_two_b_walk', -1) == 0):
        jump ns_ed_3_05234
    # DOCX служебная ремарка, абзац 16182: IF днём 2B предложила Семёну прогулку на завтра
    # DOCX 3.0: абзац 16183
    "У самой развилки вспомнился наш дневной уговор."
    # DOCX 3.0: абзац 16184
    ns_semyon "Слушай, насчёт завтрашней прогулки…"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16186
    ns_twob "Если захочешь — пойдём."
    # DOCX 3.0: абзац 16187
    ns_semyon "Даже после всего сегодняшнего?"
    # DOCX 3.0: абзац 16188
    ns_twob "Если тебе будет удобно."
    # DOCX 3.0: абзац 16189
    "Я, кажется, впервые за вечер улыбнулся без усилия."
    # DOCX 3.0: абзац 16190
    ns_semyon "Думаю, захочу."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16191
    ns_twob "Тогда до завтра."
    # DOCX 3.0: абзац 16192
    "Хоть встречу завтра не отменили."
    # DOCX 3.0: абзац 16192
    "На этом пока и спасибо."
    jump ns_ed_3_05243
label ns_ed_3_05234:
    pass
    if not (ns_edition_flags.get('day3_two_b_walk', -1) == 1):
        jump ns_ed_3_05243
    # DOCX служебная ремарка, абзац 16193: END
    # DOCX служебная ремарка, абзац 16194: IF днём Семён и 2B вернули колоду A2
    # DOCX 3.0: абзац 16196
    ns_semyon "А карточный реванш-то ещё в силе?"
    if renpy.showing('ns_d1_twob') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_twob') != ('pioneer_idle_surprised',):
        show ns_ed_twob pioneer_idle_surprised as ns_d1_twob at renpy.get_at_list('ns_d1_twob')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16197
    "2B удивлённо приподняла брови."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16198
    ns_twob "Конечно."
    # DOCX 3.0: абзац 16199
    ns_semyon "Вот и ладно."
    # DOCX 3.0: абзац 16199
    ns_semyon "Хоть что-то сегодня не перевернулось с ног на голову."
    $ ns_reveal_name('twob')
    # DOCX служебная ремарка, абзац 16200: Спрайт: 2B — лёгкая улыбка
    # DOCX 3.0: абзац 16201
    ns_twob "Только победу во второй партии я тебе не обещаю."
    # DOCX 3.0: абзац 16202
    ns_semyon "И отлично, иначе было бы скучно."
    # DOCX 3.0: абзац 16203
    "Дурацкая колода."
    # DOCX 3.0: абзац 16203
    "Никогда бы не подумал, что стану так ждать реванша."
label ns_ed_3_05243:
    pass
    # DOCX служебная ремарка, абзац 16204: END
    # DOCX 3.0: абзац 16205
    "2B остановилась на развилке."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16206
    ns_twob "Дальше до домика два шага."
    # DOCX 3.0: абзац 16206
    ns_twob "Дойдёте?"
    # DOCX 3.0: абзац 16208
    ns_semyon "Дойдём."
    # DOCX 3.0: абзац 16208
    ns_semyon "Спасибо, что прошлась с нами."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16209
    ns_twob "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16210
    ns_semyon "И тебе."
    hide ns_d1_twob
    show ns_ed_nines as ns_d1_nines at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 16211: Спрайт: 2B уходит по соседней аллее
    # DOCX 3.0: абзац 16213
    "Перед глазами опять мелькнула та улица, где 2B командовала, куда бежать."
    # DOCX 3.0: абзац 16214
    "Сейчас я сам попросил её пройтись с нами."
    # DOCX 3.0: абзац 16214
    "И она согласилась."
    # DOCX 3.0: абзац 16215
    ns_semyon "Ну что, теперь к себе?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16216
    ns_nines "Пошли."
    # DOCX 3.0: абзац 16217
    "Мы свернули на дорожку к двенадцатому домику: вопросов в голове не убавилось, но дойти до кровати я теперь точно был готов."
    jump ns_ed_3_05693
    jump ns_ed_3_05256
