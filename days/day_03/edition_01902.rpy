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
    "Возле библиотеки я развязал бечёвку, которой перед игрой закрепил первый указатель."
    "6O придерживала картон."
    "Ребята сняли первую загадку и пошли к клумбам."
    "Мы забрали второй указатель у знакомой развилки."
    "6O перевернула его."
    "С одной стороны стрелка указывала направо, с другой — налево."
    ns_semyon "Универсальная карточка."
    ns_semyon "Пригодится на любой случай жизни."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Только правильной стороной вешать!"
    "Подошедшая пионерка задержала взгляд на обеих стрелках."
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
    "Она убрала вещи и посмотрела на собравшихся."
    $ ns_reveal_name('sixo')
    ns_sixo "В следующий раз можно будет другие задания придумать."
    ns_sixo "Хотите?"
    ns_edition_voice_3 "Конечно!"
    ns_edition_voice_2 "Только про подсолнухи больше не надо."
    "6O засмеялась."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо."
    ns_sixo "Придумаю про что-нибудь другое!"
    "Мы вернулись на основную аллею."
    "По дороге ребята начали предлагать собственные загадки, а 6O время от времени останавливалась, чтобы записать особенно понравившиеся идеи в тетрадь."
    "Даже после окончания игры им всё ещё было интересно обсуждать следующую."
    "Мы остановились возле скамейки у площади."
    "Пионеры попрощались с нами и направились к столовой."
    "6O посмотрела на свою тетрадь."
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
    "6O задумалась."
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
    "Солнце уже перестало так сильно припекать, и на дорожках постепенно появлялись длинные тени от деревьев."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "До вечерней программы оставалось совсем немного времени."
    jump ns_ed_3_03008
    jump ns_ed_3_01959
