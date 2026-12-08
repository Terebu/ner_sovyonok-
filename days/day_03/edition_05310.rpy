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
    "Я ещё немного постоял возле перил, после чего повернулся к Девятке."
    ns_semyon "Пойдём домой."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    "Мы спустились с крыльца и направились по основной аллее."
    "Ночь окончательно вступила в свои права."
    "За пределами освещённых участков дорожки деревья сливались в одну тёмную массу, а между их стволами лишь изредка виднелись окна жилых домиков."
    "Возле освещённой развилки я заметил натянутую поперёк дорожки верёвку."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg08_camp_alley_closed_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Подход к участку аллеи, где мы вернулись из города, теперь был перекрыт."
    "Мы с Девяткой остановились с безопасной стороны."
    "Возле верёвки стояли A2 и 2B."
    "Первая придерживала деревянную табличку, пока вторая закрепляла её."
    "На табличке крупными буквами было написано:"
    "«Проход закрыт»."
    "Я невольно замедлил шаг."
    "Ещё утром примерно такая же участь постигла короткую тропинку за спортивной площадкой."
    "Теперь закрыли и часть основной аллеи."
    "Интересно, сколько ещё дорожек придётся перекрыть, прежде чем мы сможем спокойно ходить по лагерю?"
label ns_ed_3_05325:
    pass
    if not (ns_edition_flags.get('day3_a2_response', -1) == 0):
        jump ns_ed_3_05341
    "A2 обернулась на звук наших шагов."
    "Её взгляд задержался на моём перевязанном запястье."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Обработали?"
    "Я приподнял руку."
    ns_semyon "Да."
    ns_semyon "Попола помогла."
    $ ns_reveal_name('a2')
    ns_a2 "Хорошо."
    "Она повернулась к 2B и продолжила придерживать табличку."
    "Я остался стоять."
    "Мне хотелось подойти к ней."
    "После того, что произошло в городе, наверняка нашлось бы о чём поговорить."
    "Можно было ещё раз поблагодарить её, спросить, как она сама добралась до лагеря, или просто постоять рядом."
    "Однако A2 разговора не продолжила."
    "Я вспомнил, как днём она попросила оставить её одну."
    "И как не сразу мне удалось понять, что никакого продолжения разговора она не хотела."
    "Навязываться сейчас было бы ещё глупее."
    ns_semyon "Спокойной ночи."
    "A2 немного повернула голову."
    $ ns_reveal_name('a2')
    ns_a2 "Спокойной."
    "Я не стал задерживаться и посмотрел на Девятку."
    ns_semyon "Пойдём."
    "Он поравнялся со мной, и мы направились по соседней дорожке."
    jump ns_ed_3_05363
label ns_ed_3_05341:
    pass
    if not (not (ns_edition_flags.get('day3_a2_response', -1) == 0)):
        jump ns_ed_3_05363
    "Когда 2B закончила закреплять табличку, A2 отпустила её и повернулась к нам."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Ну что, живой?"
    "Я показал перевязанное запястье."
    ns_semyon "Как видишь."
    "Она подошла ближе."
    $ ns_reveal_name('a2')
    ns_a2 "Уже лучше?"
    ns_semyon "С рукой — да."
    ns_semyon "С остальным пока не очень."
    "Девушка перестала улыбаться."
    "Я немного помедлил."
    ns_semyon "Кстати, спасибо тебе."
    ns_semyon "Там, под аркой, я не успел нормально поблагодарить."
    $ ns_reveal_name('a2')
    ns_a2 "Не за что, Семён."
    ns_semyon "Всё равно спасибо."
    "Она коротко кивнула."
    "Я посмотрел на неё."
    "Ещё днём мы сидели возле мастерской и ели кислые яблоки."
    "Кто бы мог тогда подумать, что к вечеру мне придётся пролезать под металлической оградой, которую она будет держать над моей головой?"
    ns_semyon "Хочешь немного поговорить?"
    "A2 оглянулась на 2B, которая проверяла крепление таблички."
    $ ns_reveal_name('a2')
    ns_a2 "Давай завтра."
    ns_a2 "Сегодня уже хватило разговоров."
    "Я поправил галстук."
    ns_semyon "Хорошо."
    ns_semyon "Мне, наверное, тоже стоит отдохнуть."
    $ ns_reveal_name('a2')
    ns_a2 "Вот и отдохни."
    "Она слегка коснулась моего плеча."
    $ ns_reveal_name('a2')
    ns_a2 "Спокойной ночи."
    ns_semyon "И тебе."
    "Девушка вернулась к 2B, а я подошёл к ожидавшему меня Девятке."
label ns_ed_3_05363:
    pass
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Домой?"
    "Я посмотрел на освещённую аллею, ведущую к нашему домику."
    ns_semyon "Да."
    ns_semyon "На сегодня точно хватит приключений."
    "Мы оставили развилку позади."
    "До домика оставалось пройти всего несколько десятков метров."
    "На этот раз я никуда не торопился, а Девятка не отходил от меня."
    jump ns_ed_3_05693
    jump ns_ed_3_05371
