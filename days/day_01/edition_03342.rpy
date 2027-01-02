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
    # DOCX служебная ремарка, абзац 4917: Переход: мягкое затемнение
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))  # DOCX служебная ремарка, абзац 4919: Фон: ext_houses_night — жилые домики ночью, жёлтый свет фонарей (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4920: Музыка: тихая ночная тема БЛ
    # DOCX служебная ремарка, абзац 4921: Звук: стрекот сверчков, далёкие приглушённые голоса из окон
    # DOCX 3.0: абзац 4922
    "Между домиками уже зажглись фонари."
    # DOCX 3.0: абзац 4923
    "Жёлтый свет ложился на песок неровными кругами, выхватывая деревянные ступеньки и нижние ветки сосен, а вокруг ламп лениво вились мотыльки."
    # DOCX 3.0: абзац 4924
    "Из пары открытых окон ещё долетал приглушённый смех и обрывки споров, кто-то на соседней дорожке торопливо добегал от умывальников к крыльцу, но в целом лагерь уже явно готовился к отбою."
    # DOCX 3.0: абзац 4925
    "После концерта на эстраде эта ночная тишина казалась особенно спокойной."
    # DOCX 3.0: абзац 4926
    "Я прошёл мимо соседних крылечек, свернул на свою дорожку и увидел наш двенадцатый домик."
    hide ns_ed_frame
    $ ns_background('ext_house_of_un_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 4927
    "В окне горел тёплый свет — значит, Девятка ещё не лёг."
    play sound "sound/sfx/open_door_1.ogg" noloop volume .25
    # DOCX 3.0: абзац 4928
    "Я поднялся по ступенькам и толкнул дверь."
    hide ns_ed_frame
    $ ns_background('int_ns_d3_bg05_cabin_desk_lamp', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    show ns_ed_cg ed1_4 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 4929: Фон: int_house_of_mt_night — интерьер домика Семёна и 9S ночью, горит настольная лампа (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4930: Спрайт: 9S — в пионерской форме (без повязок и визора), сидит за столом под настольной лампой с блокнотом, оборачивается
    # DOCX 3.0: абзац 4931
    "9S сидел за письменным столом с раскрытым блокнотом и парой исписанных листков, а рядом стоял наш радиоприёмник."
    # DOCX 3.0: абзац 4932
    "Услышав дверь, он обернулся."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4933
    ns_nines "О, Семён!"
    # DOCX 3.0: абзац 4933
    ns_nines "А я уже думал, куда ты пропал."
    play sound "sound/sfx/close_door_campus_1.ogg" noloop volume .25
    # DOCX 3.0: абзац 4934
    "Я закрыл за собой дверь."
    # DOCX 3.0: абзац 4935
    ns_semyon "Попал на мини-концерт к Деволе и Пополе."
    # DOCX 3.0: абзац 4935
    ns_semyon "Сидели на эстраде, слушали песни."
    # DOCX 3.0: абзац 4936
    "9S сразу оживился."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4937
    ns_nines "Они сегодня играли?"
    # DOCX 3.0: абзац 4938
    ns_semyon "Ага."
    # DOCX 3.0: абзац 4938
    ns_semyon "И очень здорово, кстати."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4939
    ns_nines "Эх, жалко, пропустил!"
    # DOCX 3.0: абзац 4940
    "Он скосил взгляд на приёмник."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4941
    ns_nines "Я тут тоже музыку гонял, но потом пошли новости, и я выключил."
    # DOCX 3.0: абзац 4942
    ns_semyon "Значит, вечер у нас обоих вышел музыкальный."
    # DOCX 3.0: абзац 4943
    ns_nines "Типа того."
    # DOCX 3.0: абзац 4944
    "Я дошёл до своей кровати и сел на край."
    # DOCX 3.0: абзац 4945
    "Только тут до меня дошло, как сильно гудят ноги."
    # DOCX 3.0: абзац 4946
    "Вроде бы ничего тяжёлого не таскал, но за день обошёл пол-лагеря, перезнакомился с кучей народу и вписался во всё подряд."
    # DOCX 3.0: абзац 4949
    "Я кивнул на раскрытый блокнот на столе."
    # DOCX 3.0: абзац 4950
    ns_semyon "Ты днём собирался записи из клуба разобрать."
    # DOCX 3.0: абзац 4950
    ns_semyon "Нашёл что-нибудь стоящее?"
    # DOCX 3.0: абзац 4951
    "9S пододвинул блокнот поближе и перелистнул пару страниц."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4952
    ns_nines "Есть кое-что."
    # DOCX 3.0: абзац 4952
    ns_nines "Я тут расписал, какую аппаратуру надо проверить в первую очередь."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    # DOCX 3.0: абзац 4953
    "Он развернул тетрадь ко мне."
    # DOCX 3.0: абзац 4954
    "Почерк оказался удивительно ровным: аккуратные столбцы, стрелки, короткие пометки на полях."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4955
    ns_nines "И заодно составил список деталей, которые можно пустить в новые проекты."
    # DOCX 3.0: абзац 4956
    ns_semyon "У вас там целый склад запчастей?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_thinking_thoughtful',):
        show ns_ed_nines pioneer_thinking_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4957
    ns_nines "Если считать всё разобранное старьё — практически да."
    # DOCX 3.0: абзац 4958
    ns_semyon "И ты это всё в голове держишь?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4959
    ns_nines "Вот именно поэтому и записываю."
    # DOCX 3.0: абзац 4959
    ns_nines "Иначе потом полчаса перерываешь ящики, а потом вспоминаешь, что впаял эту деталь ещё на прошлой неделе."
    # DOCX 3.0: абзац 4961
    "В моей квартире нужная вещь умела растворяться за минуту до того, как понадобится, и всплывать через месяц на самом видном месте."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4962
    ns_semyon "У меня дома с вещами ровно та же беда."
    # DOCX 3.0: абзац 4962
    ns_semyon "Только я ничего не записываю."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4963
    ns_nines "И как, находишь?"
    # DOCX 3.0: абзац 4964
    ns_semyon "Бывает, нахожу даже то, что вообще не искал."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4965
    "9S рассмеялся."
    # DOCX 3.0: абзац 4966
    ns_nines "Удобная система!"
    # DOCX 3.0: абзац 4967
    ns_semyon "Главное — не пытаться её систематизировать, а то сразу сломается."
    # DOCX 3.0: абзац 4968
    "Он захлопнул блокнот."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4969
    "Я посмотрел на радиоприёмник."
    # DOCX 3.0: абзац 4970
    ns_semyon "Включим ненадолго, пока не легли?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4971
    ns_nines "Давай."
    # DOCX служебная ремарка, абзац 4972: Звук: щелчок переключателя, лёгкий шорох эфира, затем тихая инструментальная мелодия
    # DOCX 3.0: абзац 4973
    "Он нажал кнопку, и сквозь лёгкий треск эфира пробилась спокойная ночная мелодия."
    # DOCX 3.0: абзац 4974
    "Я развязал галстук и бросил его на тумбочку."
    # DOCX служебная ремарка, абзац 4975: IF перед ужином Семён остался на спортплощадке
    # DOCX 3.0: абзац 4976
    if (ns_edition_flags.get('day1_evening_activity', -1) == 0):
        "Под галстуком лежала моя библиотечная книга."
    # DOCX 3.0: абзац 4977
    if (ns_edition_flags.get('day1_evening_activity', -1) == 0):
        "Я перекинул галстук на спинку стула и открыл первую страницу — читать под тихое радио я любил, вот только глаза уже откровенно слипались."
    # DOCX 3.0: абзац 4978
    if (ns_edition_flags.get('day1_evening_activity', -1) == 0):
        "Я достал из кармана старый автобусный билет, разгладил сгиб о край тумбочки и усмехнулся."
    # DOCX 3.0: абзац 4979
    if (ns_edition_flags.get('day1_evening_activity', -1) == 0):
        "Пусть хоть закладкой послужит."
    # DOCX 3.0: абзац 4980
    if (ns_edition_flags.get('day1_evening_activity', -1) == 0):
        "Вложил билет перед первой главой и убрал книгу обратно на тумбочку."
label ns_ed_1_03385:
    pass
    if not (ns_edition_flags.get('day1_radio_tuning', -1) == 0):
        jump ns_ed_1_03391
    # DOCX служебная ремарка, абзац 4981: END
    # DOCX служебная ремарка, абзац 4982: IF днём Семён вместе с 9S искал радиостанции
    # DOCX 3.0: абзац 4983
    ns_semyon "Это одна из тех частот, что мы днём поймали?"
    # DOCX 3.0: абзац 4984
    "9S глянул на стрелку шкалы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4985
    ns_nines "Ага, третья."
    # DOCX 3.0: абзац 4985
    ns_nines "Сегодня здесь хорошая музыка."
    # DOCX 3.0: абзац 4986
    ns_semyon "Значит, не зря антенну вертели."
    # DOCX 3.0: абзац 4987
    ns_nines "Ещё бы!"
    $ ns_reveal_name('nines')
    jump ns_ed_1_03397
label ns_ed_1_03391:
    pass
    if not (ns_edition_flags.get('day1_radio_tuning', -1) == 1):
        jump ns_ed_1_03397
    # DOCX служебная ремарка, абзац 4988: END
    # DOCX служебная ремарка, абзац 4989: IF днём Семён предпочёл слушать передачу
    # DOCX 3.0: абзац 4990
    ns_semyon "Похоже, музыка в том же духе, что мы днём слушали."
    # DOCX 3.0: абзац 4991
    "9S прислушался."
    # DOCX 3.0: абзац 4992
    ns_nines "Точно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 4992
    ns_nines "Я эту волну так и оставил — мне понравилось."
    # DOCX 3.0: абзац 4993
    ns_semyon "Хороший выбор."
    # DOCX 3.0: абзац 4994
    "Он убавил громкость, чтобы не мешать соседям."
label ns_ed_1_03397:
    pass
    # DOCX служебная ремарка, абзац 4995: END
    # DOCX 3.0: абзац 4996
    "Я откинулся на подушку и закинул руки за голову."
    # DOCX 3.0: абзац 4997
    "Потолок был самый обычный — крашеные доски, никаких трещин или загадочных знаков."
    # DOCX 3.0: абзац 4998
    "Но после целого дня в новой компании просто полежать и поглядеть в потолок было на редкость приятно."
    # DOCX 3.0: абзац 4999
    "9S тем временем убрал блокнот в тумбочку и принялся методично расчищать стол."
    # DOCX 3.0: абзац 5000
    "Сначала собрал разрозненные листки в ровную стопку, пробежал их глазами, проверяя, не забыл ли перенести какую-нибудь важную пометку, потом убрал всё в ящик и аккуратно задвинул стул под стол."
    # DOCX 3.0: абзац 5001
    "За окном трещали сверчки, шелестели сосны, вдалеке хлопнула чья-то дверь."
    # DOCX 3.0: абзац 5002
    "Я повернул голову к соседу."
    # DOCX 3.0: абзац 5003
    ns_semyon "Слушай, 9S."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5004
    ns_nines "М?"
    # DOCX 3.0: абзац 5005
    ns_semyon "Ты здесь раньше с кем-нибудь жил?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5006
    ns_nines "В этом домике?"
    # DOCX 3.0: абзац 5006
    ns_nines "Нет, до тебя один был."
    # DOCX 3.0: абзац 5007
    ns_semyon "И как, одному лучше?"
    # DOCX 3.0: абзац 5008
    "Он на мгновение задумался."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5009
    ns_nines "Удобно."
    # DOCX 3.0: абзац 5009
    ns_nines "Можно возиться со своими схемами сколько угодно и никому не мешать."
    # DOCX 3.0: абзац 5010
    "Я кивнул на приёмник."
    # DOCX 3.0: абзац 5011
    ns_semyon "А теперь приходится делить радио."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 5012
    ns_nines "Зато есть с кем его слушать."
    # DOCX 3.0: абзац 5013
    "Сказал он это так просто и естественно, что я не сдержал улыбки."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5016
    "Спорить с ним насчёт этого не хотелось."
    jump ns_ed_1_03416
