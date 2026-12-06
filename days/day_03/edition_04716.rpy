# -*- coding: utf-8 -*-
label ns_ed_3_04716:
    pass
    $ save_name = "Слияние веток"
    $ ns_d1_scene_name = "Слияние веток"
    $ ns_v611_scene = "Слияние веток"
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
    "Я почувствовал, что левая рука начинает уставать."
    "Створка всё это время давила на ладонь, и удерживать её становилось заметно сложнее."
    ns_semyon "Девятка, мне бы скоро руку освободить."
    "Он посмотрел на створку."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Сейчас перехвачу."
    "Девятка приложил ладонь к металлической поверхности чуть выше моей руки и принял на себя её вес."
    $ ns_reveal_name('nines')
    ns_nines "Держу."
    ns_nines "Отпускай."
    "Только после этих слов я убрал левую ладонь и отступил от шкафа."
    "Несколько раз согнул пальцы."
    "Наконец-то."
    "2B повернулась к нам."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Дорога свободна."
    ns_twob "Семён, отойди к дальнему выступу стены."
    "Я направился к тому месту, которое мы несколько минут назад освободили от обломков."
    "Под ногами больше ничего не мешало."
label ns_ed_3_04731:
    pass
    if not (ns_edition_route not in (0, 1)):
        jump ns_ed_3_04736
    "Девушка, которая привела меня под арку, подошла к нам от внутренней стены."
    "2B указала на освобождённый проход."
    $ ns_reveal_name('twob')
    ns_twob "Подойдите к Семёну."
    ns_twob "Будете выходить вместе."
    "Она остановилась рядом со мной."
label ns_ed_3_04736:
    pass
    "Я посмотрел на Девятку."
    "Он продолжал удерживать створку одной рукой, а другой коснулся панели внутри шкафа."
    $ ns_reveal_name('nines')
    ns_nines "Готовы?"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    "Я повернулся к участку дороги за выступом стены."
    "Пока ничего не изменилось."
    ns_semyon "Готов."
    "Девятка нажал на небольшую светящуюся поверхность."
    play sound "sound/sfx/click_2.ogg" noloop volume 0.250000
    "Жёлтый огонёк погас."
    "На этот раз он больше не загорелся."
    "С улицы донеслись сразу несколько металлических голосов."
    ns_edition_voice_1 "Человек…"
    ns_edition_voice_1 "Человек…"
    "Они звучали почти одновременно, перебивая друг друга."
    "9S осторожно отпустил внутреннюю створку."
    "Та вернулась на место с коротким металлическим стуком."
    $ ns_reveal_name('nines')
    ns_nines "Всё!"
    ns_nines "Отходим!"
    show ns_d1_bg v611_ext_ns_d3_bg07_arch_cabinet_closed
    $ renpy.with_statement(Dissolve(.75), always=True)
    "Он закрыл наружную дверцу шкафа и поспешил к нам."
    "2B покинула край арки и направилась следом."
    "Я вздрогнул."
    "Тот самый звук, который услышал по дороге от эстрады."
    "Чем-то похожий на шум текущей воды."
    "Только теперь он доносился из глубины арки."
    "Передо мной начало меняться освещение."
    show ns_d1_bg v611_ext_ns_d3_bg07_arch_faint_light
    $ renpy.with_statement(Dissolve(.75), always=True)
    "На потрескавшемся асфальте появился участок мягкого жёлтого света."
    "Я поднял голову."
    show ns_ed_cg ed3_d3cg_13_return_opening as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "За дальним выступом бетонной стены вместо продолжения разрушенной улицы виднелись деревья."
    "Я даже подался вперёд, пытаясь лучше рассмотреть их."
    "Справа стояла сосна."
    "На её ствол падал свет лагерного фонаря, а возле корней начиналась знакомая асфальтовая дорожка."
    ns_semyon "Лагерь!"
    "9S остановился рядом со мной."
    $ ns_reveal_name('nines')
    ns_nines "Получилось!"
    "2B посмотрела на открывшийся участок."
    $ ns_reveal_name('twob')
    ns_twob "Семён, выходи первым."
    ns_twob "До ствола справа."
    ns_twob "Дальше не уходи, дождись остальных."
    "Я посмотрел на неё."
    ns_semyon "А вы?"
    $ ns_reveal_name('twob')
    ns_twob "Сразу за тобой."
    ns_twob "Все вместе возвращаемся."
    "Из глубины улицы снова донеслись металлические шаги."
    "Ждать дополнительных объяснений я не стал."
    "Я направился к просвету."
    "С каждым шагом разрушенные стены по обеим сторонам становились всё темнее."
    "Зато сосна впереди была видна всё отчётливее."
    "Я переступил границу освещённого участка."
    hide ns_ed_frame
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Под ногами оказался ровный асфальт."
    "Я сделал ещё несколько шагов и остановился возле сосны, на которую указала 2B."
    "Где-то среди деревьев стрекотали насекомые."
    "Пахло хвоей."
    "Я никогда не думал, что настолько обрадуюсь этим совершенно обыкновенным вещам."
    "Однако расслабляться было ещё рано."
    "Я повернулся обратно."
label ns_ed_3_04794:
    pass
    if not (ns_edition_route not in (0, 1)):
        jump ns_ed_3_04799
    "Следом за мной из просвета вышла моя спутница."
    "Я махнул ей левой рукой."
    ns_semyon "Сюда!"
    "Она подошла ко мне, освобождая место для остальных."
label ns_ed_3_04799:
    pass
    "Через несколько мгновений появился 9S."
    "Он переступил границу просвета и остановился на асфальте."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Семён!"
    ns_semyon "Здесь!"
    "Девятка подошёл ко мне."
    "Мы оба повернулись к просвету."
    "За ним ещё виднелась часть бетонной стены."
    "Оттуда вышла 2B."
    "Она сразу отошла от границы, приблизившись к нам."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Все здесь?"
    "Я посмотрел на Девятку."
label ns_ed_3_04811:
    pass
    if not (ns_edition_route not in (0, 1)):
        jump ns_ed_3_04814
    "Затем повернулся к своей спутнице, стоявшей возле сосны."
    "Она тоже успела пройти."
label ns_ed_3_04814:
    pass
    ns_semyon "Все."
    "2B посмотрела на просвет."
    "Жёлтый свет постепенно поблек, а видневшаяся за ним бетонная стена исчезла."
    "Через несколько секунд перед нами осталась обычная лагерная аллея."
    "Я невольно отступил к сосне."
    ns_semyon "Всё?"
    "9S некоторое время смотрел туда, откуда мы только что вышли."
    $ ns_reveal_name('nines')
    ns_nines "Похоже, да."
    "Я прислонился левым плечом к стволу."
    "Ноги вдруг стали такими тяжёлыми, словно всё это время я бегал по спортивной площадке без единой остановки."
    "Посмотрел на правое запястье."
label ns_ed_3_04827:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04830
    "Платок, которым Попола прикрыла царапину, всё ещё оставался на месте."
    "Я поправил ткань левой рукой."
    jump ns_ed_3_04833
label ns_ed_3_04830:
    pass
    if not (True):
        jump ns_ed_3_04833
    "На коже осталась подсохшая кровь, смешавшаяся с бетонной пылью."
    "Я осторожно согнул пальцы, стараясь не задевать царапину."
label ns_ed_3_04833:
    pass
    ns_semyon "Господи…"
    ns_semyon "Мы действительно вернулись."
    "9S подошёл ближе."
    $ ns_reveal_name('nines')
    ns_nines "Как ты?"
    ns_semyon "Пока даже не знаю."
    "Я посмотрел вдоль аллеи."
    "Вдалеке между деревьями виднелись освещённые окна жилых домиков."
    "Всё выглядело настолько привычно, что произошедшее несколько минут назад казалось совершенно невозможным."
    "Вот только царапина на запястье никуда не исчезла."
    "Да и одежда моих спутников по-прежнему не имела ничего общего с пионерской формой."
    "Я поднял голову."
    ns_semyon "Теперь-то вы мне объясните, что это было?"
    "2B посмотрела на остальных."
    $ ns_reveal_name('twob')
    ns_twob "Нужно поговорить с Белой."
    "Девятка согласился."
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Лучше сразу."
label ns_ed_3_04849:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04852
    "Белая отступила от сосны и посмотрела в сторону жилых домиков."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Пойдёмте ко мне."
    ns_white "Там спокойно поговорим."
    jump ns_ed_3_04855
label ns_ed_3_04852:
    pass
    if not (True):
        jump ns_ed_3_04855
    "2B указала на основную аллею."
    $ ns_reveal_name('twob')
    ns_twob "Пойдём к её домику."
    ns_twob "Отсюда недалеко."
label ns_ed_3_04855:
    pass
    "Я оттолкнулся левым плечом от ствола и встал прямо."
    ns_semyon "Хорошо."
    ns_semyon "Только давайте теперь никто не будет отставать."
    "9S посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Договорились."
    "Я сделал первый шаг по асфальту."
    "На этот раз никто не ушёл вперёд."
    "Мы вместе направились к домику Белой."
    jump ns_ed_3_04863
