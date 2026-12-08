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
    "Между домиками уже горели фонари."
    "Их жёлтый свет ложился на дорожки неровными пятнами, освещая деревянные ступеньки и нижние ветви деревьев."
    "Вокруг ламп время от времени кружились мотыльки."
    "Из нескольких открытых окон доносились голоса, иногда сопровождаемые смехом, но в целом лагерь постепенно затихал."
    "После вечернего концерта такая обстановка казалась особенно спокойной."
    "Я прошёл мимо соседних домиков, свернул на знакомую дорожку и вскоре оказался возле нашего крыльца."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "В окне горел свет."
    "Значит, Девятка ещё не спал."
    play sound "sound/sfx/open_door_1.ogg" noloop volume .25
    "Я поднялся по ступенькам, открыл дверь и вошёл внутрь."
    hide ns_ed_frame
    $ ns_background('int_ns_d3_bg05_cabin_desk_lamp', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    show ns_ed_cg ed1_4 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "9S сидел за письменным столом."
    show ns_ed_cg ed1_8 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Перед ним лежал раскрытый блокнот, а рядом стоял радиоприёмник."
    "Настольная лампа освещала исписанные страницы и несколько листов бумаги."
    "Услышав открывающуюся дверь, сосед обернулся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, Семён!"
    ns_nines "А я уже думал, куда ты пропал."
    play sound "sound/sfx/close_door_campus_1.ogg" noloop volume .25
    "Я прикрыл за собой дверь и снял руку с дверной ручки."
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
    "Он на мгновение перевёл взгляд на приёмник."
    $ ns_reveal_name('nines')
    ns_nines "Я тут тоже музыку слушал."
    ns_nines "Правда, потом начались новости, и я выключил."
    ns_semyon "Значит, вечер у нас обоих прошёл под музыку."
    ns_nines "Можно и так сказать."
    "Я подошёл к своей кровати и сел на её край."
    "Только сейчас почувствовал, насколько устал за день."
    "Ничего особенно тяжёлого я вроде бы не делал, но постоянно куда-то ходил, с кем-то разговаривал и успел побывать едва ли не во всех основных местах лагеря."
    "Для первого дня программа получилась довольно насыщенной."
    "Я посмотрел на блокнот соседа."
    ns_semyon "Ты после обеда собирался записи из клуба посмотреть."
    ns_semyon "Нашёл что-нибудь интересное?"
    "9S придвинул блокнот поближе."
    $ ns_reveal_name('nines')
    ns_nines "Да, немного."
    ns_nines "Здесь у меня записано, какое оборудование ещё нужно проверить."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    "Он перелистнул несколько страниц и развернул блокнот так, чтобы мне было удобнее посмотреть."
    "Почерк у него оказался довольно аккуратным."
    "Строки шли одна за другой, а рядом с некоторыми записями стояли небольшие пометки."
    $ ns_reveal_name('nines')
    ns_nines "А ещё составил список деталей, которые можно использовать для других проектов."
    ns_semyon "У вас там целый склад запчастей?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S немного задумался."
    $ ns_reveal_name('nines')
    ns_nines "Если считать разобранное оборудование, то практически."
    ns_semyon "И ты всё это помнишь?"
    "Он посмотрел на исписанные страницы."
    $ ns_reveal_name('nines')
    ns_nines "Именно поэтому и записываю."
    ns_nines "Иначе потом полчаса ищешь нужную деталь, а оказывается, что уже использовал её неделю назад."
    "Я усмехнулся."
    "Знакомая проблема."
    "Особенно если учесть, что у меня дома вещи иногда умудрялись исчезать именно тогда, когда они были нужны."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Знакомо."
    ns_semyon "У меня дома с вещами примерно так же."
    ns_semyon "Только я обычно ничего не записываю."
    $ ns_reveal_name('nines')
    ns_nines "И находишь?"
    ns_semyon "Иногда нахожу даже то, что не искал."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "9S рассмеялся."
    ns_nines "Удобная система."
    ns_semyon "Главное — не пытаться её улучшать."
    ns_semyon "Вдруг перестанет работать."
    "Он покачал головой и закрыл блокнот."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я перевёл взгляд на радиоприёмник."
    ns_semyon "Может, включим ненадолго?"
    $ ns_reveal_name('nines')
    ns_nines "Давай."
    "Он протянул руку к регулятору и нажал кнопку включения."
    "Из динамика послышалась негромкая инструментальная музыка."
    "Сначала несколько нот утонули в лёгком шорохе эфира, но вскоре мелодия стала отчётливее."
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
    "Потолок выглядел совершенно обыкновенно."
    "Никаких необычных узоров, трещин или других деталей, которые могли бы привлечь внимание."
    "Но после целого дня, проведённого среди незнакомых людей, даже это простое зрелище казалось приятным."
    "9S тем временем убрал блокнот в тумбочку и принялся освобождать стол от лежавших на нём бумаг."
    "Сначала он сложил отдельные листы в одну стопку, затем проверил, не осталось ли среди них записей, которые нужно было перенести в блокнот."
    "Убедившись, что всё на месте, убрал бумаги и придвинул стул к столу."
    "Музыка продолжала негромко звучать."
    "За открытым окном стрекотали сверчки."
    "Иногда доносился шорох листвы, а где-то неподалёку хлопнула дверь."
    "Я повернул голову в сторону соседа."
    ns_semyon "Слушай, 9S."
    "Он закончил раскладывать оставшиеся бумаги и посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Да?"
    ns_semyon "Ты раньше с кем-нибудь в домике жил?"
    $ ns_reveal_name('nines')
    ns_nines "Здесь?"
    ns_nines "Нет."
    ns_nines "До твоего приезда один был."
    ns_semyon "И как тебе?"
    "Он немного подумал, прежде чем ответить."
    $ ns_reveal_name('nines')
    ns_nines "Удобно."
    ns_nines "Можно заниматься своими делами и никому не мешать."
    "Я посмотрел на приёмник."
    ns_semyon "А теперь приходится делить радио."
    $ ns_reveal_name('nines')
    ns_nines "Зато есть с кем его слушать."
    "Он произнёс это совершенно непринуждённо и вернулся к столу."
    "Я невольно улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "А ведь действительно."
    "Вроде бы ничего особенного."
    "Просто два человека живут в одной комнате, делят пространство и иногда включают радио."
    "Но почему-то от этой мысли становилось немного уютнее."
    "Впрочем, долго наслаждаться бездельем мне не позволило собственное чувство времени."
    jump ns_ed_1_03416
