# -*- coding: utf-8 -*-
label ns_ed_1_03342:
    pass
    $ save_name = "Сцена 5. Свет в окне"
    $ ns_d1_scene_name = "Сцена 5. Свет в окне"
    $ ns_v611_scene = "Сцена 5. Свет в окне"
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
    $ ns_background('int_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    "Между домиками уже горели фонари."
    "Из некоторых открытых окон доносились разговоры, но в целом лагерь постепенно затихал."
    "Подойдя к нашему домику, я заметил, что внутри горит свет."
    "Значит, Девятка ещё не спит."
    "Я поднялся на крыльцо и нажал на дверную ручку."
    hide ns_ed_frame
    $ ns_background('int_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    show ns_ed_cg ed1_4 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "9S сидел за письменным столом при включённой настольной лампе."
    show ns_ed_cg ed1_8 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Перед ним лежал раскрытый блокнот, а рядом стоял радиоприёмник."
    "Услышав звук открывающейся двери, сосед обернулся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, Семён!"
    ns_nines "А я уже думал, куда ты пропал."
    "Я закрыл за собой дверь."
    ns_semyon "У Деволы с Пополой был небольшой концерт."
    ns_semyon "Сидели возле эстрады, песни слушали."
    "9S заинтересованно посмотрел на меня."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Они сегодня играли?"
    ns_semyon "Ага."
    ns_semyon "Причём довольно неплохо."
    $ ns_reveal_name('nines')
    ns_nines "Эх, жалко, что не слышал."
    "Он посмотрел на приёмник."
    $ ns_reveal_name('nines')
    ns_nines "Я тут тоже музыку слушал."
    ns_nines "Правда, потом начались новости, и я выключил."
    "Я подошёл к своей кровати и сел на её край."
    ns_semyon "Ты после обеда собирался записи из клуба посмотреть."
    ns_semyon "Нашёл что-нибудь интересное?"
    "9S придвинул к себе блокнот."
    $ ns_reveal_name('nines')
    ns_nines "Да, немного."
    ns_nines "Здесь у меня записано, какое оборудование ещё нужно проверить."
    "Он перелистнул несколько страниц."
    $ ns_reveal_name('nines')
    ns_nines "А ещё составил список деталей, которые можно использовать для других проектов."
    ns_semyon "У вас там целый склад запчастей?"
    "9S немного задумался."
    $ ns_reveal_name('nines')
    ns_nines "Если считать разобранное оборудование, то практически."
    ns_semyon "И ты всё это помнишь?"
    "Он посмотрел на исписанные страницы."
    $ ns_reveal_name('nines')
    ns_nines "Именно поэтому и записываю."
    ns_nines "Иначе потом полчаса ищешь нужную деталь, а оказывается, что уже использовал её неделю назад."
    "Я усмехнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Знакомо."
    ns_semyon "У меня дома с вещами примерно так же."
    ns_semyon "Только я обычно ничего не записываю."
    $ ns_reveal_name('nines')
    ns_nines "И находишь?"
    ns_semyon "Иногда нахожу даже то, что не искал."
    "9S рассмеялся и закрыл блокнот."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я перевёл взгляд на радиоприёмник."
    ns_semyon "Может, включим ненадолго?"
    $ ns_reveal_name('nines')
    ns_nines "Давай."
    "Он нажал кнопку включения и немного повернул регулятор громкости."
    "Из динамика послышалась негромкая инструментальная музыка."
    "Я снял галстук и положил его на тумбочку."
label ns_ed_1_03385:
    pass
    if not (ns_edition_flags.get('day1_radio_tuning', -1) == 0):
        jump ns_ed_1_03391
    ns_semyon "Это одна из тех, которые мы днём нашли?"
    "9S посмотрел на положение указателя."
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Третья."
    ns_nines "Здесь вечером довольно часто музыку передают."
    ns_semyon "Значит, не зря антенну крутили."
    $ ns_reveal_name('nines')
    ns_nines "Точно!"
    jump ns_ed_1_03397
label ns_ed_1_03391:
    pass
    if not (ns_edition_flags.get('day1_radio_tuning', -1) == 1):
        jump ns_ed_1_03397
    ns_semyon "Кажется, музыка примерно такая же, какую мы днём слушали."
    "9S прислушался к мелодии."
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Я специально оставил эту станцию."
    ns_nines "Мне понравилось."
    ns_semyon "Хороший выбор."
    "Он улыбнулся и немного уменьшил громкость."
label ns_ed_1_03397:
    pass
    "Я лёг на кровать, закинув руки за голову."
    "9S убрал блокнот в тумбочку и начал освобождать стол от лежавших на нём бумаг."
    "Несколько минут мы практически не разговаривали."
    "Из приёмника продолжала доноситься музыка, а за открытым окном стрекотали сверчки."
    "Я повернул голову в сторону соседа."
    ns_semyon "Слушай, 9S."
    "Он закончил складывать бумаги и посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Да?"
    ns_semyon "Ты раньше с кем-нибудь в домике жил?"
    $ ns_reveal_name('nines')
    ns_nines "Здесь?"
    ns_nines "Нет."
    ns_nines "До твоего приезда один был."
    ns_semyon "И как тебе?"
    "Он немного подумал."
    $ ns_reveal_name('nines')
    ns_nines "Удобно."
    ns_nines "Можно заниматься своими делами и никому не мешать."
    ns_semyon "А теперь приходится делить радио."
    $ ns_reveal_name('nines')
    ns_nines "Зато есть с кем его слушать."
    "Он произнёс это совершенно непринуждённо и вернулся к оставшимся бумагам."
    "Я улыбнулся и снова посмотрел на потолок."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "А ведь действительно."
    jump ns_ed_1_03416
