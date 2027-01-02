# -*- coding: utf-8 -*-
label ns_ed_3_02446:
    pass
    $ save_name = "D3-03F-2 — Приятный перерыв"
    $ ns_d1_scene_name = "D3-03F-2 — Приятный перерыв"
    $ ns_v611_scene = "D3-03F-2"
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
    $ ns_edition_flags['day3_white_tea'] = 1
    # DOCX служебная ремарка, абзац 12642: Вариант 2. Приятный перерыв
    # DOCX 3.0: абзац 12643
    "Я допил последний глоток чая и глянул на часы."
    # DOCX 3.0: абзац 12644
    ns_semyon "Ладно, не буду больше отрывать вас от дел."
    # DOCX 3.0: абзац 12644
    ns_semyon "Спасибо за чай."
    show ns_ed_cg ed3_d3cg_07_white_mug_plan as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12646
    ns_white "Не за что."
    # DOCX 3.0: абзац 12646
    ns_white "Мне самой пошло на пользу немного перевести дух."
    # DOCX 3.0: абзац 12648
    ns_semyon "Надеюсь, хотя бы ближайшие полчаса сюда никто не вломится со срочным вопросом."
    # DOCX 3.0: абзац 12649
    "Она усмехнулась."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12650
    ns_white "Посмотрим, повезёт ли."
    # DOCX 3.0: абзац 12651
    ns_semyon "Если что, смело говорите, что заняты."
    # DOCX 3.0: абзац 12652
    ns_white "А если вопрос действительно срочный?"
    # DOCX 3.0: абзац 12653
    ns_semyon "Тогда хотя бы успейте допить чай, пока не остыл."
    # DOCX 3.0: абзац 12654
    "Она тихо рассмеялась."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 12655
    "Встав из-за стола, я взял свою пустую кружку."
    # DOCX 3.0: абзац 12656
    ns_semyon "Поставить возле чайника?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12657
    ns_white "Да, спасибо."
    # DOCX 3.0: абзац 12658
    "Я отнёс кружку на столик и аккуратно задвинул стул."
    # DOCX 3.0: абзац 12659
    "Белая допила свой чай, но к бумагам возвращаться не спешила."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12660
    ns_white "Ты сейчас куда?"
    # DOCX 3.0: абзац 12661
    ns_semyon "Наверное, прогуляюсь к эстраде."
    # DOCX 3.0: абзац 12661
    ns_semyon "Гляну, как там дела перед вечером."
    # DOCX 3.0: абзац 12662
    "Она кивнула на схему поверх папки."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12663
    ns_white "По поводу столов я сама переговорю с 21O."
    # DOCX 3.0: абзац 12663
    ns_white "Тебе этим заниматься не нужно."
    # DOCX 3.0: абзац 12664
    ns_semyon "Прекрасно."
    # DOCX 3.0: абзац 12664
    ns_semyon "Значит, вечером я приду туда в статусе почётного зрителя."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12665
    ns_white "Именно так."
    # DOCX 3.0: абзац 12666
    ns_semyon "Даже если замечу криво стоящий стул?"
    # DOCX 3.0: абзац 12667
    ns_white "Попробуй сдержаться и пройти мимо."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12669
    ns_semyon "Тогда увидимся вечером."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12670
    ns_white "До встречи, Семён."
    # DOCX 3.0: абзац 12671
    "Я пошёл к двери, а у самого порога мельком оглянулся."
    # DOCX 3.0: абзац 12672
    "Белая отнесла свою кружку к чайнику и встала у открытого окна."
    # DOCX 3.0: абзац 12674
    "Похоже, перерыв у неё ещё продолжится."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 12675: Переход: домик Белой -> аллея — ext_house_of_sl_day
    # DOCX 3.0: абзац 12676
    "Тихо прикрыв дверь, я спустился с крыльца."
    # DOCX 3.0: абзац 12678
    "Да и травяной чай у Белой оказался на удивление вкусным."
    # DOCX служебная ремарка, абзац 12679: Пауза
    # DOCX служебная ремарка, абзац 12680: Локация: аллея к площади — ext_path_day
    # DOCX 3.0: абзац 12681
    "Жара уже начала спадать, и по лагерю можно было спокойно идти, не перебегая от тени к тени."
    # DOCX 3.0: абзац 12682
    "Я повернул к площади."
    # DOCX 3.0: абзац 12684
    "Вот бы ещё утром застать её такой."
    # DOCX 3.0: абзац 12684
    "Пока она не успела достать очередной лист с поручениями."
    jump ns_ed_3_03008
    jump ns_ed_3_02481
