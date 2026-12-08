# -*- coding: utf-8 -*-
label ns_ed_3_01834:
    pass
    $ save_name = "D3-03D-1 — Посидим ещё"
    $ ns_d1_scene_name = "D3-03D-1 — Посидим ещё"
    $ ns_v611_scene = "D3-03D-1"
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
    $ ns_edition_flags['day3_sixo_rest'] = 0
    ns_semyon "Может, посидишь пока?"
    ns_semyon "Ты сегодня и так достаточно находилась."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "А карточки?"
    "Я повернулся к пионерке."
    ns_semyon "Вы действительно можете их собрать?"
    ns_edition_voice_3 "Конечно!"
    ns_edition_voice_3 "Мы же теперь знаем, где все лежат."
    "6O раскрыла тетрадь и посмотрела на схему."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда заберите три карточки с загадками и два указателя на деревьях."
    ns_sixo "Только бечёвку тоже снимите, пожалуйста."
    ns_edition_voice_3 "Хорошо!"
    "Девушка подозвала товарища, и они вместе направились к библиотеке."
    "6O проводила их взглядом, после чего откинулась на спинку скамейки."
    $ ns_reveal_name('sixo')
    ns_sixo "Как хорошо…"
    "Я сел рядом."
    ns_semyon "Наконец-то можно никуда не идти."
    $ ns_reveal_name('sixo')
    ns_sixo "Ага!"
    "Она вытянула ноги и посмотрела на площадь."
    "Некоторое время мы просто наблюдали за проходившими мимо пионерами."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, а тебе понравилось?"
    ns_semyon "Игра?"
    $ ns_reveal_name('sixo')
    ns_sixo "Да."
    ns_sixo "Я ещё вчера начала загадки придумывать."
    ns_sixo "Только не знала, будут ли они кому-нибудь интересны."
    "Я вспомнил ребят, споривших возле последней карточки."
    ns_semyon "По-моему, вполне."
    ns_semyon "Один из них даже подсолнух завтра изучать собирается."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O рассмеялась."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Надеюсь, действительно посмотрит!"
    "Она повернулась ко мне."
    $ ns_reveal_name('sixo')
    ns_sixo "А ты какую загадку придумал бы?"
    "Я задумался."
    ns_semyon "Что всегда находится в лагере, но его постоянно приходится искать?"
    "Девушка нахмурилась."
    $ ns_reveal_name('sixo')
    ns_sixo "Не знаю."
    ns_semyon "Свободную минуту."
    show ns_ed_cg ed3_d3cg_05_6o_left_arrow as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она рассмеялась и прикрыла лицо ладонями."
    $ ns_reveal_name('sixo')
    ns_sixo "Семён!"
    ns_semyon "Ну а что?"
    ns_semyon "Мы вот только сейчас нашли."
    "Девушка убрала руки от лица."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда давай ещё посидим."
    ns_sixo "Пока она снова не потерялась."
    ns_semyon "С удовольствием."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она устроилась поудобнее."
    "Ветер шевелил кончики её волос, а от расположенных неподалёку клумб тянуло запахом цветов."
    "6O посмотрела на деревья над нами."
    $ ns_reveal_name('sixo')
    ns_sixo "Знаешь, мне нравится, когда все чем-нибудь занимаются, веселятся…"
    "Она немного помолчала."
    $ ns_reveal_name('sixo')
    ns_sixo "Но иногда вот так посидеть тоже очень приятно."
    "Я улыбнулся."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Особенно когда рядом никто не требует немедленно придумать следующую загадку."
    $ ns_reveal_name('sixo')
    ns_sixo "Точно!"
    "Она рассмеялась и снова откинулась на спинку скамейки."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Через некоторое время вернулись пионеры."
    "Девушка протянула 6O собранные карточки, а её товарищ передал свёрнутую бечёвку."
    ns_edition_voice_3 "Всё нашли!"
    "6O пересчитала карточки."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо большое!"
    "Она убрала их между страницами тетради, а бечёвку намотала обратно на моток."
    "Ребята попрощались с нами и направились к жилым домикам."
    "Я посмотрел на часы."
    "До ужина оставалось не так много времени."
    "6O тоже начала собираться."
    $ ns_reveal_name('sixo')
    ns_sixo "Пойду всё это у себя оставлю."
    ns_sixo "А вечером ещё послушать чтения хочу."
    ns_semyon "Тогда увидимся на эстраде?"
    "Она взяла тетрадь и улыбнулась."
    $ ns_reveal_name('sixo')
    ns_sixo "Конечно!"
    ns_sixo "Если найдёшь свободное место, можешь рядом оставить."
    ns_semyon "Постараюсь."
    "Мы поднялись со скамейки и вместе дошли до ближайшей развилки."
    "6O свернула к жилым домикам, а я продолжил путь по основной аллее."
    "Неплохая всё-таки получилась игра."
    "Хотя больше всего мне почему-то запомнились последние несколько минут, когда играть уже никто не собирался."
    jump ns_ed_3_03008
    jump ns_ed_3_01902
