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
    # DOCX служебная ремарка, абзац 16624: Вариант: Попола
    # DOCX служебная ремарка, абзац 16625: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью / Спрайт: Попола (выходит из домика, в стандартной пионерской форме, с пластырем на колене)
    # DOCX 3.0: абзац 16626
    "За спиной послышались лёгкие шаги."
    # DOCX 3.0: абзац 16627
    "Я обернулся: на крыльцо вышла Попола."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16628
    ns_popola "Ну что, к себе собираетесь?"
    # DOCX 3.0: абзац 16629
    ns_semyon "Да."
    # DOCX 3.0: абзац 16629
    ns_semyon "А ты?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16630
    ns_popola "Мне ещё в медпункт заглянуть надо."
    # DOCX 3.0: абзац 16630
    ns_popola "Сумку там после волейбола забыла."
    # DOCX 3.0: абзац 16631
    "Я посмотрел на Девятку, ждавшего у двери."
    # DOCX 3.0: абзац 16632
    ns_semyon "Проводим?"
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16633
    ns_nines "Давай."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16634
    "Попола улыбнулась и первой спустилась по ступенькам, а мы пошли следом."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16635: Переход: dissolve / Фон: ext_path_night — ночная аллея по дороге к медпункту
    # DOCX 3.0: абзац 16636
    "До медпункта дошли почти в полной тишине."
    # DOCX 3.0: абзац 16637
    "Несколько раз я ловил себя на том, что слишком пристально слежу за движениями Пополы: после признания Белой взгляд сам цеплялся за каждую мелочь."
    # DOCX 3.0: абзац 16638
    "Как она ставит ногу."
    # DOCX 3.0: абзац 16639
    "Как привычным жестом убирает со лба прядь, когда налетает ветер."
    # DOCX 3.0: абзац 16640
    "Как поглядывает под ноги на тёмном участке асфальта, чтобы не оступиться."
    # DOCX 3.0: абзац 16641
    "И от этой собственной подозрительности меня самого начинало коробить: ещё днём мы просто рубились в волейбол, и ни одна такая мысль даже рядом не пробегала."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16642: Переход: dissolve / Фон: ext_aidpost_night — крыльцо медпункта ночью
    # DOCX 3.0: абзац 16643
    "Поднимаясь на крыльцо медпункта, Попола взялась за перила и осторожно перенесла вес на здоровую ногу — на колене всё так же белел пластырь."
    # DOCX 3.0: абзац 16644
    "Она перехватила мой взгляд и остановилась на верхней ступеньке."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16645
    ns_popola "Что такое?"
    # DOCX 3.0: абзац 16646
    "С языка уже почти сорвался дурацкий вопрос — правда ли она чувствует боль так же, как я, и как вообще это работает."
    # DOCX 3.0: абзац 16647
    "Но я вовремя прикусил язык."
    # DOCX 3.0: абзац 16648
    "Что она, по-моему, должна сделать?"
    # DOCX 3.0: абзац 16649
    "Содрать пластырь или специально удариться коленом ради моего любопытства?"
    # DOCX 3.0: абзац 16650
    "И что бы это вообще доказало?"
    # DOCX 3.0: абзац 16651
    "Я опустил глаза на собственную перевязанную руку: Попола ведь не заставляла меня лишний раз крутить запястьем ради проверки, насколько мне больно."
    # DOCX 3.0: абзац 16652
    ns_semyon "Ты сама-то как себя чувствуешь?"
    # DOCX 3.0: абзац 16653
    "Такого вопроса она, похоже, не ждала."
    # DOCX 3.0: абзац 16654
    "Отпустив перила, она глянула вниз на колено."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16655
    ns_popola "Саднит, если сильно сгибать."
    # DOCX 3.0: абзац 16655
    ns_popola "А вообще…"
    # DOCX 3.0: абзац 16656
    "Она опустилась на скамейку у самой двери."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16657
    ns_popola "Устала, если честно."
    # DOCX 3.0: абзац 16658
    "Я поднялся на крыльцо."
    # DOCX 3.0: абзац 16659
    ns_semyon "После такого дня немудрено."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16660
    ns_popola "Да уж."
    # DOCX 3.0: абзац 16660
    ns_popola "Но в волейбол всё равно здорово поиграли."
    # DOCX 3.0: абзац 16661
    "Она улыбнулась и осторожно вытянула ногу."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16662
    ns_semyon "Завтра опять на площадку?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_thoughtful_thoughtful',):
        show ns_ed_popola pioneer_thoughtful_thoughtful as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16663
    "Попола задумалась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16664
    ns_popola "Утром посмотрю по состоянию."
    # DOCX 3.0: абзац 16664
    ns_popola "На сегодня точно хватит."
    # DOCX 3.0: абзац 16665
    ns_semyon "Ну, сегодняшние две партии у вас уже никто не отнимет."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16666
    ns_popola "Вот именно!"
    # DOCX 3.0: абзац 16667
    "Она тихо рассмеялась."
    # DOCX 3.0: абзац 16668
    "В памяти сразу всплыла дневная площадка: сетка, звонкий голос 6O, объявляющей счёт, и то, как Попола упёрлась доиграть последнюю партию до конца."
    # DOCX 3.0: абзац 16669
    "Тогда я тоже переживал из-за её содранного колена, и мне не требовалось никаких объяснений, чтобы потащить её в медпункт."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16670
    "Я поправил край бинта и опустил руку — расспрашивать её сейчас о том, как именно устроена её боль, расхотелось начисто."
    # DOCX 3.0: абзац 16671
    ns_semyon "Спасибо тебе за сегодняшний день."
    # DOCX 3.0: абзац 16672
    "Попола подняла на меня глаза."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16673
    ns_popola "И тебе, Семён."
    # DOCX 3.0: абзац 16674
    "Мы немного помолчали."
    # DOCX 3.0: абзац 16675
    "С крыльца хорошо был виден Девятка, спокойно ждавший у дорожки."
    # DOCX 3.0: абзац 16676
    "Попола тоже глянула туда, затем поднялась со скамейки и достала ключ от медпункта."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16677
    ns_popola "Ладно."
    # DOCX 3.0: абзац 16677
    ns_popola "Заберу сумку и тоже пойду спать."
    # DOCX 3.0: абзац 16678
    ns_semyon "Спокойной ночи."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16679
    ns_popola "Спокойной ночи."
    # DOCX 3.0: абзац 16679
    ns_popola "И береги руку."
    # DOCX 3.0: абзац 16680
    "Я приподнял перевязанное запястье."
    # DOCX 3.0: абзац 16681
    ns_semyon "Постараюсь."
    # DOCX служебная ремарка, абзац 16682: Спрайт: Попола улыбается и заходит в медпункт
    # DOCX 3.0: абзац 16683
    "Она открыла дверь и скрылась внутри."
    # DOCX 3.0: абзац 16684
    "Я ещё пару секунд постоял на крыльце, вдыхая ночной воздух, и спустился к Девятке."
    show ns_ed_popola pioneer_thoughtful_thoughtful as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16685
    ns_nines "Теперь домой?"
    # DOCX 3.0: абзац 16686
    ns_semyon "Да."
    # DOCX 3.0: абзац 16686
    ns_semyon "Пора на боковую."
    # DOCX 3.0: абзац 16687
    "Фонари ровно светили вдоль пустой дорожки, и впереди уже угадывалась знакомая крыша."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16688
    "Мы вернулись на освещённую аллею и пошли к своему домику: разговоров на сегодня точно хватило, оставалось только добраться до кровати."
    jump ns_ed_3_05693
    jump ns_ed_3_05692
