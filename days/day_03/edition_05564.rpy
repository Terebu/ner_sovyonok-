# -*- coding: utf-8 -*-
label ns_ed_3_05564:
    pass
    $ save_name = "D3-07G — Это всё ещё была её песня"
    $ ns_d1_scene_name = "D3-07G — Это всё ещё была её песня"
    $ ns_v611_scene = "D3-07G"
    # Музыкальный акцент: Девола и её песня после событий: оставить паузу, не повторять выступление автоматически.
    stop music fadeout 2.0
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
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Я убрал правую руку с перил и спустился с крыльца."
    "Девятка прикрыл за собой дверь и догнал меня возле дорожки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Домой?"
    ns_semyon "Да."
    ns_semyon "Только давай через медпункт пройдём."
    ns_semyon "Хочу кое-кого увидеть."
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы направились по освещённой аллее."
    "Возле медпункта ещё горел свет."
    "Подойдя ближе, я заметил знакомую рыжеволосую девушку."
    hide ns_ed_frame
    $ ns_background('ext_aidpost_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Девола сидела на скамейке возле крыльца."
    "Рядом с ней стоял гитарный чехол."
    "Когда мы подошли, девушка как раз расстегнула его внешний карман и достала оттуда сложенный лист бумаги."
    ns_semyon "Девола?"
    "Она подняла голову."
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Семён?"
    ns_devola "Уже от Белой?"
    ns_semyon "Да."
    "Я остановился возле скамейки."
    ns_semyon "Можно сесть?"
    $ ns_reveal_name('devola')
    ns_devola "Конечно."
    "Она переставила чехол ближе к своим ногам, освобождая место."
    "Я посмотрел на Девятку."
    ns_semyon "Подождёшь?"
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Я возле крыльца буду."
    "Он отошёл к ступенькам, а я сел рядом с Деволой."
    "Она развернула лист, и в свете фонаря я разглядел знакомое название."
    "«У реки»."
    "Возле места, где должна была вступить Попола, по-прежнему стояла нарисованная карандашом стрелка."
    "Я наклонился немного ближе."
    ns_semyon "Всё ещё над ней работаешь?"
    $ ns_reveal_name('devola')
    ns_devola "Хотела отметить, что вечером получилось лучше всего."
    ns_devola "Пока не забыла."
    "Она достала карандаш из кармана чехла."
    "Я некоторое время наблюдал за тем, как девушка перечитывает собственные пометки."
    "Ещё днём мы сидели практически на этом же месте."
    "Она играла, останавливалась, исправляла что-нибудь в тексте и пробовала снова."
    "Мы смеялись над тем, как мне вместо весны послышалось весло."
    "А вечером она вышла на сцену и исполнила песню самостоятельно."
    "Тогда мне даже в голову не могло прийти, что у человека, сидящего рядом со мной, может быть настолько необычное прошлое."
    ns_semyon "Девола, можно тебя кое о чём спросить?"
    "Она отложила карандаш."
    $ ns_reveal_name('devola')
    ns_devola "Спрашивай."
    "Я немного помедлил."
    ns_semyon "Вот всё это…"
    ns_semyon "Как мы сегодня сидели здесь, разговаривали, смеялись."
    ns_semyon "Что из этого было настоящим?"
    "Девола не сразу ответила."
    "Она разгладила пальцами сгиб на бумаге и указала на карандашную стрелку."
    $ ns_reveal_name('devola')
    ns_devola "Помнишь, я никак не могла вовремя вступить после первых двух строк?"
    ns_semyon "Помню."
    $ ns_reveal_name('devola')
    ns_devola "Так вот, я действительно боялась, что вечером снова остановлюсь на этом месте."
    ns_devola "И действительно обрадовалась, когда получилось."
    "Она повернула лист ко мне."
    $ ns_reveal_name('devola')
    ns_devola "А ещё мне было приятно, что ты пришёл послушать."
    "Я посмотрел на бумагу."
    "На ней остались зачёркнутые пометки, стрелка и подчёркнутое слово «весной»."
    "Всё то, что появилось здесь во время нашей дневной репетиции."
    ns_semyon "Понятно…"
    "Девола не стала спрашивать, достаточно ли мне такого ответа."
    "Она снова взяла карандаш и сделала небольшую пометку возле последней строки песни."
    "Я остался сидеть рядом."
    "Странно, но сейчас мне было приятно даже просто слышать, как карандаш шуршит по бумаге."
    "Наверное, можно было придумать ещё десяток вопросов."
    "Спросить, давно ли она научилась играть на гитаре, где написала эту песню и почему вообще решила заниматься музыкой."
    "Однако сейчас мне уже совершенно не хотелось превращать наш разговор в очередной допрос."
    "Девола закончила запись, сложила лист по прежнему сгибу и убрала его обратно во внешний карман чехла."
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "Остальное завтра."
    "Я посмотрел на Девятку, который всё ещё ждал возле крыльца."
    ns_semyon "Мне тоже пора."
    "Я поднялся со скамейки, придерживая перевязанное запястье."
    ns_semyon "Спокойной ночи, Девола."
    $ ns_reveal_name('devola')
    ns_devola "Спокойной ночи, Семён."
    "Она улыбнулась и потянулась за гитарным чехлом."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я подошёл к Девятке."
    $ ns_reveal_name('nines')
    ns_nines "Пойдём?"
    ns_semyon "Да."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    "Мы вернулись на основную аллею."
    "Я всё ещё не знал, как теперь относиться ко многому из того, что произошло за последние три дня."
    "Но песня, над которой Девола сегодня так старательно работала, оставалась её песней."
    "И мне по-прежнему нравилось, как она её исполнила."
    jump ns_ed_3_05693
    jump ns_ed_3_05630
