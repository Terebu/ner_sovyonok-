# -*- coding: utf-8 -*-
label ns_ed_3_05630:
    pass
    $ save_name = "D3-07H — Не просить доказательств"
    $ ns_d1_scene_name = "D3-07H — Не просить доказательств"
    $ ns_v611_scene = "D3-07H"
    # Музыкальный акцент: Спокойное доверие Пополе.
    play music "mods/Nier sovyonok/audio/ost/calm_waters.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["calm_waters"])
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
    "За спиной послышались шаги."
    "Я обернулся и увидел Пополу, выходившую из домика Белой."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ну что, домой собираетесь?"
    ns_semyon "Да."
    ns_semyon "А ты?"
    $ ns_reveal_name('popola')
    ns_popola "Мне ещё в медпункт нужно зайти."
    ns_popola "Оставила там сумку после волейбола."
    "Я посмотрел на Девятку, ожидавшего меня возле двери."
    ns_semyon "Может, проводим?"
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Давай."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась и первой спустилась с крыльца."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Мы последовали за ней."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "До медпункта добрались без особых разговоров."
    "Я несколько раз ловил себя на том, что присматриваюсь к движениям Пополы."
    "После разговора с Белой даже самые обыкновенные вещи невольно привлекали моё внимание."
    "То, как девушка шла."
    "Как отводила волосы от лица, когда их трогал ветер."
    "Как иногда поглядывала под ноги, чтобы не оступиться на плохо освещённом участке дорожки."
    "И это начинало раздражать меня самого."
    "Ещё несколько часов назад я совершенно не задумывался над подобными вещами."
    "Мы просто играли в волейбол."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Поднимаясь на крыльцо медпункта, Попола взялась за перила и осторожно перенесла вес на здоровую ногу."
    "На колене по-прежнему оставался пластырь."
    "Девушка заметила мой взгляд и остановилась на верхней ступеньке."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Что такое?"
    "Я уже собирался спросить, действительно ли она чувствует боль так же, как я."
    "Может быть, даже попросить её каким-нибудь образом это доказать."
    "Однако вовремя осёкся."
    "И что она должна сделать?"
    "Снять пластырь?"
    "Удариться коленом, чтобы удовлетворить моё любопытство?"
    "Да и что это вообще мне докажет?"
    "Я посмотрел на собственную перевязанную руку."
    "Попола ведь не просила меня лишний раз пошевелить запястьем только для того, чтобы убедиться, насколько мне больно."
    ns_semyon "Ты сама-то как себя чувствуешь?"
    "Попола, кажется, не ожидала такого вопроса."
    "Она отпустила перила и посмотрела на колено."
    $ ns_reveal_name('popola')
    ns_popola "Саднит, когда сильно сгибаю ногу."
    ns_popola "А в остальном…"
    "Девушка присела на скамейку возле двери."
    $ ns_reveal_name('popola')
    ns_popola "Устала, если честно."
    "Я поднялся на крыльцо."
    ns_semyon "После сегодняшнего дня неудивительно."
    $ ns_reveal_name('popola')
    ns_popola "Да уж."
    ns_popola "Хотя волейбол мне всё равно понравился."
    "Она улыбнулась и осторожно выпрямила ногу."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Завтра тоже собираешься играть?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_thoughtful_thoughtful',):
        show ns_ed_popola pioneer_thoughtful_thoughtful as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола задумалась."
    $ ns_reveal_name('popola')
    ns_popola "Посмотрю, как буду себя чувствовать."
    ns_popola "Сегодня уже достаточно."
    ns_semyon "Ну, счёт никто не отнимет."
    $ ns_reveal_name('popola')
    ns_popola "Вот именно!"
    "Она негромко рассмеялась."
    "Я вспомнил сегодняшнюю игру."
    "Как мы стояли по обе стороны сетки, как 6O объявляла очередное заработанное очко, как Попола всё-таки настояла на том, чтобы закончить последнюю партию."
    "Тогда я тоже переживал из-за её колена."
    "И мне совершенно не требовалось никаких дополнительных объяснений, чтобы предложить ей сходить в медпункт."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я поправил край повязки и опустил руку."
    "Расспрашивать Пополу о том, как именно она чувствует боль, сейчас не хотелось."
    ns_semyon "Спасибо тебе за сегодняшний день."
    "Попола подняла голову."
    $ ns_reveal_name('popola')
    ns_popola "И тебе, Семён."
    "Мы немного помолчали."
    "С крыльца было хорошо видно Девятку, ожидавшего нас возле дорожки."
    "Попола тоже посмотрела в его сторону."
    "Затем поднялась со скамейки и достала ключ от медпункта."
    $ ns_reveal_name('popola')
    ns_popola "Ладно."
    ns_popola "Заберу сумку и тоже пойду отдыхать."
    ns_semyon "Тогда спокойной ночи."
    $ ns_reveal_name('popola')
    ns_popola "Спокойной ночи."
    ns_popola "И береги руку."
    "Я приподнял перевязанное запястье."
    ns_semyon "Постараюсь."
    "Она улыбнулась, открыла дверь и вошла в медпункт."
    "Я ещё несколько секунд постоял на крыльце, после чего спустился к Девятке."
    show ns_ed_popola pioneer_thoughtful_thoughtful as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Теперь домой?"
    ns_semyon "Да."
    ns_semyon "Пора отдыхать."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы вернулись на освещённую аллею и направились к своему домику."
    "На сегодня разговоров хватит."
    "Оставалось добраться до кровати."
    jump ns_ed_3_05693
    jump ns_ed_3_05692
