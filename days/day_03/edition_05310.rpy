# -*- coding: utf-8 -*-
label ns_ed_3_05310:
    pass
    $ save_name = "D3-07C — Расстояние между нами"
    $ ns_d1_scene_name = "D3-07C — Расстояние между нами"
    $ ns_v611_scene = "D3-07C"
    # Музыкальный акцент: Тихий разговор с A2.
    play music "mods/Nier sovyonok/audio/ost/forget_me_not.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["forget_me_not"])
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
    # DOCX служебная ремарка, абзац 16281: Вариант: A2
    # DOCX служебная ремарка, абзац 16282: Фон: ext_house_of_mt_night — крыльцо домика Белой ночью
    # DOCX 3.0: абзац 16283
    "Я ещё немного постоял у перил, потом повернулся к Девятке."
    # DOCX 3.0: абзац 16284
    ns_semyon "Пошли домой."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16285
    ns_nines "Ага."
    # DOCX служебная ремарка, абзац 16286: Переход: dissolve / Фон: ext_path_night — освещённая развилка аллеи, поперёк дороги натянута верёвка с табличкой «Проход закрыт»
    # DOCX 3.0: абзац 16287
    "Мы спустились с крыльца и двинулись по основной аллее."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg08_camp_alley_closed_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 16289
    "У освещённой развилки дорогу теперь перегораживала натянутая верёвка — подход к участку, где мы вышли из города, наглухо закрыли."
    # DOCX 3.0: абзац 16290
    "Мы с Девяткой остановились с безопасной стороны."
    # DOCX служебная ремарка, абзац 16291: Спрайты: A2 и 2B (в стандартной пионерской форме, без повязок, закрепляют деревянную табличку)
    # DOCX 3.0: абзац 16292
    "У верёвки возились A2 и 2B: первая держала деревянную табличку, пока вторая подвязывала её покрепче."
    # DOCX 3.0: абзац 16293
    "На доске крупными буквами было выведено: «Проход закрыт»."
    # DOCX 3.0: абзац 16294
    "Утром так же перекрыли короткую тропинку за спортплощадкой, а теперь — часть основной аллеи."
    # DOCX 3.0: абзац 16295
    "Интересно, сколько ещё дорог придётся обмотать верёвками, прежде чем по лагерю снова можно будет ходить без оглядки?"
label ns_ed_3_05325:
    pass
    if not (ns_edition_flags.get('day3_a2_response', -1) == 0):
        jump ns_ed_3_05341
    # DOCX служебная ремарка, абзац 16296: IF днём Семён продолжил личные подколки после просьбы A2 остановиться
    # DOCX 3.0: абзац 16297
    "A2 обернулась на наши шаги, и её взгляд сразу зацепился за перевязанное запястье."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16298
    ns_a2 "Обработали?"
    # DOCX 3.0: абзац 16300
    ns_semyon "Да."
    # DOCX 3.0: абзац 16300
    ns_semyon "Попола перевязала."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16301
    ns_a2 "Хорошо."
    # DOCX 3.0: абзац 16302
    "Она снова повернулась к 2B, придерживая табличку."
    # DOCX 3.0: абзац 16304
    "Хотелось ещё раз поблагодарить её."
    # DOCX 3.0: абзац 16305
    "Но она уже отвернулась к табличке. Не сейчас."
    # DOCX 3.0: абзац 16306
    ns_semyon "Спокойной ночи."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16308
    ns_a2 "Спокойной."
    # DOCX 3.0: абзац 16310
    ns_semyon "Пошли."
    # DOCX 3.0: абзац 16311
    "Мы отошли от верёвки."
    jump ns_ed_3_05363
label ns_ed_3_05341:
    pass
    if not (not (ns_edition_flags.get('day3_a2_response', -1) == 0)):
        jump ns_ed_3_05363
    # DOCX служебная ремарка, абзац 16312: END
    # DOCX служебная ремарка, абзац 16313: IF днём Семён предложил A2 прогулку или сохранил с ней дружеское общение
    # DOCX 3.0: абзац 16314
    "Когда 2B затянула последний узел, A2 отпустила табличку и повернулась к нам."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16315
    ns_a2 "Ну что, живой?"
    # DOCX 3.0: абзац 16316
    "Я показал бинт на запястье."
    # DOCX 3.0: абзац 16317
    ns_semyon "Как видишь."
    # DOCX 3.0: абзац 16318
    "Она подошла ближе."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16319
    ns_a2 "Полегчало?"
    # DOCX 3.0: абзац 16320
    ns_semyon "С рукой — да."
    # DOCX 3.0: абзац 16320
    ns_semyon "С головой пока не очень."
    # DOCX 3.0: абзац 16321
    "Усмешка сошла с её лица."
    # DOCX 3.0: абзац 16323
    ns_semyon "Слушай, спасибо тебе ещё раз."
    # DOCX 3.0: абзац 16323
    ns_semyon "Там, под аркой, я толком и поблагодарить не успел."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16324
    ns_a2 "Брось, Семён."
    # DOCX 3.0: абзац 16325
    ns_semyon "Всё равно спасибо."
    # DOCX 3.0: абзац 16328
    ns_semyon "Не хочешь немного поговорить?"
    # DOCX 3.0: абзац 16329
    "A2 скосила глаза на 2B, проверявшую натяжение верёвки."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16330
    ns_a2 "Давай завтра."
    # DOCX 3.0: абзац 16330
    ns_a2 "На сегодня разговоров и так перебор."
    # DOCX 3.0: абзац 16332
    ns_semyon "Согласен."
    # DOCX 3.0: абзац 16332
    ns_semyon "Мне, пожалуй, и правда пора спать."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16333
    ns_a2 "Вот и иди отдыхай."
    # DOCX 3.0: абзац 16334
    "Она коротко коснулась моего плеча."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 16335
    ns_a2 "Спокойной ночи."
    # DOCX 3.0: абзац 16336
    ns_semyon "И тебе."
    # DOCX 3.0: абзац 16337
    "A2 вернулась к 2B, а я подошёл к ожидавшему меня Девятке."
label ns_ed_3_05363:
    pass
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 16338: END
    # DOCX 3.0: абзац 16339
    ns_nines "Домой?"
    # DOCX 3.0: абзац 16341
    ns_semyon "Да."
    # DOCX 3.0: абзац 16341
    ns_semyon "На сегодня приключений с головой."
    # DOCX 3.0: абзац 16342
    "Мы оставили развилку позади: до двенадцатого домика оставалась пара десятков метров, я никуда не торопился, и Девятка шагал рядом."
    jump ns_ed_3_05693
    jump ns_ed_3_05371
