# -*- coding: utf-8 -*-
label ns_ed_1_01126:
    pass
    $ save_name = "Сцена 3. Планы на утро"
    $ ns_d1_scene_name = "Сцена 3. Планы на утро"
    $ ns_v611_scene = "Сцена 3. Планы на утро"
    # Музыкальный акцент: Лёгкое обсуждение утренних планов.
    play music "mods/Nier sovyonok/audio/ost/frolic.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["frolic"])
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
    # Ремарка сценария: Объединение веток.
    "Я допивал чай, когда Попола взглянула на часы."
    "Она поставила стакан на стол и повернулась к сестре."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола, нам пора."
    ns_popola "Хотелось бы закончить со шкафами до того, как кто-нибудь придёт."
    "Девола отодвинула стул и подняла поднос."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Ладно, пошли."
    "Попола собрала свою посуду и повернулась к нам."
    $ ns_reveal_name('popola')
    ns_popola "Всем хорошего дня."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "И вам!"
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Осваивайся, новенький."
    ns_semyon "Постараюсь."
    "Обе сестры подняли подносы и направились к месту, где оставляли посуду."
    hide ns_d1_popola
    hide ns_d1_devola
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил их взглядом."
    "Сначала они поставили подносы, затем вместе направились к выходу."
    "Даже уходили они практически одновременно."
    "Я повернулся к оставшимся за столом соседям."
    ns_semyon "Они всегда вместе?"
    "6O посмотрела на закрывшуюся за сёстрами дверь."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Почти всегда."
    ns_sixo "Очень редко можно встретить одну без другой."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну, они же сёстры."
    $ ns_reveal_name('sixo')
    ns_sixo "Да не все сёстры настолько дружные!"
    $ ns_reveal_name('nines')
    ns_nines "Тоже верно."
    "Я отпил ещё немного чая."
    "Теперь, когда сёстры ушли, за столом стало немного свободнее."
    "Хотя шум столовой никуда не исчез: по-прежнему звенела посуда, кто-то переговаривался через проход, а возле раздачи уже выстроилась небольшая очередь."
    "6O закончила свой завтрак и принялась собирать посуду."
    $ ns_reveal_name('sixo')
    ns_sixo "Я, наверное, вернусь к цветам."
    ns_sixo "Пока солнце не слишком сильно греет, нужно ещё немного поработать."
    ns_semyon "Решила не оставлять своих подопечных надолго?"
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O улыбнулась."
    ns_sixo "Ну, им тоже нужно внимание."
    ns_sixo "Особенно пока они ещё не распустились."
    "Она посмотрела на меня."
    ns_sixo "А то потом придёшь, а там уже всё цветёт!"
    ns_semyon "Звучит как вполне уважительная причина."
    ns_sixo "Вот именно!"
    "Она аккуратно сложила посуду на поднос."
    "9S тем временем отодвинул свою тарелку."
    $ ns_reveal_name('nines')
    ns_nines "А мне надо в домик за приёмником."
    ns_nines "Потом в клуб."
    ns_semyon "Всё ещё надеешься его починить?"
    ns_nines "Конечно."
    ns_nines "Там, скорее всего, просто контакт надо перепаять."
    ns_nines "В клубе будет удобнее."
    ns_semyon "Удачи с ним."
    ns_nines "Спасибо!"
    "Он повернулся ко мне."
    $ ns_reveal_name('nines')
    ns_nines "Семён, ты что делать собираешься?"
    "Я посмотрел в окно."
    "За столовой виднелась знакомая дорожка, уходившая между деревьями к жилому сектору."
    "В прошлых сменах к этому времени Ольга Дмитриевна уже наверняка нашла бы мне какое-нибудь поручение."
    "Причём необязательно одно."
    "Обычно всё начиналось с простого вопроса о том, не хочу ли я помочь, а заканчивалось тем, что у меня появлялся список дел, половина которых совершенно не относилась к моим первоначальным планам."
    "То нужно было что-нибудь отнести, то помочь с уборкой, то выполнить ещё какую-нибудь общественно полезную работу."
    "А сегодня?"
    "Никто не требовал обходного листа."
    "Никто не интересовался, насколько хорошо я успел освоиться."
    "Никто не собирался отправлять меня на поиски очередного ведра или метлы."
    "Свободное утро."
    "Даже как-то непривычно."
    ns_semyon "Пока ещё не решил."
    ns_semyon "Наверное, немного осмотрюсь."
    ns_nines "Тогда можешь заглянуть в технический клуб."
    ns_nines "Если будет интересно, покажу тебе, что там есть."
    ns_semyon "Возможно, загляну."
    ns_sixo "А я тогда пойду к клумбе."
    "Она подняла поднос."
    ns_sixo "Только сначала отнесу посуду."
    ns_nines "Хорошо."
    ns_nines "Я тоже сейчас."
    "Я уже собирался ответить, когда рядом с нашим столом остановилась 2B."
    "Она подошла достаточно близко, чтобы мы все обратили на неё внимание."
    show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "9S, командующая просила проверить громкоговоритель на площади."
    ns_twob "Во время утреннего объявления пропадал звук."
    "9S перестал собирать посуду и посмотрел на неё."
    $ ns_reveal_name('nines')
    ns_nines "Совсем пропадал или периодически?"
    $ ns_reveal_name('twob')
    ns_twob "Периодически."
    ns_twob "Особенно когда увеличивали громкость."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S задумался."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Возьму инструменты и посмотрю."
    "2B коротко кивнула."
    "Судя по всему, у технического клуба появилось ещё одно занятие на сегодня."
    "Я невольно посмотрел на своего соседа."
    "Ещё минуту назад он собирался идти за радиоприёмником, а теперь ему предстояло заниматься лагерным громкоговорителем."
    "Свободное утро постепенно начинало обретать вполне конкретные очертания."
    "2B перевела взгляд на меня."
    $ ns_reveal_name('twob')
    ns_twob "Семён, ты разместился?"
    ns_semyon "Да."
    ns_semyon "Вещи разобрал, с соседом познакомился."
    $ ns_reveal_name('twob')
    ns_twob "Проблемы возникли?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S повернулся ко мне с улыбкой."
    $ ns_reveal_name('nines')
    ns_nines "Ну что, возникли?"
    "Я посмотрел на него."
    ns_semyon "Пока терпимо."
    $ ns_reveal_name('nines')
    ns_nines "Вот спасибо!"
    "2B посмотрела на нас обоих."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Если что-нибудь потребуется, сообщи командующей или мне."
    ns_semyon "Договорились."
    "Она кивнула и направилась к выходу."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил её взглядом."
    "Даже обычное напоминание о том, к кому обращаться за помощью, у неё звучало почти как распоряжение."
    "Впрочем, ничего плохого в этом не было."
    "По крайней мере, теперь я знал, что в случае необходимости не придётся искать по всему лагерю человека, который отвечает за порядок."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    "9S поднял свой поднос."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ну вот."
    ns_nines "Планов на утро прибавилось."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Только не забудь про приёмник!"
    $ ns_reveal_name('nines')
    ns_nines "Не забуду."
    "Я допил оставшийся чай и тоже поднялся."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    "Похоже, знакомство с новым отрядом продолжалось куда быстрее, чем я ожидал."
    "И, судя по всему, спокойно посидеть в стороне от лагерной жизни мне сегодня всё-таки не удастся."
    jump ns_ed_1_01202
