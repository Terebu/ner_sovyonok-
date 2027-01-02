# -*- coding: utf-8 -*-
label ns_ed_3_02694:
    pass
    $ save_name = "D3-03G-2 — До вечернего выступления"
    $ ns_d1_scene_name = "D3-03G-2 — До вечернего выступления"
    $ ns_v611_scene = "D3-03G-2"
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
    $ ns_edition_flags['day3_devola_listen'] = 1
    # DOCX служебная ремарка, абзац 12948: Вариант 2. До вечернего выступления
    # DOCX 3.0: абзац 12949
    "Я поднялся со скамейки и размял плечи."
    # DOCX 3.0: абзац 12950
    ns_semyon "Ладно, не буду больше отвлекать."
    # DOCX 3.0: абзац 12950
    ns_semyon "Удачи с прогоном."
    # DOCX 3.0: абзац 12951
    "Девола подняла голову."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 12952
    ns_devola "Уже убегаешь?"
    # DOCX 3.0: абзац 12953
    ns_semyon "Ага."
    # DOCX 3.0: абзац 12953
    ns_semyon "Прогуляюсь ещё по лагерю до ужина."
    # DOCX 3.0: абзац 12953
    ns_semyon "А вечером приду слушать, что получилось."
    show ns_ed_cg ed3_d3cg_08_devola_rehearsal as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 12955
    ns_devola "Хорошо."
    # DOCX 3.0: абзац 12955
    ns_devola "Спасибо, что выручил с тем переходом, где Попола обычно вступала."
    # DOCX 3.0: абзац 12956
    ns_semyon "Всегда рад."
    # DOCX 3.0: абзац 12956
    ns_semyon "Хотя музыкальный критик из меня, конечно, специфический."
    # DOCX 3.0: абзац 12957
    "Девола скосила глаза на дважды подчёркнутое слово в тексте."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 12958
    ns_devola "Это я уже оценила."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 12960
    "Она удобно переложила лист с карандашом поверх чехла, чтобы текст оставался прямо перед глазами, не снимая гитару с колен."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 12961
    ns_devola "Ладно, прогоню ещё пару раз и спрячу инструмент в медпункт до вечера."
    # DOCX 3.0: абзац 12962
    ns_semyon "Увидимся на эстраде."
    # DOCX 3.0: абзац 12963
    ns_devola "До вечера!"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 12964
    "Я спустился с крыльца и пошёл по дорожке."
    # DOCX 3.0: абзац 12965
    "Не успел я отойти и на десяток шагов, как за спиной снова тронули струны."
    # DOCX 3.0: абзац 12966
    "Я мельком оглянулся: Девола уже вернулась к началу песни, сосредоточенно переводя взгляд с листка на гриф."
    # DOCX 3.0: абзац 12968
    "Прозвучало знакомое вступление, а за ним ровно и чисто вступил её голос."
    # DOCX 3.0: абзац 12971
    "С каждым шагом перебор гитары становился тише, пока окончательно не растворился в шелесте листвы и голосах пионеров на аллее."
    hide ns_ed_frame
    $ ns_background('ext_ns_camp_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    stop music fadeout 2
    # DOCX служебная ремарка, абзац 12972: Пауза
    # DOCX 3.0: абзац 12974
    "Теперь интересно, как она выйдет с этим на сцену."
    # DOCX 3.0: абзац 12975
    "По крайней мере, сегодня одна."
    # DOCX 3.0: абзац 12975
    "Пополе подстраховать её неоткуда."
    # DOCX 3.0: абзац 12977
    "А если на слове «весна» она вспомнит про весло?"
    # DOCX 3.0: абзац 12978
    "Блин."
    # DOCX 3.0: абзац 12978
    "Теперь и мне придётся не смотреть на неё в этот момент."
    jump ns_ed_3_03008
    jump ns_ed_3_02723
