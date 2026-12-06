# -*- coding: utf-8 -*-
label ns_ed_1_03196:
    pass
    $ save_name = "Сцена 3. На двоих"
    $ ns_d1_scene_name = "Сцена 3. На двоих"
    $ ns_v611_scene = "Сцена 3. На двоих"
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
    "Первые несколько аккордов Девола сыграла довольно тихо."
    "Попола внимательно слушала, слегка покачивая ногой в такт мелодии."
    "Когда вступление закончилось, она начала петь."
    "Я невольно перестал рассматривать окружающие деревья и повернулся к ней."
    "Голос у Пополы оказался мягким и удивительно приятным."
    "Девола продолжала играть, время от времени поглядывая на сестру."
    "Ближе к середине песни она тоже начала подпевать."
    "Голос Деволы звучал немного иначе, но вместе они прекрасно дополняли друг друга."
    "Я поудобнее устроился на скамейке и прикрыл глаза."
    "А ведь неплохо."
    "Очень даже неплохо."
    "В прежних сменах я несколько раз заходил к Мику в музыкальный клуб."
    "Однако там обычно всё заканчивалось тем, что она рассказывала мне о музыкальных инструментах значительно дольше, чем на них играла."
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_duet.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    "Здесь же можно было просто сидеть и слушать."
    "Когда песня подошла к концу, Девола постепенно замедлила игру."
    "Я открыл глаза."
    "Попола закончила последнюю строчку, а её сестра провела пальцами по струнам, позволив последнему аккорду затихнуть."
    "Несколько секунд мы сидели в тишине, после чего я тихонько похлопал."
    "Девола посмотрела на меня."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Ну что, свидетель?"
    ns_devola "Каковы результаты экспертизы?"
    ns_semyon "По-моему, вы обе прекрасно поёте."
    "Девола повернулась к сестре."
    $ ns_reveal_name('devola')
    ns_devola "Вот видишь?"
    ns_devola "А ты ещё сомневалась."
    "Попола поправила прядь волос."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Вообще-то я сомневалась в том, что мы успеем сегодня закончить песню."
    ns_semyon "А часто вы вот так по вечерам собираетесь?"
    $ ns_reveal_name('popola')
    ns_popola "Когда есть свободное время."
    ns_popola "Иногда здесь, иногда возле домика."
    "Девола посмотрела на пустую сцену."
    $ ns_reveal_name('devola')
    ns_devola "Здесь удобнее."
    ns_devola "Можно играть сколько угодно, пока никто не пришёл репетировать."
    ns_semyon "А перед остальными выступаете?"
    "Девола немного задумалась."
    $ ns_reveal_name('devola')
    ns_devola "Иногда."
    ns_devola "Если попросят."
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Хотя в последнее время мы чаще играем для себя."
    ns_semyon "Почему?"
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Попола перевела взгляд на гитару."
    $ ns_reveal_name('popola')
    ns_popola "Наверное, потому, что так можно играть то, что хочется."
    ns_popola "Не нужно подбирать песни для кого-то другого."
    "Девола кивнула."
    $ ns_reveal_name('devola')
    ns_devola "И никто не просит повторить одну и ту же песню пять раз подряд."
    ns_semyon "Пять раз?"
    $ ns_reveal_name('devola')
    ns_devola "Поверь, после третьего даже любимая песня начинает немного надоедать."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я рассмеялся."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_1_03239:
    pass
    if not (ns_edition_flags.get('day1_linen_help', -1) == 0):
        jump ns_ed_1_03244
    "Попола посмотрела на меня и улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Кстати, твой способ учёта сегодня пригодился."
    ns_popola "Мы после обеда закончили с остальными запасами гораздо быстрее."
    ns_semyon "Значит, медицинская реформа прошла успешно?"
    $ ns_reveal_name('devola')
    ns_devola "Пока да."
    ns_devola "Но окончательные результаты объявим после следующей поставки полотенец."
    jump ns_ed_1_03252
label ns_ed_1_03244:
    pass
    if not (ns_edition_flags.get('day1_linen_help', -1) == 1):
        jump ns_ed_1_03252
    "Девола посмотрела на меня и слегка прищурилась."
    $ ns_reveal_name('devola')
    ns_devola "Кстати, богиня хозяйственных принадлежностей передаёт тебе благодарность за сегодняшнюю помощь."
    "Я вспомнил Деволу с простынёй на плече."
    ns_semyon "Надеюсь, богиня больше не испытывает недостатка в свободном месте."
    $ ns_reveal_name('devola')
    ns_devola "Пока нет."
    ns_devola "Попола запретила мне открывать ещё один шкаф."
    "Попола рассмеялась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Потому что мы уже закончили с бельём."
label ns_ed_1_03252:
    pass
    "Девола перебрала несколько струн, после чего посмотрела на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Ну что, ещё одну?"
    "Попола оглядела пустые скамейки перед сценой."
    $ ns_reveal_name('popola')
    ns_popola "Подожди."
    ns_popola "Я хочу кое-что проверить."
    "Она повернулась ко мне."
    $ ns_reveal_name('popola')
    ns_popola "Семён, можешь пересесть немного дальше?"
    ns_popola "Мне интересно, хорошо ли отсюда слышно голос, когда Девола играет громче."
    "Я посмотрел на противоположный ряд скамеек."
    ns_semyon "Без проблем."
    "Поднявшись, я прошёл несколько метров и устроился напротив сестёр."
    ns_semyon "Отсюда нормально?"
    "Попола кивнула."
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Девола, начни с припева."
    "Девола поправила гитару и заиграла."
    "На этот раз она действительно играла немного громче."
    "Попола запела, однако теперь отдельные слова временами терялись за звуком струн."
    "Дождавшись, пока они закончат небольшой отрывок, я поднял руку."
    ns_semyon "Пополу слышно, но некоторые слова не разобрать."
    "Девола посмотрела на гитару."
    $ ns_reveal_name('devola')
    ns_devola "Значит, слишком сильно бью по струнам?"
    $ ns_reveal_name('popola')
    ns_popola "Попробуй немного тише."
    "Девола повторила тот же отрывок, уже не так сильно задевая струны."
    "Попола снова запела."
    "На этот раз её голос звучал гораздо отчётливее."
    ns_semyon "Вот теперь хорошо."
    "Попола удовлетворённо кивнула."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо."
    ns_popola "Именно это я и хотела проверить."
    $ ns_reveal_name('devola')
    ns_devola "Ну всё."
    ns_devola "Утром помогал в медпункте, вечером работаешь звукорежиссёром."
    ns_semyon "Надеюсь, хотя бы за одну из должностей предусмотрена зарплата."
    $ ns_reveal_name('devola')
    ns_devola "Конечно."
    ns_devola "Можешь заказать следующую песню."
    "Я задумался."
    "Вот только вряд ли они знали хотя бы половину композиций, которые я мог назвать."
    ns_semyon "Тогда сыграйте что-нибудь, что вам самим нравится."
    "Девола посмотрела на Пополу."
    $ ns_reveal_name('devola')
    ns_devola "Твою любимую?"
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Давай."
    "Я вернулся на прежнее место, пока Девола подбирала первые аккорды."
    "На этот раз мелодия оказалась значительно спокойнее."
    "Попола начала тихо подпевать почти с самого вступления."
    "Я посмотрел на сестёр."
    "Временами они переглядывались, и Девола немного меняла темп, подстраиваясь под голос Пополы."
    "Судя по всему, им не требовалось даже разговаривать, чтобы понимать друг друга во время игры."
    "Я снова откинулся на спинку скамейки и принялся слушать."
    jump ns_ed_1_03296
