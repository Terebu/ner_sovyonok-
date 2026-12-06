# -*- coding: utf-8 -*-
label ns_ed_3_04863:
    pass
    $ save_name = "D3-06C — Что вы не сказали"
    $ ns_d1_scene_name = "D3-06C — Что вы не сказали"
    $ ns_v611_scene = "D3-06C"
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
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "До домика Белой мы дошли по основной аллее."
    "На этот раз я старался держаться рядом с остальными."
    "Даже когда впереди показались знакомые ступеньки, освещённые фонарём над крыльцом, я не сразу поверил, что мы действительно добрались до места."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
label ns_ed_3_04871:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04875
    "Белая поднялась на крыльцо, достала ключ и открыла дверь."
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Заходите."
    ns_white "Здесь поговорим."
    "Она придержала дверь, пропуская нас внутрь."
    jump ns_ed_3_04885
label ns_ed_3_04875:
    pass
    if not (True):
        jump ns_ed_3_04885
    "2B поднялась на крыльцо и постучала."
    "За дверью послышались шаги."
    "Белая открыла дверь."
    $ ns_reveal_name('white')
    ns_white "2B?"
    ns_white "Что случилось?"
    "Заметив меня и моё повреждённое запястье, она распахнула дверь шире."
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Семён оказался на той стороне."
    ns_twob "Мы вернулись несколько минут назад."
    "Белая на мгновение замерла."
    $ ns_reveal_name('white')
    ns_white "Заходите."
    ns_white "Все."
    "Она отступила от двери, освобождая нам проход."
label ns_ed_3_04885:
    pass
    hide ns_ed_frame
    $ ns_background('int_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    "В домике горела настольная лампа."
    "На письменном столе лежали бумаги, возле окна стоял чайник, а на спинке одного из стульев висело полотенце."
    "Всё выглядело совершенно обыкновенно."
    "Настолько обыкновенно, что от этого мне становилось ещё неприятнее."
    "Белая придвинула ко мне стул."
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Садись."
    "Я опустился на него."
    "Она налила из кувшина воду в стакан и поставила передо мной."
    $ ns_reveal_name('white')
    ns_white "Выпей."
    "Я взял стакан левой рукой."
    "Только сделав несколько глотков, понял, насколько сильно пересохло горло."
    "Белая посмотрела на моё правое запястье."
    $ ns_reveal_name('white')
    ns_white "2B, сначала предупреди дежурных."
    ns_white "Участок аллеи со стороны эстрады, где вы вернулись, нужно закрыть с обоих концов."
    ns_white "Пусть никто не подходит к нему."
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Поставлю людей у ближайших развилок."
    $ ns_reveal_name('white')
    ns_white "И проводите оставшихся у сцены в обход."
    ns_white "Проверьте, все ли вернулись."
    ns_white "Утром разберёмся с причиной, но до утра там никто ходить не должен."
    "2B кивнула и направилась к двери."
label ns_ed_3_04903:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04909
    "Попола подошла к столу."
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola automata_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Я пока только прикрыла царапину чистой тканью."
    ns_popola "Нужно обработать."
    $ ns_reveal_name('white')
    ns_white "Аптечка в шкафу."
    ns_white "На средней полке."
    "Попола направилась к шкафу и достала небольшую коробку."
    "2B вышла, оставив дверь приоткрытой."
    jump ns_ed_3_04922
label ns_ed_3_04909:
    pass
    if not (True):
        jump ns_ed_3_04922
    $ ns_reveal_name('white')
    ns_white "И позови Пополу, пожалуйста."
    ns_white "После того как предупредишь дежурных."
    ns_white "Она должна быть возле медпункта или у себя."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    "2B вышла из домика."
    "Белая достала из шкафа аптечку и поставила её на свободный край стола."
    "Пока мы ждали, я допил воду."
    "Через несколько минут с крыльца донеслись голоса, после чего дверь открылась."
    "Вместе с 2B вошла Попола."
    $ ns_reveal_name('popola')
    ns_popola "Семён, что случилось?"
    "Я приподнял правую руку."
    ns_semyon "Об бетон поцарапался."
    "Попола подошла ближе и поставила возле меня свободный стул."
    $ ns_reveal_name('popola')
    ns_popola "Давай посмотрим."
label ns_ed_3_04922:
    pass
    "Попола открыла аптечку и достала необходимые принадлежности."
    $ ns_reveal_name('popola')
    ns_popola "Положи руку на стол, пожалуйста."
    "Я положил правое предплечье на свободный участок столешницы."
label ns_ed_3_04926:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04928
    "Она развязала узел, осторожно сняла ткань с запястья и отложила её в сторону."
label ns_ed_3_04928:
    pass
    "Попола промыла ссадину, удалив оставшуюся на коже пыль."
    "Когда жидкость попала на повреждённый участок, я невольно поморщился."
    $ ns_reveal_name('popola')
    ns_popola "Потерпи немного."
    ns_popola "Уже заканчиваю."
    "Она промокнула кожу стерильной салфеткой и наложила небольшую повязку."
    "Затем проверила, не слишком ли туго она прилегает к запястью."
    $ ns_reveal_name('popola')
    ns_popola "Так удобно?"
    "Я осторожно повернул кисть."
    ns_semyon "Да."
    ns_semyon "Спасибо."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    ns_popola "До завтра постарайся её не мочить."
    "Она убрала использованные принадлежности и закрыла аптечку."
    "Я посмотрел на повязку."
    "Теперь, когда кровь была смыта, а царапина закрыта, всё произошедшее не перестало быть реальным."
    "К сожалению."
label ns_ed_3_04942:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04944
    "С крыльца донеслись шаги."
    "В домик вернулась 2B."
label ns_ed_3_04944:
    pass
    $ ns_reveal_name('twob')
    ns_twob "Дежурные уже на местах."
    ns_twob "Людей от эстрады ведут другой дорогой."
    ns_twob "Теперь проверяют домики."
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    ns_white "Результат проверки пусть передадут мне."
    "Белая придвинула второй стул и села напротив меня."
    $ ns_reveal_name('white')
    ns_white "Семён, мне нужно уточнить одну вещь."
    ns_white "Где именно ты оказался перед переходом?"
    ns_semyon "На асфальтовой аллее."
    ns_semyon "Между эстрадой и домиками."
    "Я поставил стакан на стол."
    ns_semyon "Несколько ребят шли впереди."
    ns_semyon "Я остановился вытряхнуть камушек из ботинка, потом пошёл за ними."
    ns_semyon "Услышал странный шум, наступил на стекло…"
    ns_semyon "А дальше оказался посреди города."
    "Белая посмотрела на 9S."
    $ ns_reveal_name('white')
    ns_white "Что удалось выяснить на той стороне?"
    "Девятка подошёл к столу."
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Под аркой находился работающий узел."
    ns_nines "Он удерживал определённый участок."
    ns_nines "Когда я его отключил, появился обратный проход."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Причина первого перехода?"
    $ ns_reveal_name('nines')
    ns_nines "Не знаю."
    ns_nines "Сам узел объясняет, почему участок продолжал существовать, но не почему Семён туда попал."
    "Я посмотрел на письменный стол."
    "Мне вдруг вспомнилась вещь, с которой всё началось."
    ns_semyon "А пластинка?"
    "Белая повернулась ко мне."
    ns_semyon "Та, которую я вчера нашёл."
    ns_semyon "Она ведь всё ещё здесь?"
    $ ns_reveal_name('white')
    ns_white "Да."
    "Она поднялась, достала ключ и открыла верхний ящик письменного стола."
    "Изнутри вынула знакомый бумажный свёрток."
    "Тот самый, который мы вчера вместе с Девяткой принесли сюда."
    "Белая положила его передо мной и осторожно развернула наружный слой плотной бумаги."
    "Под ним оказался второй, в который я первоначально завернул находку."
    "Она раскрыла и его."
    "Внутри лежала тонкая пластинка со светлой полоской вдоль края."
    $ ns_reveal_name('white')
    ns_white "С момента вашего вчерашнего визита она оставалась в этом ящике."
    "Я посмотрел на 9S."
    ns_semyon "Значит, я не мог притащить её туда с собой."
    $ ns_reveal_name('nines')
    ns_nines "Нет."
    ns_nines "И та деталь, которую мы видели в шкафу, была другой."
    ns_nines "Просто похожей."
    "Белая снова завернула пластинку в оба слоя бумаги, вернула свёрток в верхний ящик и заперла его."
    ns_semyon "Подождите."
    ns_semyon "А как вы меня вообще нашли?"
    $ ns_reveal_name('nines')
    ns_nines "Я вернулся в домик после уборки оборудования."
    ns_nines "Тебя там не было, хотя ты ушёл раньше."
    ns_nines "Подождал немного и пошёл обратно к эстраде."
label ns_ed_3_04978:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_04980
    $ ns_reveal_name('nines')
    ns_nines "Книгу на столе оставил."
    ns_nines "Думал, по дороге тебя встречу."
label ns_ed_3_04980:
    pass
    $ ns_reveal_name('nines')
    ns_nines "Потом позвал 2B. Мы стали искать вместе."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "На обычной аллее увидели свет и чужие здания."
    ns_twob "Перед тем как идти дальше, переоделись и собрались."
    ns_twob "Не знали, что там встретим."
    "Я вспомнил их чёрную одежду и перчатки."
    "Значит, хотя бы это не возникло само собой."
    $ ns_reveal_name('twob')
    ns_twob "Дальше пошли на твой голос."
    ns_twob "У перекрёстка разделились: нужно было обойти завал и посмотреть соседний вход."
    ns_twob "Поэтому добрались до тебя не одновременно."
    ns_semyon "А обратно тем же путём?"
    $ ns_reveal_name('nines')
    ns_nines "Мы пробовали."
    ns_nines "Но за поворотом уже были те же разрушенные дома."
    ns_nines "Поэтому и пришлось искать другой выход."
    "Я откинулся на спинку стула."
    ns_semyon "Прекрасно."
    "Никто не ответил."
    "Я повернулся от Девятки к Белой."
    ns_semyon "А теперь объясните мне, пожалуйста, почему вы вообще знаете, что там за оборудование."
    ns_semyon "Почему вы так одеты."
    ns_semyon "И почему посреди разрушенного города ходят железные штуки, которые разговаривают."
    "Белая положила ключ на стол."
    $ ns_reveal_name('white')
    ns_white "Семён…"
    ns_semyon "Нет, подождите."
    "Я поднял левую руку."
    ns_semyon "Сегодня утром мы втроём ходили за спортивную площадку."
    ns_semyon "Вы увидели там какой-то странный участок и решили закрыть тропинку."
    "Я указал на повязку."
    ns_semyon "Я послушался."
    ns_semyon "Пошёл обычной дорогой."
    ns_semyon "И всё равно оказался там."
    "2B опустила взгляд на моё запястье."
    ns_semyon "А когда встретил вас в этом городе, у меня было такое ощущение, будто один я понятия не имею, что происходит."
    "Я посмотрел на Белую."
    ns_semyon "Так что именно вы мне не сказали?"
    "Белая придвинула свой стул ближе к столу."
    $ ns_reveal_name('white')
    ns_white "То место, в котором ты сегодня оказался, относится к другому миру."
    "Я несколько секунд смотрел на неё."
    ns_semyon "К другому миру?"
    $ ns_reveal_name('white')
    ns_white "Да."
    ns_white "И мы пришли оттуда."
    "Я перевёл взгляд на остальных."
    "Никто не возразил."
    ns_semyon "Все вы?"
    $ ns_reveal_name('white')
    ns_white "Да."
    "Она ненадолго замолчала, позволяя мне осмыслить услышанное."
    $ ns_reveal_name('white')
    ns_white "В том мире долгое время идёт война между андроидами и машинными формами жизни."
    $ ns_reveal_name('white')
    ns_white "Одежда, в которой ты их увидел, — оттуда же."
    ns_white "Здесь мы носим лагерную форму."
    ns_white "Это было моё решение."
    "Я вспомнил округлую металлическую голову, светящиеся глаза и голос, повторявший одно и то же слово."
    ns_semyon "Те машины на улице…"
    $ ns_reveal_name('white')
    ns_white "Машинные формы жизни."
    "Я посмотрел на Девятку."
    "Он стоял возле стола, придерживая рукой спинку стула."
    ns_semyon "А вы тогда…"
    $ ns_reveal_name('white')
    ns_white "Андроиды, Семён."
    "Я снова посмотрел на 9S."
    "На его лицо, руки, белые волосы."
    "На человека, с которым последние несколько дней делил один домик."
    "Хотя теперь слово «человек» применительно к нему, судя по всему, было не совсем подходящим."
    ns_semyon "То есть ты…"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    "Он произнёс это негромко."
    "Я перевёл взгляд на 2B."
    "Она стояла неподалёку от двери."
    $ ns_reveal_name('twob')
    ns_twob "Я тоже."
    "Попола, сидевшая возле меня, положила руки на колени."
    "Я посмотрел на повязку, которую она только что наложила."
    "Андроиды."
    "Всё это совершенно не укладывалось в голове."
    "Ведь я разговаривал с ними, обедал, спорил, помогал переносить вещи и слушал музыку."
    "Они смеялись, уставали, интересовались книгами, играли в волейбол."
    "Ничего из этого не казалось мне ненастоящим."
    ns_semyon "И когда вы собирались мне об этом рассказать?"
    "Белая не отвела взгляда."
    $ ns_reveal_name('white')
    ns_white "Я решила отложить этот разговор."
    ns_white "Ты оказался в незнакомой обстановке, и мне казалось, что сначала тебе нужно освоиться."
    ns_semyon "А остальные?"
    $ ns_reveal_name('white')
    ns_white "Я попросила их придерживаться этого решения."
    "Я провёл левой ладонью по лицу."
    ns_semyon "То есть вы решили, что мне лучше ничего не знать?"
    $ ns_reveal_name('white')
    ns_white "Да."
    ns_white "Я считала, что так будет спокойнее для тебя."
    "Она посмотрела на моё запястье."
    $ ns_reveal_name('white')
    ns_white "Я ошиблась."
    "В домике стало тихо."
    "Я слышал, как за открытым окном стрекотали насекомые."
    ns_semyon "Знаете, мне сейчас совершенно не нужно, чтобы вы за одну ночь рассказали всю историю своего мира."
    "Белая внимательно слушала."
    ns_semyon "Я даже половину услышанного ещё не переварил."
    "Я положил левую руку на стол."
    ns_semyon "Но перестаньте, пожалуйста, решать за меня, что я способен выдержать, а что нет."
    "Белая выпрямилась."
    ns_semyon "Если вы знаете, что здесь может происходить что-то подобное, скажите мне."
    ns_semyon "Если не знаете — так и скажите."
    ns_semyon "Я переживу отсутствие ответа."
    "Я посмотрел на остальных."
    ns_semyon "Только не нужно делать вид, что всё нормально, когда это не так."
    $ ns_reveal_name('white')
    ns_white "Согласна."
    "Она произнесла это без попытки оправдаться."
    $ ns_reveal_name('white')
    ns_white "В дальнейшем сведения, от которых зависит твоя безопасность, ты будешь получать вместе с остальными."
    "Я помолчал."
    ns_semyon "Хорошо."
    "9S отодвинул свободный стул и сел неподалёку."
    $ ns_reveal_name('nines')
    ns_nines "Семён…"
    "Я повернулся к нему."
    "Он некоторое время смотрел на собственные руки."
    $ ns_reveal_name('nines')
    ns_nines "Помнишь, вчера вечером ты принёс пластинку и попросил меня посмотреть?"
    ns_semyon "Помню."
    $ ns_reveal_name('nines')
    ns_nines "И мы вместе решили показать её Белой."
    ns_semyon "Да."
    "Девятка поднял голову."
    $ ns_reveal_name('nines')
    ns_nines "Я тогда действительно не знал, что это за деталь."
    ns_nines "И сейчас не знаю, почему ты оказался в городе."
    "Он помолчал."
    $ ns_reveal_name('nines')
    ns_nines "Но о том, кто я, мог сказать раньше."
    ns_semyon "Мог."
    $ ns_reveal_name('nines')
    ns_nines "Прости."
    "Я отвёл взгляд к окну."
    "Мне хотелось сразу ответить, что всё нормально."
    "Что я понимаю его и совершенно не обижаюсь."
    "Однако сейчас это было бы неправдой."
    ns_semyon "Девятка, мне нужно время."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    "Он больше не пытался ничего объяснить."
    "И, пожалуй, именно за это я был ему сейчас благодарен."
    "Белая посмотрела на 9S."
    $ ns_reveal_name('white')
    ns_white "Помимо самого узла, удалось обнаружить что-нибудь ещё?"
    "Девятка повернулся к ней."
    $ ns_reveal_name('nines')
    ns_nines "Там была старая запись."
    ns_nines "Название лагеря и имя Семёна."
    "Белая нахмурилась."
    $ ns_reveal_name('white')
    ns_white "Удалось сохранить?"
label ns_ed_3_05094:
    pass
    if not (ns_edition_flags.get('day3_save_record', -1) == 0):
        jump ns_ed_3_05106
    "9S достал из внутреннего кармана куртки небольшой прибор."
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Она здесь."
    ns_nines "После сохранения я её не открывал."
    "Он положил прибор перед собой, не включая экран."
    ns_semyon "Значит, там действительно что-то обо мне?"
    $ ns_reveal_name('nines')
    ns_nines "По крайней мере, мы видели твоё имя."
    ns_nines "Что именно содержится в записи, ещё предстоит выяснить."
    "Белая посмотрела на меня."
    $ ns_reveal_name('white')
    ns_white "Предлагаю открыть её завтра."
    ns_white "Вместе."
    ns_semyon "При мне?"
    $ ns_reveal_name('white')
    ns_white "Разумеется."
    "Девятка убрал прибор обратно в карман."
    $ ns_reveal_name('nines')
    ns_nines "Тогда до завтра открывать не буду."
    jump ns_ed_3_05117
label ns_ed_3_05106:
    pass
    if not (ns_edition_flags.get('day3_save_record', -1) == 1):
        jump ns_ed_3_05117
    "9S покачал головой."
    $ ns_reveal_name('nines')
    ns_nines "Нет."
    ns_nines "Мы решили не задерживаться."
    ns_semyon "Это я попросил отключить всё сразу."
    "Белая повернулась ко мне."
    $ ns_reveal_name('white')
    ns_white "В тех обстоятельствах это было вполне обоснованное решение."
    "Девятка достал небольшой прибор."
    $ ns_reveal_name('nines')
    ns_nines "Здесь остались только короткие сигналы и запросы, которые я успел зафиксировать до обнаружения записи."
    ns_nines "Самой записи нет."
    $ ns_reveal_name('white')
    ns_white "Завтра посмотрим то, что сохранилось."
    ns_white "Вместе с Семёном."
    "Я согласился."
    "9S убрал прибор обратно в карман."
label ns_ed_3_05117:
    pass
    "Белая взяла со стола чистый лист бумаги."
    $ ns_reveal_name('white')
    ns_white "К утру подготовлю общую схему."
    ns_white "Отмечу на ней место утренней находки, закрытый обход, обычную аллею и участок, где вы вернулись."
    "Она положила рядом карандаш."
    $ ns_reveal_name('white')
    ns_white "После завтрака соберёмся и спокойно поговорим."
    ns_white "Отдельно разберём то, что знаем наверняка, и то, что пока остаётся предположением."
    ns_semyon "И про ваш мир тоже?"
    $ ns_reveal_name('white')
    ns_white "Да."
    ns_white "Расскажу то, что смогу объяснить."
    "Я посмотрел на чистый лист."
    ns_semyon "Хорошо."
    ns_semyon "Только давайте сегодня уже закончим."
    "Белая отложила карандаш."
    $ ns_reveal_name('white')
    ns_white "Конечно."
    "2B отступила к двери."
    $ ns_reveal_name('twob')
    ns_twob "Я переоденусь и вернусь к дежурным."
    ns_twob "Если что-то изменится, сразу сообщу."
    $ ns_reveal_name('white')
    ns_white "Спасибо."
    "Она вышла первой."
label ns_ed_3_05132:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_05135
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_a2 automata_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Я с ней."
    ns_a2 "Помогу закрыть подход со стороны развилки."
    "Она попрощалась с нами и догнала 2B на крыльце."
    jump ns_ed_3_05147
label ns_ed_3_05135:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_05139
    show expression 'ns_ed_a2 automata_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo automata_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Я домой забегу, а потом на площади немного посижу."
    ns_sixo "Если захочешь — подходи."
    ns_sixo "Я на освещённой скамейке буду."
    ns_semyon "Хорошо."
    ns_semyon "Мы с Девяткой тоже скоро пойдём."
    "Она кивнула, попрощалась и вышла."
    jump ns_ed_3_05147
label ns_ed_3_05139:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_05143
    show expression 'ns_ed_a2 automata_idle_neutral' as ns_d1_a2 at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo automata_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone automata_idle_neutral' as ns_d1_twentyone at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Я ещё карточки у мастерской уберу."
    ns_twentyone "Там под навесом осталось немного."
    ns_semyon "До завтра."
    "21O попрощалась и направилась к выходу."
    jump ns_ed_3_05147
label ns_ed_3_05143:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_05147
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola automata_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Мне гитару из медпункта забрать."
    ns_devola "После концерта там оставила."
    ns_devola "Спокойной ночи, Семён."
    ns_semyon "Спокойной."
    "Девола вышла, тихо прикрыв за собой дверь."
label ns_ed_3_05147:
    pass
    stop music fadeout 2
    "Я поднялся со стула."
    "Ноги всё ещё казались тяжёлыми, но сидеть здесь дальше мне совершенно не хотелось."
    "Белая тоже встала."
    show expression 'ns_ed_devola automata_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Если тебе сейчас не хочется возвращаться в свой домик, можем устроить тебя в другом месте."
    "Я посмотрел на 9S."
    "Он не произнёс ни слова."
    "Мне потребовалось несколько секунд, чтобы принять решение."
    ns_semyon "Нет."
    ns_semyon "Я останусь у себя."
    "Белая слегка наклонила голову."
    $ ns_reveal_name('white')
    ns_white "Хорошо."
    "Девятка поднялся со стула."
    show expression 'ns_ed_devola automata_idle_neutral' as ns_d1_devola at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Пойдём вместе?"
    ns_semyon "Да."
    "Он направился к двери, но я окликнул его."
    ns_semyon "Девятка."
    "9S остановился."
    $ ns_reveal_name('nines')
    ns_nines "Что?"
    "Я посмотрел на перевязанное запястье."
    ns_semyon "Давай сегодня свет сразу выключать не будем."
    "Он несколько секунд смотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Оставим включённым."
    "Попола подошла к шкафу и вернула аптечку на место."
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_white
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola automata_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Если повязка испачкается или начнёт мешать, завтра приходи в медпункт."
    ns_semyon "Спасибо."
    "Я повернулся к Белой."
    ns_semyon "Тогда до утра."
    show expression 'ns_ed_popola automata_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_white automata_idle_neutral' as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "До утра, Семён."
    "Она не стала меня задерживать."
    "Я подошёл к двери, которую Девятка уже открыл, и переступил порог."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "На крыльце было прохладно."
    "Я опёрся левой рукой на перила и глубоко вдохнул ночной воздух."
    "Несколько минут простоял так, прислушиваясь к звукам лагеря."
    "Из домика за моей спиной падал тёплый свет настольной лампы."
    "Впервые за эти дни я получил ответы на некоторые свои вопросы."
    "Вот только теперь предстояло научиться с этими ответами жить."
    if ns_edition_route == 0:
        jump ns_ed_3_05186
    elif ns_edition_route == 1:
        jump ns_ed_3_05256
    elif ns_edition_route == 2:
        jump ns_ed_3_05310
    elif ns_edition_route == 3:
        jump ns_ed_3_05371
    elif ns_edition_route == 4:
        jump ns_ed_3_05438
    elif ns_edition_route == 5:
        jump ns_ed_3_05508
    elif ns_edition_route == 6:
        jump ns_ed_3_05564
    elif ns_edition_route == 7:
        jump ns_ed_3_05630
    jump ns_ed_3_05185
