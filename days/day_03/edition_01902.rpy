# -*- coding: utf-8 -*-
label ns_ed_3_01902:
    pass
    $ save_name = "D3-03D-2 — Собрать всё до вечера"
    $ ns_d1_scene_name = "D3-03D-2 — Собрать всё до вечера"
    $ ns_v611_scene = "D3-03D-2"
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
    $ ns_edition_flags['day3_sixo_rest'] = 1
    ns_semyon "Давайте вместе сходим."
    ns_semyon "Быстрее закончим."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Давайте!"
    "Она поднялась со скамейки и раскрыла тетрадь."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда вы можете забрать загадки возле библиотеки и клумб, а мы с Семёном снимем указатели."
    ns_edition_voice_3 "Хорошо!"
    "Мы направились к библиотеке вместе с пионеркой и её товарищем."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возле первого дерева я взялся за узел, которым перед игрой закрепил указатель."
    "6O придерживала картон, пока я развязывал бечёвку."
    "Ребята тем временем сняли первую загадку и направились к клумбам."
    "Мы добрались до знакомой развилки и забрали второй указатель."
    "6O перевернула его."
    "С одной стороны стрелка указывала направо, с другой — налево."
    ns_semyon "Универсальная карточка."
    ns_semyon "Пригодится на любой случай жизни."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Только правильной стороной вешать!"
    "Подошедшая пионерка с интересом посмотрела на обе стрелки."
    ns_edition_voice_3 "А почему их две?"
    $ ns_reveal_name('sixo')
    ns_sixo "Сначала другой маршрут придумала."
    ns_sixo "Потом мы с Семёном его поменяли."
    "Девушка передала ей загадку, снятую возле клумб."
    "На обратном пути мы забрали третью карточку с дерева у площади."
    "6O сложила всё вместе и пересчитала."
    $ ns_reveal_name('sixo')
    ns_sixo "Три загадки и два указателя."
    ns_sixo "Все на месте!"
    "Я протянул ей свёрнутую бечёвку."
    ns_semyon "И ни одного дерева с остатками нашей деятельности."
    $ ns_reveal_name('sixo')
    ns_sixo "Спасибо вам всем!"
    "Она убрала карточки в тетрадь и посмотрела на ребят."
    $ ns_reveal_name('sixo')
    ns_sixo "В следующий раз можно будет другие задания придумать."
    ns_sixo "Хотите?"
    ns_edition_voice_3 "Конечно!"
    ns_edition_voice_2 "Только про подсолнухи больше не надо."
    if renpy.showing('ns_d1_sixo') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_sixo') != ('pioneer_happy_happy',):
        show ns_ed_sixo pioneer_happy_happy as ns_d1_sixo at renpy.get_at_list('ns_d1_sixo')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "6O засмеялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо."
    ns_sixo "Придумаю про что-нибудь другое!"
    "Мы вернулись на основную аллею."
    "По дороге ребята начали предлагать собственные загадки."
    "6O с таким вниманием их слушала, что несколько раз нам пришлось остановиться, пока она записывала особенно понравившиеся идеи в тетрадь."
    "Игра уже закончилась, но её участники, кажется, успели увлечься подготовкой следующей."
    "Возле площади мы остановились."
    "Пионеры попрощались с нами и направились к столовой."
    "6O посмотрела на свои записи."
    $ ns_reveal_name('sixo')
    ns_sixo "Столько новых загадок придумали!"
    ns_sixo "Надо будет потом всё переписать."
    ns_semyon "Только не сегодня."
    ns_semyon "Скоро ужин."
    "Она взглянула на часы."
    $ ns_reveal_name('sixo')
    ns_sixo "Ой, точно!"
    "Девушка прижала тетрадь к груди."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда пойду вещи оставлю."
    ns_sixo "Спасибо, что сегодня помогал!"
    ns_semyon "Не за что."
    ns_semyon "В следующий раз только предупреди заранее, если загадки будут по ботанике."
    $ ns_reveal_name('sixo')
    ns_sixo "А ты готовиться будешь?"
    ns_semyon "Нет."
    ns_semyon "Найду себе напарника, который в этом разбирается."
    "Она рассмеялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Тогда можешь меня позвать!"
    ns_semyon "А разве организаторам разрешено участвовать?"
    "Девушка задумалась."
    $ ns_reveal_name('sixo')
    ns_sixo "Хм."
    ns_sixo "Тогда придётся кому-нибудь другому игру устроить."
    show ns_ed_cg ed3_d3cg_05_6o_left_arrow as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я улыбнулся."
    show expression 'ns_ed_sixo pioneer_idle_happy' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Вот и отдохнёшь."
    $ ns_reveal_name('sixo')
    ns_sixo "Тоже верно!"
    "Мы дошли до развилки."
    "6O направилась к своему домику, пообещав прийти на вечерние чтения, а я свернул в сторону эстрады."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    "..."
    "Солнце уже перестало так сильно припекать, и на дорожках постепенно появлялись длинные тени от деревьев."
    "Я вспомнил, с каким удовольствием 6O наблюдала за ребятами, когда те разгадывали её загадки."
    "Всего три картонки, несколько цветных карандашей и немного бечёвки."
    "А сколько радости."
    "И ведь для этого даже не пришлось отменять установленные утром ограничения."
    "Пожалуй, сегодняшний день ещё вполне мог оказаться хорошим."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    jump ns_ed_3_03008
    jump ns_ed_3_01959
