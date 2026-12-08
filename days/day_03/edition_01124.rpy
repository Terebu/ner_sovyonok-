# -*- coding: utf-8 -*-
label ns_ed_3_01124:
    pass
    $ save_name = "D3-03B-1 — С самого начала"
    $ ns_d1_scene_name = "D3-03B-1 — С самого начала"
    $ ns_v611_scene = "D3-03B-1"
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
    $ ns_edition_flags['day3_nines_reading'] = 0
    ns_semyon "Сейчас подойду."
    ns_semyon "Только сначала найду, кому стулья передать."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Я пока подготовлюсь."
    "Девятка направился к ступенькам, а я подошёл к пионеру возле стены."
    ns_semyon "Слушай, ты уже закончил?"
    "Парень посмотрел на пустую коробку, которую только что поставил."
    ns_edition_voice_2 "Да."
    ns_edition_voice_2 "А что?"
    "Я указал на два оставшихся стула."
    ns_semyon "Можешь помочь перенести их к дальнему ряду?"
    ns_semyon "Там специально место оставили."
    ns_semyon "Хотел успеть послушать, как 9S читать будет."
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Парень посмотрел на сцену."
    ns_edition_voice_2 "А, давай."
    ns_edition_voice_2 "Мне всё равно в ту сторону."
    "Он подошёл к стульям и взял первый за спинку."
    "Я показал ему свободное место возле крайней скамейки."
    ns_semyon "Только поставь так, чтобы сбоку проход остался."
    ns_edition_voice_2 "Понял."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я проводил его до зрительских рядов."
    "Парень поставил стул именно там, где я показал, и немного отодвинул его от скамейки."
    ns_semyon "Вот, отлично."
    ns_semyon "Спасибо."
    ns_edition_voice_2 "Не за что."
    ns_edition_voice_2 "Сейчас второй принесу."
    "Он направился обратно, а я выбрал свободное место среди слушателей."
    "Пока устраивался на скамейке, парень успел перенести второй стул и поставить его рядом с первым."
    "Ну вот."
    "Можно было спокойно слушать."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "На сцену поднялся Девятка."
    "Он остановился возле микрофона, положил раскрытую книгу на приготовленный столик и посмотрел на собравшихся."
    "Заметив меня среди слушателей, улыбнулся."
    "Я помахал ему рукой."
    "21O, стоявшая возле ступенек, дождалась, пока остальные перестанут разговаривать."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Можешь начинать."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_thoughtful',):
        show ns_ed_nines pioneer_reading_thoughtful as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка посмотрел в книгу, немного наклонился к микрофону."
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.28)
    show ns_ed_nines pioneer_reading_thoughtful as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Рассказ называется «Чёрный слон»."
    "Из колонки донёсся его голос."
    "Даже с моего места слышно было хорошо."
    "Похоже, все утренние приключения с проводом оказались не напрасными."
    "Он придвинул книгу ближе и начал читать."
    $ ns_reveal_name('nines')
    ns_nines "«Каждый четверг смотритель маленькой станции выставлял возле платформы ведро воды. Пассажиры считали, что оно предназначалось для собаки, хотя собаки на станции никогда не было»."
    "Поначалу Девятка читал довольно сдержанно, почти не отрывая взгляда от страниц."
    "Слова произносил отчётливо, словно боялся, что кто-нибудь из слушателей пропустит важную деталь."
    "Я устроился поудобнее."
    "Начало мне уже было знакомо."
    "Вчера, когда Девятка читал этот рассказ у нас в домике, я так и не узнал, зачем слону понадобился поезд."
    "Теперь появилась возможность выяснить."
    "Когда в рассказе появился сам слон, кто-то из сидевших впереди пионеров негромко хмыкнул."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка поднял глаза от книги и улыбнулся, после чего продолжил чтение."
    "Постепенно голос его стал звучать свободнее."
    play sound "mods/Nier sovyonok/audio/stock/page_turn.ogg" noloop volume 0.55000000
    "Дойдя до разговора смотрителя со слоном, он перевернул страницу."
    $ ns_reveal_name('nines')
    ns_nines "«Смотритель принёс из будки старое расписание. Он разложил его на скамейке и долго объяснял своему посетителю, что четверговый поезд больше не ходит»."
    "Одна из сидевших впереди девушек тихо засмеялась."
    "Я тоже улыбнулся."
    "Представить себе человека, совершенно серьёзно объясняющего слону изменения в расписании железнодорожного транспорта, было довольно легко."
    "Особенно после вчерашнего дня."
    $ ns_reveal_name('nines')
    ns_nines "«Слон выслушал объяснение, поднялся и направился вдоль платформы. Смотритель решил, что тот наконец понял его, однако через несколько минут слон вернулся, держа хоботом табличку с названием соседней станции»."
    "Я невольно подался вперёд."
    "Так, похоже, слон оказался значительно предприимчивее, чем я предполагал."
    "Девятка ненадолго задержался на следующем абзаце, словно сам хотел узнать, что произойдёт дальше."
    $ ns_reveal_name('nines')
    ns_nines "«До соседней станции было семь километров. Смотритель посмотрел на табличку, затем на слона и впервые за двадцать лет задумался, не проще ли ему самому отправиться туда пешком»."
    "Он сделал небольшую паузу."
    "На площадке стало удивительно тихо."
    "Даже ребята, которые до этого негромко переговаривались, теперь смотрели на сцену."
    $ ns_reveal_name('nines')
    ns_nines "«Он запер будку, повесил на дверь объявление о временном отсутствии и отправился вслед за слоном. Ведро осталось на платформе»."
    "Девятка закончил читать и поднял голову."
    "Несколько человек зааплодировали."
    "Я тоже захлопал в ладоши."
    ns_edition_voice_3 "А дальше что?"
    "Девятка посмотрел на оставшиеся страницы."
    $ ns_reveal_name('nines')
    ns_nines "Дальше ещё довольно много."
    ns_nines "На сегодня я только этот отрывок выбрал."
    ns_edition_voice_3 "Жаль."
    ns_edition_voice_3 "Интересно же, куда они пошли!"
    "Он улыбнулся."
    "Я посмотрел на девушку."
    "Вот и ещё один человек, которому теперь предстоит ждать продолжения."
    "21O подошла к ступенькам."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо получилось."
    ns_twentyone "Только в последнем абзаце можешь читать чуть медленнее."
    ns_twentyone "Там несколько действий подряд."
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Спасибо."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Он вложил закладку между страницами, закрыл книгу и спустился со сцены."
    "Я поднялся со скамейки и направился ему навстречу."
    ns_semyon "Ну вот."
    ns_semyon "Теперь мне ещё интереснее."
    $ ns_reveal_name('nines')
    ns_nines "Мне тоже."
    ns_semyon "Смотритель, конечно, замечательный."
    ns_semyon "Двадцать лет просидел на станции, а потом ему понадобился слон, чтобы наконец куда-нибудь сходить."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Может, ему просто не с кем было идти."
    "Я задумался."
    ns_semyon "А ведь вполне возможно."
    "Довольно странно, что эта мысль мне самому не пришла в голову."
    $ ns_reveal_name('nines')
    ns_nines "Продолжим потом?"
    ns_semyon "Обязательно."
    ns_semyon "Только теперь уже до конца."
    $ ns_reveal_name('nines')
    ns_nines "Договорились!"
    "На сцену поднялся следующий участник."
    "Мы отошли от зрительских рядов, чтобы не мешать чтению."
    "Девятка посмотрел на часы."
    $ ns_reveal_name('nines')
    ns_nines "До ужина ещё есть время."
    ns_nines "Может, до реки прогуляемся?"
    ns_semyon "Давай."
    ns_semyon "Вдвоём нам туда как раз можно."
    $ ns_reveal_name('nines')
    ns_nines "Точно."
    ns_nines "Тогда никаких правил не нарушим."
    "Он прижал книгу к боку, и мы направились к выходу с площадки."
    "..."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    show ns_d1_bg v611_ext_ns_d3_bg01_forest_bypass_closed_day
    $ renpy.with_statement(Dissolve(.75), always=True)
    "До реки мы дошли по основной дорожке, не сворачивая на закрытый обход."
    "Девятка всю дорогу нёс книгу с собой, придерживая большим пальцем выступавшую из неё закладку."
    hide ns_ed_frame
    $ ns_background('ext_beach_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_lake_shore_day')
    "Возле воды оказалось заметно прохладнее."
    "Лёгкий ветерок шевелил траву на берегу, а солнечные блики на поверхности реки то появлялись, то исчезали вместе с набегавшими волнами."
    "Мы устроились на свободной скамейке."
    "Девятка положил книгу себе на колени."
    "Некоторое время мы просто наблюдали за рекой."
    "Я подобрал с земли небольшой камешек, повертел его в пальцах и бросил в воду."
    play sound "sound/sfx/water_splash.ogg" noloop volume 0.21253967
    "Раздался тихий всплеск."
    "По поверхности разошлись круги, которые вскоре слились с мелкой рябью."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Слушай, а ты часто читаешь вслух?"
    "Я повернулся к нему."
    ns_semyon "Нет."
    ns_semyon "Обычно про себя."
    ns_semyon "А что?"
    $ ns_reveal_name('nines')
    ns_nines "Просто когда читаешь кому-нибудь, иногда замечаешь совсем другие вещи."
    "Он посмотрел на книгу."
    $ ns_reveal_name('nines')
    ns_nines "Вчера я, например, не обратил внимания на то, что смотритель продолжал выставлять ведро каждый четверг."
    "Девятка провёл пальцем по краю обложки."
    ns_nines "А сегодня, когда читал перед остальными, почему-то задумался об этом."
    "Я посмотрел на воду."
    "Действительно."
    "Двадцать лет не ходит поезд, собаки на станции нет, а человек продолжает выставлять ведро."
    ns_semyon "Может, всё-таки ждал кого-нибудь?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Вот и мне интересно."
    ns_semyon "Тогда в следующий раз попробуем читать по очереди."
    ns_semyon "Посмотрим, что каждый из нас заметит."
    $ ns_reveal_name('nines')
    ns_nines "Хорошая идея!"
    "Он открыл книгу, посмотрел на закладку и тут же закрыл обратно."
    ns_semyon "Даже не думай подглядывать."
    $ ns_reveal_name('nines')
    ns_nines "Да я только страницу проверил!"
    ns_semyon "Знаю я вас, любознательных."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка рассмеялся."
    "Я откинулся на спинку скамейки."
    "Удивительно, как иногда меняется человек в зависимости от того, чем он занимается."
    "Ещё утром Девятка с карандашом в руках тщательно выяснял, сколько раз щёлкнуло за поворотом лесной тропинки."
    "А теперь с таким же вниманием рассуждал о ведре воды, которое неизвестный смотритель выставлял на платформу."
    "И, пожалуй, второй разговор доставлял мне гораздо больше удовольствия."
    "Мы ещё некоторое время посидели возле воды."
    "Мне не хотелось вспоминать ни о серой полоске среди деревьев, ни о пластинке, которая осталась в ящике стола Белой."
    "Достаточно на сегодня и загадки с железнодорожной станцией."
    "Когда солнце начало скрываться за верхушками деревьев на противоположном берегу, Девятка посмотрел на часы."
    $ ns_reveal_name('nines')
    ns_nines "Пора возвращаться."
    ns_nines "Скоро ужин, а после него ещё читать."
    "Я поднялся со скамейки."
    ns_semyon "Ну что, волнуешься?"
    "Он взял книгу и встал рядом."
    $ ns_reveal_name('nines')
    ns_nines "Теперь уже не так сильно."
    ns_nines "Всё-таки один раз перед людьми прочитал."
    ns_semyon "А вечером ещё раз получится."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка улыбнулся."
    $ ns_reveal_name('nines')
    ns_nines "Надеюсь."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    "Мы направились обратно в лагерь."
    "Книга осталась у него в руках."
    "Относить её в домик не имело смысла — вечером она снова понадобится."
    "Вчера Девятка читал только мне."
    "А сегодня ещё и ребят у сцены рассмешил."
    "Теперь же мне самому хотелось поскорее узнать, куда всё-таки отправились тот смотритель и его странный попутчик."
    "Но это уже в другой раз."
    jump ns_ed_3_03008
    jump ns_ed_3_01239
