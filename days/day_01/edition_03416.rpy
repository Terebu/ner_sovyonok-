# -*- coding: utf-8 -*-
label ns_ed_1_03416:
    pass
    $ save_name = "Сцена 6. Пора спать"
    $ ns_d1_scene_name = "Сцена 6. Пора спать"
    $ ns_v611_scene = "Сцена 6. Пора спать"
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
    # DOCX 3.0: абзац 5017
    "Когда композиция закончилась, я глянул на часы — пора было собираться ко сну."
    # DOCX 3.0: абзац 5018
    "Я встал, забрал со спинки стула уже высохшее полотенце и достал из тумбочки мыльницу с зубной щёткой."
    # DOCX 3.0: абзац 5019
    ns_semyon "Я к умывальникам."
    # DOCX 3.0: абзац 5019
    ns_semyon "Ты уже сходил?"
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5020
    ns_nines "Ага, пока ты на концерте был."
    # DOCX 3.0: абзац 5021
    ns_semyon "Тогда я быстро."
    hide ns_ed_frame
    $ ns_background('ext_washstand_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience("ambience_camp_center_night")
    # DOCX служебная ремарка, абзац 5022: Фон: ext_washstand_night — лагерные умывальники ночью, свет одинокого фонаря (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 5023: Звук: шум воды из крана
    # DOCX 3.0: абзац 5024
    "До умывальников я дошёл один, перебираясь из одного жёлтого круга фонарей в другой."
    # DOCX 3.0: абзац 5027
    "У умывальников, где днём вечно толкались и болтали, сейчас было пусто и тихо."
    play audio "sound/sfx/open_water_sink.ogg" volume .30
    play sound "mods/Nier sovyonok/audio/sfx/water_sink_quiet.ogg" loop fadein .3
    # DOCX 3.0: абзац 5028
    "Я открыл кран и плеснул водой в лицо."
    # DOCX 3.0: абзац 5029
    "Ледяная."
    # DOCX 3.0: абзац 5030
    "Настолько, что сонливость как рукой сняло за долю секунды."
    # DOCX 3.0: абзац 5031
    ns_semyon "Ух ты…"
    # DOCX 3.0: абзац 5032
    "Я вытер лицо полотенцем."
    # DOCX 3.0: абзац 5033
    "Бесплатная криотерапия, включено в путёвку."
    stop sound fadeout .25
    play audio "sound/sfx/close_water_sink.ogg" volume .28
    # DOCX 3.0: абзац 5034
    "Почистив зубы, я аккуратно сложил щётку обратно в мыльницу, перекинул полотенце через плечо и пошёл обратно к двенадцатому домику."
    # DOCX служебная ремарка, абзац 5036: Фон: int_house_of_mt_night — интерьер домика Семёна и 9S ночью (стандартный фон БЛ)
    # DOCX 3.0: абзац 5037
    "Вернувшись, я запер дверь и положил ключ на тумбочку."
    hide ns_ed_frame
    $ ns_background('int_ns_d3_bg05_cabin_desk_lamp', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    show ns_ed_cg ed1_8 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 5038
    "Радио ещё тихо наигрывало какую-то мелодию, а 9S уже переоделся и сидел на своей кровати."
    # DOCX 3.0: абзац 5039
    "Я повесил полотенце сушиться на привычный крючок у двери, убрал мыльницу со щёткой в тумбочку и переоделся."
    # DOCX 3.0: абзац 5040
    "Пионерскую форму аккуратно сложил на спинку стула, чтобы утром не искать галстук по всей комнате, и наконец забрался под одеяло."
    # DOCX 3.0: абзац 5041
    "9S глянул на приёмник."
    hide ns_d1_nines  # Seated CG contains Nines in indoor clothing.
    # No separate standing sprite over the seated CG.
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5042
    ns_nines "Выключать?"
    # Keep seated CG while Semyon listens to the radio.
    # CG hide moved to actual standing cue.
    # DOCX 3.0: абзац 5043
    "Мелодия уже шла к финалу."
    # DOCX 3.0: абзац 5044
    ns_semyon "Давай дослушаем."
    # DOCX 3.0: абзац 5045
    "Он кивнул."
    # DOCX 3.0: абзац 5046
    "Я поправил подушку и повернулся на бок."
    # DOCX 3.0: абзац 5047
    "Музыка тихо доплыла до конца, растворившись в короткой паузе между треками."
    # DOCX 3.0: абзац 5048
    "Приёмник тихо шипел, за окном упорно трещали сверчки."
    # DOCX 3.0: абзац 5049
    "Через несколько секунд из динамика пробился спокойный, неторопливый голос ночного диктора."
    $ renpy.hide("ns_ed_frame"); renpy.with_statement(Dissolve(.65), always=True)  # DOCX 3.0: абзац 5050
    "9S встал, щёлкнул кнопкой на приёмнике и протянул руку к настольной лампе."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5051
    ns_nines "Свет гашу?"
    # DOCX 3.0: абзац 5052
    ns_semyon "Гаси."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    hide ns_ed_frame
    $ ns_background('int_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    # DOCX служебная ремарка, абзац 5053: Звук: щелчок выключателя
    # DOCX служебная ремарка, абзац 5054: Фон: int_house_of_mt_night2 — интерьер домика в темноте, тусклый свет фонаря из окна (стандартный фон БЛ)
    # DOCX 3.0: абзац 5055
    "Комната погрузилась в полумрак."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 5056
    "Через окно ложилась бледная полоса от уличного фонаря, едва обозначая стол и спинки стульев."
    # DOCX 3.0: абзац 5057
    "9S вернулся к себе, и зашуршало одеяло."
    hide ns_d1_nines  # Goodnight is heard from his bed in the dark.
    # Avoid incorrect pioneer uniform after the character changed clothes.
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5058
    ns_nines "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 5059
    ns_semyon "Спокойной ночи, 9S."
    # DOCX 3.0: абзац 5060
    "В комнате окончательно стало тихо."
    # DOCX 3.0: абзац 5061
    "Я закрыл глаза и постарался ни о чём не думать, но сон, как назло, не спешил приходить."
    # DOCX 3.0: абзац 5062
    "Голова ещё крутила обрывки разговоров, гитарные аккорды и яркие картинки с пакетиков семян, которые мы перебирали в библиотеке."
    # DOCX 3.0: абзац 5066
    "Я понятия не имел, с кем столкнусь завтра, кто подсядет за завтраком и какие дела придумают местные обитатели."
    # DOCX 3.0: абзац 5068
    "И эта неизвестность больше не вызывала раздражения."
    # DOCX 3.0: абзац 5069
    "Я перевернулся на другой бок."
    # DOCX 3.0: абзац 5070
    "За окном упорно трещал сверчок."
    # DOCX 3.0: абзац 5071
    "Интересно, распустится завтра тот бутон, который показывала 6O?"
    # DOCX 3.0: абзац 5072
    "Надо будет не забыть глянуть по дороге."
    # DOCX 3.0: абзац 5073
    "Да и за библиотечную книгу пора взяться нормально, чтобы перед 21O не краснеть."
    # DOCX 3.0: абзац 5075
    "Обычно я с первого дня считал часы до конца смены."
    # DOCX 3.0: абзац 5076
    "А сегодня вдруг поймал себя на том, что мне действительно интересно, что будет завтра."
    # DOCX 3.0: абзац 5077
    "Не для того, чтобы поскорее раскусить очередную загадку лагеря, найти лазейку в расписании автобусов и сбежать обратно в свою привычную рутину."
    # DOCX 3.0: абзац 5078
    "Просто хотелось увидеть продолжение."
    # DOCX 3.0: абзац 5080
    "Ладно."
    # DOCX 3.0: абзац 5081
    "Завтра и посмотрим."
    # DOCX 3.0: абзац 5082
    "Я поглубже натянул одеяло до плеча и устроил голову на подушке."
    # DOCX 3.0: абзац 5083
    "Стрекот за окном стал совсем далёким, лагерь за стеной окончательно затих, мысли рассыпались на случайные кадры — и через пару минут я спокойно провалился в глубокий сон."
    window hide
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    window hide
    $ ns_day_silence()
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    jump ns_ed_2_00033
