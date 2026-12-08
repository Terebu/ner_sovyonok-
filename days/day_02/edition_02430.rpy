# -*- coding: utf-8 -*-
label ns_ed_2_02430:
    pass
    $ save_name = "D2R2-03G — Пока свободны руки"
    $ ns_d1_scene_name = "D2R2-03G — Пока свободны руки"
    $ ns_v611_scene = "D2R2-03G"
    # Музыкальный акцент: Личная встреча с Деволой до вечернего исполнения.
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
    $ ns_edition_flags['day2_day2_meeting'] = 6
    $ ns_edition_route = 6
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "После обеда я решил прогуляться до домика сестёр."
    "Девола собиралась немного отдохнуть, а затем отправиться к эстраде."
    "Если она уже успела подняться с кровати, можно было составить ей компанию по дороге."
    "Вчера вечером я примерно запомнил, в какую сторону они с Пополой свернули, поэтому долго искать их домик не пришлось."
    "Вокруг стояла обычная лагерная тишина."
    "Где-то за деревьями переговаривались пионеры, а с дорожки доносились редкие шаги."
    "Солнце уже успело прогреть землю, и от нагретых сосновых стволов тянуло приятным смолистым запахом."
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Пройдя мимо нескольких жилых домиков, я заметил знакомую рыжую макушку."
    show ns_ed_cg ed2_d2_07_devola_path as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Девола как раз выходила на крыльцо с гитарным чехлом за плечом и небольшой сумкой в руках."
    "Придержав дверь ногой, она попыталась достать из кармана ключ, однако ремень гитарного чехла в этот момент начал сползать с плеча."
    "Девушка перехватила его локтем, но тогда сумка оказалась практически зажата между ней и дверью."
    "Я подошёл ближе."
    ns_semyon "Добрый день."
    ns_semyon "Помочь с транспортировкой музыкального имущества?"
    "Девола подняла голову."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "О!"
    ns_devola "Как удачно ты появился!"
    "Я придержал дверь и забрал у неё сумку."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_surprised',):
        show ns_ed_devola pioneer_idle_surprised as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола немного удивлённо посмотрела на меня, после чего наконец смогла освободить руку."
    ns_semyon "Что взять?"
    ns_semyon "Гитару или пока ограничимся этим?"
    "Девола посмотрела на гитарный чехол, затем на сумку в моих руках."
    $ ns_reveal_name('devola')
    ns_devola "Лучше гитару."
    ns_devola "Только осторожно, пожалуйста."
    "Я вернул ей сумку, после чего принял чехол обеими руками."
    ns_semyon "Как будто собственную несу."
    $ ns_reveal_name('devola')
    ns_devola "У тебя есть гитара?"
    ns_semyon "Нет."
    "Она несколько секунд смотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Очень обнадёживает."
    "Я рассмеялся и перекинул ремень через плечо."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Освободив руки, Девола наконец достала ключ и заперла дверь."
    "Затем поправила сумку, спустилась с крыльца и посмотрела на то, как я держу гитару."
    $ ns_reveal_name('devola')
    ns_devola "Ремень чуть повыше подтяни."
    ns_devola "А то по ногам будет бить."
    "Я попробовал сделать несколько шагов."
    "Чехол действительно неприятно задевал меня по бедру."
    "Пришлось снять его с плеча и немного укоротить ремень."
    ns_semyon "Так лучше?"
    "Девола оценила результат."
    $ ns_reveal_name('devola')
    ns_devola "Ага."
    ns_devola "Теперь можешь официально считаться моим помощником."
    ns_semyon "Надеюсь, должность оплачиваемая."
    "Она задумчиво посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Вчерашнего концерта недостаточно?"
    ns_semyon "Ладно."
    ns_semyon "Будем считать, что получил аванс."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола улыбнулась, и мы направились по дорожке в сторону эстрады."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я немного придерживал чехол рукой, чтобы тот не раскачивался при ходьбе."
    "На солнце ткань успела нагреться, а металлические застёжки слегка поблёскивали."
    "Иногда при движении внутри едва слышно отзыва́лись струны."
    "Девола шла рядом, время от времени поглядывая на свою сумку."
    ns_semyon "А там у тебя что?"
    "Она приподняла сумку."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Тетрадь с песнями, запасные струны и ещё кое-какие мелочи."
    ns_devola "Хочу сегодня немного перебрать репертуар."
    ns_semyon "Вы же вроде две песни выбрали?"
    $ ns_reveal_name('devola')
    ns_devola "Для выступления — да."
    ns_devola "Но не обязательно ведь весь день только их и играть."
    "Она немного расстегнула сумку и показала мне угол довольно толстой тетради."
    "Между страницами торчало несколько сложенных листочков."
    $ ns_reveal_name('devola')
    ns_devola "Здесь ещё кое-что есть."
    ns_devola "Некоторые песни давно хочу попробовать сыграть, но всё руки не доходят."
    ns_semyon "Судя по толщине тетради, не доходят уже довольно давно."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола негромко рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Ну, некоторые я уже выучила!"
    "Она застегнула сумку."
    $ ns_reveal_name('devola')
    ns_devola "Просто иногда начинаю играть одну песню, потом вспоминаю другую, переключаюсь на неё…"
    ns_devola "И в итоге первую так и не заканчиваю."
    ns_semyon "Знакомый подход к работе."
    $ ns_reveal_name('devola')
    ns_devola "Ты тоже играешь?"
    ns_semyon "Нет."
    ns_semyon "Просто умею начинать несколько дел одновременно и не заканчивать ни одного."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_teasing_sly_smile',):
        show ns_ed_devola pioneer_teasing_sly_smile as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола усмехнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Тогда нам с тобой противопоказано заниматься чем-нибудь вместе."
    "Я немного приподнял гитарный чехол."
    ns_semyon "Ну, пока хотя бы до эстрады дойти получается."
    $ ns_reveal_name('devola')
    ns_devola "Уже неплохо."
    "Мы продолжили путь."
    "Возле одного из поворотов пришлось немного отойти к краю дорожки, пропуская нескольких пионеров."
    "Я развернулся боком, чтобы никого случайно не задеть гитарой."
    "Когда они прошли, Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Слушай, а ты действительно никогда не пробовал играть?"
    ns_semyon "Когда-то пытался."
    ns_semyon "Даже несколько аккордов выучил."
    $ ns_reveal_name('devola')
    ns_devola "И почему бросил?"
    "Я посмотрел на собственные пальцы."
    ns_semyon "Пальцы болели, получалось отвратительно, а слушать собственное творчество было ещё тяжелее, чем играть."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "У меня тоже первое время пальцы болели."
    "Она протянула левую руку и показала кончики пальцев."
    $ ns_reveal_name('devola')
    ns_devola "Потом привыкаешь."
    "Я немного наклонился, рассматривая её руку."
    ns_semyon "И сколько времени на это понадобилось?"
    $ ns_reveal_name('devola')
    ns_devola "Не помню."
    ns_devola "Я тогда больше думала о том, как сыграть песню целиком, чем о пальцах."
    "Она убрала руку и задумчиво посмотрела на деревья."
    "Некоторое время мы шли молча."
    "Девола, похоже, действительно вспоминала первые попытки научиться играть."
    "По крайней мере, её голос стал немного тише, когда она продолжила."
    $ ns_reveal_name('devola')
    ns_devola "Особенно хотелось научиться играть так, чтобы можно было одновременно петь."
    ns_devola "А поначалу стоило мне открыть рот, как я сразу забывала, какой аккорд дальше."
    ns_semyon "Зато сейчас вполне прилично получается."
    "Девола повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "Вполне прилично?"
    "Я посмотрел на неё."
    ns_semyon "Хорошо."
    ns_semyon "Очень хорошо."
    $ ns_reveal_name('devola')
    ns_devola "Вот теперь другое дело."
    "Она довольно улыбнулась."
    "Я невольно улыбнулся в ответ."
    "Похоже, с музыкальной критикой здесь нужно было обращаться осторожно."
    "Впрочем, после вчерашнего вечера спорить с её оценкой я бы не стал."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "В какой-то момент ремень снова немного съехал с моего плеча."
    "Я остановился, поправил его и перехватил чехол поудобнее."
    "Девола, заметив, что я отстал, тоже остановилась."
    $ ns_reveal_name('devola')
    ns_devola "Тяжело?"
    ns_semyon "Нет."
    ns_semyon "Просто непривычно."
    ns_semyon "Обычно на плече у меня что-нибудь менее ценное."
    $ ns_reveal_name('devola')
    ns_devola "Например?"
    ns_semyon "Собственная сумка."
    ns_semyon "Её хотя бы не жалко случайно обо что-нибудь ударить."
    "Девола посмотрела на гитарный чехол."
    $ ns_reveal_name('devola')
    ns_devola "Если устанешь, скажи."
    ns_devola "Я сама понесу."
    ns_semyon "Да нормально всё."
    ns_semyon "Уже почти пришли."
    "Я поправил ремень ещё раз, и мы продолжили путь."
    "Вскоре между деревьями показалась крыша эстрады."
    "Девола посмотрела в её сторону, после чего немного замедлила шаг."
    $ ns_reveal_name('devola')
    ns_devola "Кстати, Семён."
    ns_semyon "М?"
    $ ns_reveal_name('devola')
    ns_devola "Ты вчера действительно просто музыку пришёл послушать?"
    "Вопрос показался мне немного странным."
    ns_semyon "Ну да."
    ns_semyon "Услышал гитару, вспомнил, что ты приглашала, и пришёл."
    $ ns_reveal_name('devola')
    ns_devola "А потом ведь мог уйти."
    ns_devola "Мы тебя с Пополой уже ни о чём не просили."
    "Я вспомнил, как вчера пересаживался на противоположную скамейку, помогая им проверить, насколько хорошо слышно голос."
    ns_semyon "А зачем уходить?"
    ns_semyon "Мне понравилось."
    "Девола немного помолчала."
    "Затем посмотрела на меня с улыбкой."
    $ ns_reveal_name('devola')
    ns_devola "Вот это мне как раз и понравилось."
    ns_semyon "Что именно?"
    $ ns_reveal_name('devola')
    ns_devola "Что ты остался."
    ns_devola "Не просто помог нам, сказал, что хорошо поём, и пошёл дальше."
    ns_devola "А действительно сидел и слушал."
    "Она немного покачала сумкой в руке."
    $ ns_reveal_name('devola')
    ns_devola "Попола тоже обрадовалась."
    ns_devola "Мы ведь обычно сами для себя играем."
    "Я посмотрел на дорожку перед собой."
    "Вчерашний вечер мне действительно запомнился."
    "Причём даже не столько отдельными песнями, сколько возможностью просто сидеть рядом с ними и ни о чём особенно не думать."
    "Никто никуда не торопился."
    "Можно было слушать музыку, смотреть на деревья и время от времени обмениваться парой слов."
    "Для лагеря, где мне постоянно находилось какое-нибудь занятие, это оказалось неожиданно приятным способом провести вечер."
    ns_semyon "Ну, если честно, я вчера вообще не собирался так долго гулять."
    ns_semyon "Просто уходить не хотелось."
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Значит, правильно сделали, что ещё несколько песен сыграли."
    ns_semyon "Определённо."
    "Она улыбнулась и немного прибавила шагу."
    hide ns_ed_frame
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Когда мы добрались до эстрады, на сцене ещё продолжались занятия."
    "Отсюда уже отчётливо доносились голоса пионеров."
    "Кто-то что-то объяснял, кто-то отвечал, а со стороны площадки временами раздавались отдельные хлопки."
    "Девола остановилась возле крайнего ряда скамеек и посмотрела на часы."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Рановато пришли."
    ns_semyon "Попола ещё играет?"
    $ ns_reveal_name('devola')
    ns_devola "Наверняка."
    ns_devola "Они только после обеда собирались начать."
    "Она осмотрела площадку."
    $ ns_reveal_name('devola')
    ns_devola "Ладно, пока найду место, где можно будет спокойно посидеть."
    "Девола направилась к скамейке, стоявшей в тени немного в стороне от сцены."
    "Я последовал за ней."
    "Поставив сумку на край скамейки, девушка проверила, не осталось ли на досках песка."
    "Затем провела ладонью по свободному участку сиденья."
    $ ns_reveal_name('devola')
    ns_devola "Вот сюда можешь положить."
    "Я снял гитарный чехол с плеча и осторожно уложил его вдоль скамейки."
    "Девола поправила ремень, чтобы тот не свисал на землю."
    "После этого немного сдвинула чехол ближе к себе, освобождая место."
    $ ns_reveal_name('devola')
    ns_devola "Всё."
    ns_devola "Доставлено в целости и сохранности."
    "Я размял плечо."
    ns_semyon "Благодарю за доверие."
    "Девола открыла сумку, достала тетрадь и принялась перелистывать страницы."
    "Я сел рядом и посмотрел на раскрытые записи."
    "Некоторые строки были зачёркнуты, возле других имелись небольшие пометки карандашом."
    ns_semyon "Это всё песни?"
    $ ns_reveal_name('devola')
    ns_devola "В основном."
    ns_devola "Вот, например…"
    "Она остановилась на одной из страниц."
    "Возле нескольких строчек текста были записаны аккорды, а чуть ниже виднелось довольно большое свободное пространство."
    $ ns_reveal_name('devola')
    ns_devola "Эту давно хочу нормально сыграть."
    ns_devola "Только пока не решила, каким сделать вступление."
    "Она несколько раз прочитала собственные записи и тихонько напела небольшой фрагмент."
    "Затем остановилась и снова посмотрела в тетрадь."
    $ ns_reveal_name('devola')
    ns_devola "Нет."
    ns_devola "Здесь лучше немного иначе."
    "Она достала карандаш из сумки и исправила одну из пометок."
    "Я дождался, пока она закончит."
    ns_semyon "Это вы сегодня будете играть?"
    $ ns_reveal_name('devola')
    ns_devola "Нет."
    ns_devola "Эту я пока сама разучиваю."
    "Она посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Хочется попробовать что-нибудь немного другое."
    ns_devola "Не такое, как мы обычно с Пополой исполняем."
    ns_semyon "А что именно?"
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_serious',):
        show ns_ed_devola pioneer_idle_serious as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола задумалась."
    $ ns_reveal_name('devola')
    ns_devola "Пока сама не знаю."
    ns_devola "Наверное, сначала нужно понять, как она вообще будет звучать."
    "Она ещё раз посмотрела на страницу."
    $ ns_reveal_name('devola')
    ns_devola "Если получится, сыграю тебе как-нибудь."
    ns_devola "После репетиции или в другой день, когда оба будем свободны."
    ns_semyon "Давай."
    ns_semyon "Интересно будет послушать."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола довольно улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Только учти, она пока не готова."
    ns_semyon "Ничего страшного."
    ns_semyon "Вчера вы один припев дважды сыграли, а я не жаловался."
    "Она рассмеялась."
    $ ns_reveal_name('devola')
    ns_devola "Тогда у меня появился повод её наконец закончить."
    "Девушка заложила нужную страницу небольшим листочком и закрыла тетрадь."
    "Я посмотрел на часы."
    "До трёх оставалось всего несколько минут."
    "Со стороны аллеи уже доносились голоса приближавшихся пионеров."
    ns_semyon "Ну что, скоро здесь скамейки двигать начнут."
    "Девола посмотрела на лежавшую рядом гитару."
    $ ns_reveal_name('devola')
    ns_devola "Тогда хорошо, что мы не возле самой сцены устроились."
    "Она взяла сумку и поставила её рядом с чехлом."
    $ ns_reveal_name('devola')
    ns_devola "Пока здесь побуду."
    ns_devola "Почитаю записи, а когда Попола придёт, решим, где репетировать."
    "Я ещё раз посмотрел на скамейку."
    "Гитара лежала в тени, сумка находилась рядом, а сама Девола оставалась возле своих вещей."
    "Проход к сцене они не загораживали."
    ns_semyon "Ну, тогда музыкальное имущество передано владельцу."
    ns_semyon "Моя работа окончена."
    "Девола подняла голову."
    $ ns_reveal_name('devola')
    ns_devola "Спасибо, Семён."
    ns_devola "И за гитару, и за компанию."
    ns_semyon "Обращайся."
    "Я поднялся со скамейки."
    "Девола открыла тетрадь на отмеченной странице и, прежде чем вернуться к своим записям, посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "А песню я тебе всё-таки сыграю."
    ns_devola "Когда доделаю."
    ns_semyon "Хорошо."
    ns_semyon "Торопить не буду."
    "Она улыбнулась и принялась что-то дописывать в тетради."
    "Я же отошёл к соседнему ряду скамеек, где было достаточно места, чтобы дождаться остальных."
    "Усевшись с краю, я вытянул ноги и посмотрел в сторону сцены."
    "Наконец-то можно было немного передохнуть."
    "Из-за спины донеслось тихое напевание."
    "Я повернул голову."
    "Девола, склонившись над тетрадью, пробовала очередной вариант мелодии."
    "Послушав несколько секунд, я улыбнулся и снова повернулся к площадке."
    "Мешать ей пока не хотелось."
    jump ns_ed_2_02859
