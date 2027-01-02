# -*- coding: utf-8 -*-
label ns_ed_3_04682:
    pass
    $ save_name = "Вариант 1 — Дать Девятке одну попытку"
    $ ns_d1_scene_name = "Вариант 1 — Дать Девятке одну попытку"
    $ ns_v611_scene = "Вариант 1 — Дать Девятке одну попытку"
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
    $ ns_edition_flags['day3_save_record'] = 0
    # DOCX служебная ремарка, абзац 15536: Фон: полутёмное пространство под бетонной аркой разрушенного здания, открытый металлический шкаф / SFX: приглушённые металлические шаги снаружи, слабое гудение панели
    # DOCX служебная ремарка, абзац 15537: CHOICE / OPTION «Дать Девятке одну попытку» / OPTION «Не задерживаться, закрыть сейчас» / END
    # DOCX служебная ремарка, абзац 15538: Вариант 1. Дать Девятке одну попытку
    # DOCX 3.0: абзац 15540
    "Если сейчас развернусь и уйду, так и не узнав, какого чёрта оно там делает, потом сам себя съем."
    # DOCX 3.0: абзац 15541
    ns_semyon "Пробуй."
    # DOCX 3.0: абзац 15541
    ns_semyon "Только один раз."
    # DOCX 3.0: абзац 15542
    "Девятка поднёс прибор к экрану."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 15543
    ns_nines "Сейчас…"
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15545
    "На маленьком дисплее побежали строчки, Девятка нажал боковую кнопку, и снизу появилась тонкая полоска загрузки."
    # DOCX 3.0: абзац 15546
    "Я скосил глаза на вход под арку."
    # DOCX 3.0: абзац 15547
    "2B замерла у бетонного края, вслушиваясь в улицу — пока там стояла тишина."
    # DOCX 3.0: абзац 15548
    "Я снова перевёл взгляд на прибор: полоска доползла примерно до середины."
    # DOCX 3.0: абзац 15549
    "Вспомнилось, как дома я сидел перед монитором, дожидаясь, пока докачается тяжёлый файл, и бесился, когда проценты зависали на самом конце."
    # DOCX 3.0: абзац 15550
    "Правда, за стенкой моей квартиры тогда не шастали говорящие железки."
    # DOCX служебная ремарка, абзац 15551: SFX: тяжёлый металлический шаг снаружи
    # DOCX 3.0: абзац 15552
    "С улицы долетел глухой удар металла об асфальт."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    # DOCX 3.0: абзац 15554
    "Машина" "Человек…"
    # DOCX 3.0: абзац 15555
    "От этого голоса я ещё сильнее навалился ладонью на створку."
    # DOCX 3.0: абзац 15556
    ns_semyon "Девятка, долго ещё?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15557
    ns_nines "Почти готово."
    # DOCX 3.0: абзац 15558
    "Я глянул на экран: до края оставалась самая малость."
    # DOCX 3.0: абзац 15561
    "Полоска наконец упёрлась в правый край."
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 15562: SFX: короткий чистый звуковой сигнал прибора
    # DOCX 3.0: абзац 15563
    ns_nines "Есть!"
    # DOCX 3.0: абзац 15563
    ns_nines "Сохранил!"
    # DOCX служебная ремарка, абзац 15564: SET v5_record = "saved"
    # DOCX 3.0: абзац 15566
    "Девятка мгновенно закрыл файл и спрятал прибор обратно во внутренний карман чёрной куртки."
    # DOCX 3.0: абзац 15567
    ns_semyon "Потом разберём?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15568
    ns_nines "Да."
    # DOCX 3.0: абзац 15568
    ns_nines "Сейчас не до этого."
    # DOCX 3.0: абзац 15569
    "2B обернулась к нам."
    show ns_ed_nines automata_idle_worried as ns_d1_nines at ns_middle(0.28)
    show ns_ed_twob automata_idle_strict as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15570
    ns_twob "Закончили?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15571
    ns_nines "Да."
    # DOCX 3.0: абзац 15571
    ns_nines "Отключаю."
    jump ns_ed_3_04716
    jump ns_ed_3_04704
