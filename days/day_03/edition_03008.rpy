# -*- coding: utf-8 -*-
label ns_ed_3_03008:
    pass
    $ save_name = "D3-04A — Вечер всё-таки начался"
    $ ns_d1_scene_name = "D3-04A — Вечер всё-таки начался"
    $ ns_v611_scene = "D3-04A"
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
    $ ns_play_music('reflection_on_water', fadein=1.5)
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "После дневных дел я ещё немного посидел в тени, а с сигналом горна отправился ужинать."
    "Поев, я отнёс поднос и вышел из столовой."
    "На крыльце уже не было той толпы, которая обычно собиралась здесь перед ужином."
    "Пионеры небольшими группами расходились по лагерю, обсуждая предстоящие чтения."
    "Я спустился по ступенькам и направился к эстраде."
    "Сегодняшний вечер обещал оказаться довольно насыщенным."
    "Хотя после всех этих скамеек, стульев и проводов мне больше всего хотелось наконец увидеть результат нашей работы."
    hide ns_ed_frame
    $ ns_background('ext_path_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "По дороге я заглянул под навес мастерской."
    "Там стояли два длинных стола."
    "На одном были разложены книги, выбранные для чтения вслух."
    "Между страницами некоторых из них виднелись бумажные закладки."
    "На втором лежали остальные книги и небольшие карточки с названиями произведений."
    "Несколько пионеров уже успели собраться возле столов."
    "Кто-то рассматривал обложки, кто-то листал книги, а одна девушка переписывала название понравившегося рассказа себе в блокнот."
    "21O стояла рядом и объясняла, какие книги можно будет взять после мероприятия."
    "Заметив меня, она отложила журнал."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Добрый вечер, Семён."
    ns_semyon "Добрый."
    ns_semyon "Уже читателей набираешь?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Понемногу."
    ns_twentyone "Решили оставить оба стола здесь, чтобы возле эстрады не собиралась лишняя толпа."
    "Она указала на пионеров, рассматривавших книги."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Участники будут брать отсюда только то, что собираются читать."
    ns_twentyone "Остальные книги останутся под навесом."
    ns_semyon "И возвращать сюда же?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Именно."
label ns_ed_3_03033:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_03042
    "Я заметил два знакомых тома."
    "Первый, с потёртым уголком, лежал среди книг для выступающих, а второй уже рассматривала одна из пионерок."
    "21O проследила за моим взглядом."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Твоя первая стопка оказалась весьма востребованной."
    ns_semyon "Даже второй том?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Особенно второй."
    ns_twentyone "Его уже несколько человек хотели взять."
    ns_semyon "Значит, не зря оба принесли."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Совершенно не зря."
label ns_ed_3_03042:
    pass
    "Со стороны эстрады подошёл пионер с книгой в руках."
    ns_edition_voice_2 "21O, мне после выступления её сразу сюда принести?"
    "Девушка посмотрела на обложку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да, пожалуйста."
    ns_twentyone "Положишь на первый стол."
    "Парень поблагодарил её и отправился обратно."
    ns_semyon "Ладно."
    ns_semyon "Пойду занимать зрительское место, пока их все не разобрали."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Иди."
    ns_twentyone "Скоро начнём."
    "Попрощавшись с ней, я вышел из-под навеса."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_dusk', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Возле сцены уже собралось довольно много людей."
    "Первые ряды практически полностью заняли, однако дальше ещё оставались свободные места."
    "Дополнительные стулья расставили по краям зрительских рядов, не загромождая дорожку к ступенькам."
    "Я направился именно по тому проходу, который мы утром проверяли вместе с 2B."
    "Теперь здесь можно было спокойно пройти, даже когда навстречу двигались другие люди."
    "Провод лежал вдоль стены и под ноги не попадался."
    "Вот теперь совсем другое дело."
    "Возле боковой части сцены я заметил 2B."
    "Она разговаривала с двумя пионерами, указывая на свободные места в дальнем ряду."
    "Когда они ушли, девушка обратила внимание на меня."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Семён, добрый вечер."
    ns_semyon "Добрый."
    ns_semyon "Смотрю, всё-таки удалось организовать зрительские места без полосы препятствий."
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Всё готово."
    ns_semyon "Значит, официально заканчиваю карьеру специалиста по расстановке мебели."
    $ ns_reveal_name('twob')
    ns_twob "До следующего стула?"
    ns_semyon "Хотя бы до завтра."
    "Она улыбнулась и отступила, пропуская меня к рядам."
    "Со стороны сцены донёсся короткий звук микрофона."
    "2B повернулась на него."
    $ ns_reveal_name('twob')
    ns_twob "Начинаем."
    ns_twob "Занимай место."
    ns_semyon "Наконец-то."
    "Я направился к зрительским рядам и устроился на свободной скамейке."
label ns_ed_3_03074:
    pass
    if not (ns_edition_flags.get('day3_sixo_rest', -1) == 0):
        jump ns_ed_3_03076
    "Я оставил рядом свободное место и время от времени поглядывал на вход с аллеи: обещал ведь постараться."
label ns_ed_3_03076:
    pass
    "На сцену поднялась 21O."
    "В руках она держала тонкую папку с листами."
    "Дождавшись, пока собравшиеся закончат разговаривать, девушка придвинулась к микрофону."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Добрый вечер."
    ns_twentyone "Сегодня мы начнём с небольших литературных чтений, после которых перейдём к музыкальной части."
    "Кто-то из зрителей захлопал в ладоши, и остальные тут же присоединились."
    "21O улыбнулась и продолжила."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Произведения выбирали сами участники."
    ns_twentyone "Если вам что-нибудь понравится, после выступлений можете подойти к столам с книгами под навесом мастерской."
    "Она открыла папку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Итак, начнём."
    "Первой выступала девушка, которая принесла небольшой сборник стихотворений."
    "Поначалу она заметно волновалась и несколько раз поправляла положение книги перед микрофоном."
    "Однако уже после первых строк её голос стал увереннее."
    "Следом выступил парень с коротким юмористическим рассказом."
    "Особенно удачно ему получилось изобразить разговор двух соседей, которые никак не могли договориться, кому принадлежит яблоня, выросшая между их участками."
    "Даже 21O, наблюдавшая за выступлением сбоку от сцены, несколько раз улыбнулась."
    show expression 'ns_ed_twentyone pioneer_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я устроился поудобнее."
    "Всё-таки неплохую идею они придумали."
    "Каждый приносил то, что нравилось именно ему, и благодаря этому выступления совершенно не походили друг на друга."
label ns_ed_3_03096:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_03102
    "Когда 21O объявила следующего участника, я уже знал, с какой книгой тот выйдет."
    "9S поднялся на сцену и раскрыл «Чёрного слона» на отмеченной странице."
    "Ну что, Девятка."
    "Теперь уже перед всем лагерем."
    "Я приготовился слушать."
    "На этот раз мне ничто не мешало дослушать отрывок целиком."
    jump ns_ed_3_03109
label ns_ed_3_03102:
    pass
    if not (True):
        jump ns_ed_3_03109
    "Когда 21O объявила следующего участника, на сцену поднялся 9S с книгой в руках."
    "Я удивлённо посмотрел на него."
    "Интересно, что он выбрал для чтения?"
    "Он раскрыл книгу возле микрофона и представил рассказ под названием «Чёрный слон»."
    "Я невольно заинтересовался."
    "Не каждый день услышишь историю о слоне, который пришёл на железнодорожную станцию ждать поезд."
label ns_ed_3_03109:
    pass
    "К концу отрывка зрители заметно оживились."
    "Когда 9S дочитал последние строки о смотрителе станции, отправившемся вслед за своим необычным посетителем, кто-то из первых рядов даже поинтересовался продолжением."
    ns_edition_voice_2 "А они до станции-то добрались?"
    "9S посмотрел на оставшиеся страницы."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Это уже в следующей части."
    "Из зрительских рядов послышались разочарованные возгласы."
    "Он рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Рассказ довольно длинный."
    ns_nines "Если целиком читать, до музыки сегодня не доберёмся."
    "Зрители зааплодировали."
    "Я тоже захлопал в ладоши."
    "Девятка закрыл книгу, придерживая закладку, и спустился со сцены."
label ns_ed_3_03121:
    pass
    if not (ns_edition_flags.get('day3_nines_reading', -1) == 0):
        jump ns_ed_3_03131
    "Заметив меня, 9S подошёл к моей скамейке."
    $ ns_reveal_name('nines')
    ns_nines "Ну как?"
    "Я подвинулся, освобождая ему место."
    ns_semyon "По-моему, отлично."
    ns_semyon "В конце теперь медленнее прочитал."
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Учёл замечание 21O."
    "Он сел рядом и положил книгу себе на колени."
    ns_semyon "Только продолжение всё равно вместе читаем."
    $ ns_reveal_name('nines')
    ns_nines "Конечно!"
    "Мы повернулись к сцене, где уже готовился следующий участник."
    jump ns_ed_3_03135
label ns_ed_3_03131:
    pass
    if not (True):
        jump ns_ed_3_03135
    "9S отошёл к боковой части площадки, держа книгу в руках."
    "21O поблагодарила его и пригласила на сцену следующего участника."
    "Я проводил Девятку взглядом, после чего снова повернулся к микрофону."
label ns_ed_3_03135:
    pass
    "Последним произведением оказался небольшой рассказ, который прочитала сама 21O."
    "Закончив, девушка закрыла книгу и посмотрела на зрителей."
    $ ns_reveal_name('twentyone')
    ns_twentyone "На этом литературную часть завершаем."
    ns_twentyone "Спасибо всем, кто сегодня выступал и слушал."
    "Раздались аплодисменты."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Сейчас сделаем небольшой перерыв, а затем начнётся музыкальная часть."
    "Она забрала книгу и папку со сцены."
    "Пионеры начали переговариваться."
    "Некоторые поднялись со своих мест, чтобы размяться или прогуляться до столов с книгами."
    "Я же решил пока никуда не уходить."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_dusk', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    "Солнце почти скрылось за деревьями."
    "Возле сцены включили освещение, и теперь на деревянные ступеньки падал мягкий жёлтый свет."
    "Я вытянул ноги, наблюдая за приготовлениями."
    "Вскоре со стороны аллеи показались две знакомые рыжеволосые девушки."
    "Девола несла через плечо гитарный чехол, а Попола шла рядом, что-то ей рассказывая."
    "Добравшись до края зрительских рядов, сёстры остановились."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ну что, готова?"
    "Девола поправила ремень чехла."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вроде бы."
    $ ns_reveal_name('popola')
    ns_popola "Тогда удачи."
    ns_popola "Я отсюда послушаю."
    "Она указала на свободное место среди зрителей."
    "Девола улыбнулась сестре."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Спасибо."
    "Попола направилась вдоль скамейки."
    "Когда девушка проходила мимо, я заметил небольшой пластырь на её колене."
label ns_ed_3_03160:
    pass
    if not (ns_edition_route != 7):
        jump ns_ed_3_03169
    ns_semyon "Попола, а что с коленом?"
    "Она остановилась и посмотрела на пластырь."
    $ ns_reveal_name('popola')
    ns_popola "На волейболе ободрала."
    ns_popola "Ничего серьёзного."
    ns_semyon "Удачно хоть сыграли?"
    "Она довольно улыбнулась."
    $ ns_reveal_name('popola')
    ns_popola "Две партии из трёх выиграли!"
    ns_semyon "Тогда поздравляю."
    $ ns_reveal_name('popola')
    ns_popola "Спасибо!"
label ns_ed_3_03169:
    pass
    "Попола устроилась на свободном месте среди слушателей и повернулась к сцене."
    "Девола тем временем подошла к ступенькам, сняла гитарный чехол с плеча и поставила его перед собой."
    "Придержав чехол одной рукой, она взялась за молнию."
    "Разговоры вокруг постепенно стихли."
    "Я выпрямился на скамейке и посмотрел на сцену."
    "Похоже, сейчас начнётся музыка."
    jump ns_ed_3_03176
