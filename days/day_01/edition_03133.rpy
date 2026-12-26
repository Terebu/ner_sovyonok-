# -*- coding: utf-8 -*-
label ns_ed_1_03133:
    pass
    $ save_name = "Сцена 2. Знакомая мелодия"
    $ ns_d1_scene_name = "Сцена 2. Знакомая мелодия"
    $ ns_v611_scene = "Сцена 2. Знакомая мелодия"
    # Музыкальный акцент: Перед живым исполнением убрать фоновую музыку; ASNAM начинает по прежней реплике.
    stop music fadeout 2.0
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
    $ ns_background('ext_square_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    # DOCX служебная ремарка, абзац 4638: Фон: ext_square_night — центральная площадь в сумерках, у памятника Генде (стандартный фон БЛ)
    # DOCX 3.0: абзац 4639
    "Солнце уже совсем скрылось за крышами, небо над соснами темнело, но уличные фонари ещё не включили."
    # DOCX 3.0: абзац 4640
    "По обочинам дорожек в высокой траве всё смелее трещали сверчки, постепенно забирая себе вечернюю тишину после шумного и жаркого дня."
    # DOCX 3.0: абзац 4641
    "Ветер приятно холодил лицо, и я впервые за весь день по-настоящему почувствовал, что дневная духота наконец отступила."
    # DOCX 3.0: абзац 4642
    "Я глубоко вдохнул прохладный воздух."
    # DOCX 3.0: абзац 4643
    "Вот теперь хорошо."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 4644
    "Я уже собирался обойти памятник Генде и свернуть к жилым домикам, но далеко уйти не успел."
    # DOCX 3.0: абзац 4645
    "Со стороны эстрады донёсся чистый звук акустической гитары."
    # DOCX служебная ремарка, абзац 4646: Звук: негромкий перебор струн акустической гитары
    # DOCX 3.0: абзац 4647
    "Сначала пара отдельных нот, короткая пауза — и снова ровный перебор."
    # DOCX 3.0: абзац 4648
    "Я сбавил шаг и прислушался."
    # DOCX 3.0: абзац 4649
    "Кто-то пробежался пальцами по струнам, проверил звучание и заиграл уже увереннее."
    # DOCX 3.0: абзац 4650
    "Постойте-ка."
    # DOCX 3.0: абзац 4651
    "Сразу вспомнился утренний разговор в медпункте: Девола ведь прямо звала меня заглянуть вечером к эстраде, если услышу гитару."
    # DOCX 3.0: абзац 4652
    "Выходит, не из вежливости бросила фразу на прощание, а действительно устроила репетицию."
    # DOCX 3.0: абзац 4653
    "Да и слушать живую музыку на свежем воздухе всяко приятнее, чем бесцельно наматывать круги по площади."
    # DOCX 3.0: абзац 4654
    "Я свернул в сторону эстрады."
    # DOCX служебная ремарка, абзац 4655: Фон: ext_stage_big_night — лагерная эстрада в сумерках (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4656: Музыка: тихая живая гитара и негромкое пение
    # DOCX 3.0: абзац 4657
    "Подойдя ближе, я увидел обеих сестёр."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    hide ns_ed_frame
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    # DOCX служебная ремарка, абзац 4658: Спрайт: Девола и Попола — в пионерской форме (без повязок и визоров), сидят на скамейке у сцены; у Деволы на коленях акустическая гитара
    # DOCX 3.0: абзац 4659
    "На первой скамейке у сцены сидела Девола с гитарой на коленях, а рядом устроилась Попола — она тихонько напевала мелодию, поглядывая на пальцы сестры."
    # DOCX 3.0: абзац 4660
    "Я остановился у заднего ряда скамеек, чтобы не сбивать их посреди фразы."
    # DOCX 3.0: абзац 4661
    "Девола доиграла перебор, темп замедлился, и последний аккорд растаял в вечернем воздухе."
    # DOCX 3.0: абзац 4662
    "Только тогда я шагнул вперёд."
    # DOCX 3.0: абзац 4663
    "Девола заметила меня первой."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4664
    ns_devola "О!"
    # DOCX 3.0: абзац 4664
    ns_devola "А вот и наш первый зритель!"
    # DOCX 3.0: абзац 4665
    "Попола обернулась и мягко улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4666
    ns_popola "Добрый вечер, Семён."
    # DOCX 3.0: абзац 4667
    ns_semyon "Добрый."
    # DOCX 3.0: абзац 4667
    ns_semyon "Услышал гитару и вспомнил про приглашение."
    # DOCX 3.0: абзац 4668
    "Девола подвинулась на скамейке, освобождая край."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4669
    ns_devola "Раз дошёл — садись."
    # DOCX 3.0: абзац 4669
    ns_devola "Только сразу предупреждаю: деньги за билеты не возвращаем."
    # DOCX 3.0: абзац 4670
    ns_semyon "А если я прошёл зайцем?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4671
    ns_devola "Тем более возвращать нечего!"
    # DOCX 3.0: абзац 4672
    ns_semyon "Строгая у вас касса."
    # DOCX 3.0: абзац 4673
    ns_devola "А как иначе?"
    # DOCX 3.0: абзац 4673
    ns_devola "Культурное мероприятие, не шутки."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4674
    "Попола тихо усмехнулась, глядя на сестру."
    # DOCX 3.0: абзац 4675
    "Я сел с краю, оставив достаточно места, чтобы не задевать гриф гитары."
    # DOCX 3.0: абзац 4676
    "Доски под моим весом тихо скрипнули."
    # DOCX 3.0: абзац 4677
    "От эстрады площадь в сумерках казалась вдвое просторнее, чем днём."
    # DOCX 3.0: абзац 4678
    "Никакой беготни, свистков, вечной спешки и очередей в столовую — только тихий силуэт памятника вдалеке, тёмные верхушки сосен и лёгкий вечерний ветер, который доносил запах хвои."
    # DOCX 3.0: абзац 4679
    "Впрочем, долго разглядывать пейзаж я не стал — внимание быстро вернулось к сёстрам."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4680
    "Попола повернулась к сестре."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4681
    ns_popola "Только подстрой сначала третью струну, ладно?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4682
    ns_devola "Опять уплыла?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4683
    ns_popola "Низит немного."
    play sound "sound/sfx/guitar/e.ogg" noloop volume 0.18325676
    # DOCX 3.0: абзац 4684
    "Девола дёрнула третью струну, склонила голову к самому грифу и прислушалась."
    # DOCX 3.0: абзац 4685
    "Потом аккуратно подкрутила колок, дёрнула снова и прогнала короткую связку нот, чтобы проверить, как струна ложится в аккорд."
    # DOCX 3.0: абзац 4686
    "Попола внимательно вслушалась, склонив голову."
    # DOCX 3.0: абзац 4687
    ns_devola "Ну как?"
    $ ns_reveal_name('devola')
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4688
    ns_popola "Вот теперь чисто."
    # DOCX 3.0: абзац 4689
    "Девола довольно кивнула и прошлась пальцами по всем струнам сразу."
    # DOCX 3.0: абзац 4690
    ns_semyon "Давно играешь?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4691
    ns_devola "Достаточно давно, чтобы уже не помнить, когда взяла гитару в первый раз."
    # DOCX 3.0: абзац 4692
    ns_semyon "Самоучка?"
    # DOCX 3.0: абзац 4693
    "Она с улыбкой кивнула на сестру."
    # DOCX 3.0: абзац 4694
    ns_devola "Почти."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4694
    ns_devola "Зато если я хоть где-то сфальшивлю, рядом всегда сидит личный музыкальный критик."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4695
    ns_popola "Кто-то же должен тормозить тебя, когда ты начинаешь гнать темп."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4696
    ns_devola "Это называется авторская подача!"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4697
    ns_popola "Особенно когда я за этой «подачей» слова проговаривать не успеваю."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4698
    "Девола рассмеялась."
    # DOCX 3.0: абзац 4699
    ns_devola "Ну не могу же я играть как метроном каждый вечер."
    # DOCX 3.0: абзац 4700
    ns_popola "Можешь."
    # DOCX 3.0: абзац 4700
    ns_popola "Просто любишь хулиганить."
    # DOCX 3.0: абзац 4701
    "Похоже, музыкальная критика здесь работает на общественных началах, зато бесперебойно."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4702
    "Я повернулся к Пополе."
    # DOCX 3.0: абзац 4703
    ns_semyon "А ты сама на чём-нибудь играешь?"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_reserved_embarrassed',):
        show ns_ed_popola pioneer_reserved_embarrassed as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4704
    "Она немного смутилась."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4705
    ns_popola "Немного умею на гитаре, но Девола справляется куда лучше."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4706
    ns_devola "Зато поёт она в сто раз лучше меня."
    # DOCX 3.0: абзац 4707
    "Попола открыла рот, явно собираясь возразить, но Девола тут же вскинула ладонь:"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4708
    ns_devola "Даже не начинай."
    # DOCX 3.0: абзац 4708
    ns_devola "Сегодня у нас есть независимый свидетель."
    # DOCX 3.0: абзац 4709
    "Я развёл руками."
    # DOCX 3.0: абзац 4710
    ns_semyon "У свидетеля пока маловато улик."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4711
    "Девола довольно улыбнулась и поправила гитару."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4712
    ns_devola "Сейчас исправим."
    $ ns_reveal_name('devola')
    $ ns_reveal_name('popola')
    $ ns_reveal_name('devola')
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4713
    "Я откинулся на спинку скамейки."
    # DOCX 3.0: абзац 4714
    "Похоже, вечер и правда задался."
    jump ns_ed_1_03196
