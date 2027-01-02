# -*- coding: utf-8 -*-
label ns_ed_3_05564:
    pass
    $ save_name = "D3-07G — Это всё ещё была её песня"
    $ ns_d1_scene_name = "D3-07G — Это всё ещё была её песня"
    $ ns_v611_scene = "D3-07G"
    # Музыкальный акцент: Девола и её песня после событий: оставить паузу, не повторять выступление автоматически.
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
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16562: Вариант: Девола
    # DOCX служебная ремарка, абзац 16563: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью
    # DOCX 3.0: абзац 16564
    "Я убрал правую ладонь с перил и спустился по ступенькам."
    # DOCX 3.0: абзац 16565
    "Девятка прикрыл дверь и догнал меня уже на дорожке."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16566
    ns_nines "Домой?"
    # DOCX 3.0: абзац 16567
    ns_semyon "Да."
    # DOCX 3.0: абзац 16567
    ns_semyon "Только давай крюк через медпункт сделаем, хочу кое-кого увидеть."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16568
    ns_nines "Хорошо."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16569: Переход: dissolve / Фон: ext_aidpost_night — крыльцо медпункта ночью, горит фонарь / Спрайт: Девола (стандартная пионерская форма, сидит на скамейке с гитарным чехлом и сложенным листом бумаги)
    # DOCX 3.0: абзац 16570
    "У медпункта ещё горел свет."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16571
    "Подойдя ближе, я увидел Деволу: она сидела на скамейке у крыльца рядом с гитарным чехлом и как раз вытаскивала из внешнего кармана сложенный лист."
    # DOCX 3.0: абзац 16572
    ns_semyon "Девола?"
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16574
    ns_devola "Семён?"
    # DOCX 3.0: абзац 16574
    ns_devola "Уже от Белой идёте?"
    # DOCX 3.0: абзац 16575
    ns_semyon "Да."
    # DOCX 3.0: абзац 16577
    ns_semyon "Присесть можно?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16578
    ns_devola "Конечно."
    # DOCX 3.0: абзац 16579
    "Она сдвинула чехол ближе к ногам, освобождая место."
    # DOCX 3.0: абзац 16581
    ns_semyon "Подождёшь пару минут?"
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16582
    ns_nines "Ага, я у крыльца постою."
    # DOCX 3.0: абзац 16583
    "Он отошёл к ступенькам, а я опустился рядом с Деволой."
    # DOCX 3.0: абзац 16584
    "Она развернула лист, и в жёлтом свете фонаря сразу бросилось в глаза знакомое заглавие — «У реки»."
    # DOCX 3.0: абзац 16585
    "У места, где раньше вступала Попола, всё так же стояла нарисованная карандашом стрелка."
    # DOCX 3.0: абзац 16587
    ns_semyon "Всё ещё правишь?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16588
    ns_devola "Хотела пометить, что вечером легло лучше всего, пока свежо в голове."
    # DOCX 3.0: абзац 16589
    "Она достала из кармана чехла карандаш."
    # DOCX 3.0: абзац 16591
    "Вспомнился дневной смех из-за злосчастного весла."
    # DOCX 3.0: абзац 16593
    ns_semyon "Девола, можно тебя кое о чём спросить?"
    # DOCX 3.0: абзац 16594
    "Она отложила карандаш."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16595
    ns_devola "Валяй."
    # DOCX 3.0: абзац 16597
    ns_semyon "Вот всё это… Как мы днём сидели здесь, болтали, смеялись."
    # DOCX 3.0: абзац 16597
    ns_semyon "Что из этого было настоящим?"
    # DOCX 3.0: абзац 16598
    "Девола ответила не сразу."
    # DOCX 3.0: абзац 16599
    "Она разгладила лист и коснулась стрелки."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16600
    ns_devola "Помнишь, я никак не могла сама вступить после первых двух строчек?"
    # DOCX 3.0: абзац 16601
    ns_semyon "Помню."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16602
    ns_devola "Так вот, я правда боялась, что вечером опять запнусь на этом месте."
    # DOCX 3.0: абзац 16602
    ns_devola "И правда обрадовалась, когда прошла его чисто."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16604
    ns_devola "А ещё мне было по-настоящему приятно, что ты пришёл послушать."
    # DOCX 3.0: абзац 16605
    "На бумаге остались все зачёркивания и подчёркнутое «весной»."
    # DOCX 3.0: абзац 16606
    ns_semyon "Понял…"
    # DOCX 3.0: абзац 16607
    "Девола не стала допытываться, хватило ли мне этого ответа."
    # DOCX 3.0: абзац 16608
    "Она снова взяла карандаш и аккуратно дописала короткую пометку у последней строки."
    # DOCX 3.0: абзац 16610
    "Странно, но даже обычное шуршание грифеля по бумаге сейчас удивительно успокаивало."
    # DOCX 3.0: абзац 16611
    "Можно было бы выкатить ещё десяток вопросов — давно ли она играет, где написала эту песню и зачем вообще взялась за гитару, но превращать эту минуту в новый допрос не хотелось совершенно."
    # DOCX 3.0: абзац 16612
    "Девола закончила, сложила лист по прежнему сгибу и убрала обратно во внешний карман чехла."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16613
    ns_devola "Ладно."
    # DOCX 3.0: абзац 16613
    ns_devola "Остальное завтра."
    # DOCX 3.0: абзац 16615
    ns_semyon "Мне тоже пора."
    # DOCX 3.0: абзац 16616
    "Я встал, придерживая перевязанное запястье."
    # DOCX 3.0: абзац 16617
    ns_semyon "Спокойной ночи, Девола."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 16618
    ns_devola "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16619
    "Она потянулась за ремнём чехла."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16620
    "Я подошёл к Девятке."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16621
    ns_nines "Идём?"
    # DOCX 3.0: абзац 16622
    ns_semyon "Да."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16623
    "Мы вернулись на главную аллею."
    # DOCX 3.0: абзац 16623
    "Я всё ещё не знал, как принять услышанное, но песня Деволы оставалась живой и настоящей."
    jump ns_ed_3_05693
    jump ns_ed_3_05630
