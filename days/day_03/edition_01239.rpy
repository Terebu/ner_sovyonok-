# -*- coding: utf-8 -*-
label ns_ed_3_01239:
    pass
    $ save_name = "D3-03B-2 — Последняя страница отрывка"
    $ ns_d1_scene_name = "D3-03B-2 — Последняя страница отрывка"
    $ ns_v611_scene = "D3-03B-2"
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
    $ ns_edition_flags['day3_nines_reading'] = 1
    "Я ещё раз посмотрел на стулья."
    ns_semyon "Ты начинай."
    ns_semyon "Я сейчас с ними закончу и подойду."
    "Девятка проследил за моим взглядом."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Хорошо."
    ns_nines "Только я не знаю, сколько времени дадут каждому."
    ns_semyon "Ничего страшного."
    ns_semyon "Постараюсь успеть."
    $ ns_reveal_name('nines')
    ns_nines "Тогда увидимся!"
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Он направился к сцене, а я подошёл к первому стулу."
    "Взявшись за спинку и край сиденья, приподнял его и понёс к дальнему зрительскому ряду."
    "Возле скамейки пришлось остановиться."
    "Двое пионеров как раз пересаживались ближе к сцене, оставив на земле сумку."
    ns_semyon "Ребят, пропустите?"
    "Один из них обернулся."
    ns_edition_voice_2 "А, сейчас."
    "Он поднял сумку и отступил в сторону."
    "Я поблагодарил его и прошёл дальше."
    "Поставив стул на свободное место, проверил расстояние до соседней скамейки."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Проход оставался достаточно широким."
    "Со стороны сцены донёсся голос 21O."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Следующий отрывок прочитает 9S."
    "Я оглянулся."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_neutral',):
        show ns_ed_nines pioneer_reading_neutral as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка уже поднимался по ступенькам с книгой в руках."
    "Так."
    "Одним меньше."
    "Я направился обратно за вторым стулом."
    "Пока шёл вдоль зрительских рядов, услышал знакомое название."
    $ ns_reveal_name('nines')
    ns_nines "Рассказ называется «Чёрный слон»."
    "Я невольно улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Начало-то я уже знал."
    "Главное — успеть к продолжению."
    "Девятка начал читать."
    "Его голос хорошо разносился по площадке, однако за боковой стеной эстрады некоторые слова терялись."
    "Подойдя к оставшемуся стулу, я взялся за него обеими руками и понёс обратно."
    "На этот раз пройти удалось без остановок."
    "Со стороны сцены послышался смех нескольких человек."
    "Я прибавил шагу."
    "Судя по всему, слон уже успел добраться до станции."
    "Поставив стул рядом с первым, я заметил, что одна из ножек оказалась на выступавшем из земли корне."
    "Стоило нажать ладонью на сиденье, как стул закачался."
    "Вот ещё этого вечером не хватало."
    "Представляю выражение лица 2B, если кто-нибудь из зрителей вместе со стулом отправится знакомиться с особенностями местной почвы."
    "Я приподнял стул и немного передвинул его туда, где земля была ровнее."
    "Снова нажал на сиденье."
    "Теперь стоял устойчиво."
    "Я проверил первый стул, убедился, что оба не мешают проходу, и наконец направился к слушателям."
    hide ns_ed_frame
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Когда добрался до свободного места, Девятка уже перелистывал страницу."
    "Я сел на скамейку."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "«До соседней станции было семь километров. Смотритель посмотрел на табличку, затем на слона и впервые за двадцать лет задумался, не проще ли ему самому отправиться туда пешком»."
    "Я нахмурился."
    "Какую ещё табличку?"
    "Вчера мы остановились на том, что слон ждал отменённого четвергового поезда."
    "За время моего отсутствия история явно успела продвинуться."
    $ ns_reveal_name('nines')
    ns_nines "«Он запер будку, повесил на дверь объявление о временном отсутствии и отправился вслед за слоном. Ведро осталось на платформе»."
    "Девятка поднял голову."
    "Несколько человек зааплодировали."
    "Я присоединился к остальным, хотя понятия не имел, почему смотритель внезапно решил бросить станцию."
    "Зато стулья теперь стояли идеально."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка заметил меня среди зрителей и улыбнулся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "21O подошла к ступенькам."
    show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_twentyone "Хорошо получилось."
    ns_twentyone "Только в последнем абзаце можешь читать чуть медленнее."
    ns_twentyone "Там несколько действий подряд."
    ns_nines "Хорошо."
    ns_nines "Учту."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Он вложил между страницами закладку, закрыл книгу и спустился со сцены."
    "Я поднялся ему навстречу."
    ns_semyon "Ну что, первый выход состоялся?"
    $ ns_reveal_name('nines')
    ns_nines "Ага!"
    ns_nines "Даже не сбился ни разу."
    "Он посмотрел на дальний ряд."
    $ ns_reveal_name('nines')
    ns_nines "Со стульями закончил?"
    ns_semyon "Да."
    ns_semyon "Теперь можно пользоваться."
    "Я указал на книгу."
    ns_semyon "Только объясни мне одну вещь."
    ns_semyon "Каким образом смотритель в итоге отправился куда-то вместе со слоном?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка рассмеялся."
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ты на каком моменте пришёл?"
    ns_semyon "Когда они уже собрались идти до соседней станции."
    ns_semyon "До этого только отдельные слова слышал."
    $ ns_reveal_name('nines')
    ns_nines "А, значит, самое интересное пропустил."
    ns_semyon "Вот и я подозреваю."
    ns_semyon "Может, перечитаешь?"
    "Он открыл книгу, однако, заметив, что на сцену поднимается следующая участница, снова закрыл её."
    $ ns_reveal_name('nines')
    ns_nines "Давай не сейчас."
    ns_nines "Я только что весь отрывок прочитал."
    ns_nines "Хочется немного отдохнуть."
    ns_semyon "Да, конечно."
    ns_semyon "Извини."
    $ ns_reveal_name('nines')
    ns_nines "Ничего страшного."
    ns_nines "Завтра можем спокойно продолжить с того места, где вчера остановились."
    ns_semyon "Только ты теперь уже знаешь, что дальше произошло."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девятка улыбнулся."
    $ ns_reveal_name('nines')
    ns_nines "Зато ты не знаешь."
    ns_semyon "Справедливо."
    ns_semyon "Тогда до завтра никаких подробностей."
    $ ns_reveal_name('nines')
    ns_nines "Договорились!"
    "Следующая участница уже приготовилась читать, поэтому мы отошли к дальнему краю площадки."
    ns_semyon "Хотел продолжение послушать — и опять самое интересное пропустил."
    $ ns_reveal_name('nines')
    ns_nines "Вечером всё равно ещё раз буду читать."
    ns_nines "Так что услышишь и начало."
    "Я остановился."
    ns_semyon "Точно."
    ns_semyon "А я уже расстроиться успел."
    "Он рассмеялся."
    "Я посмотрел на часы."
    "До ужина ещё оставалось время."
    ns_semyon "Чем теперь займёшься?"
    "Девятка немного приподнял книгу."
    $ ns_reveal_name('nines')
    ns_nines "Посижу где-нибудь, отдохну."
    ns_nines "Потом вернусь сюда перед выступлением."
    "Я указал на свободную скамейку в тени."
    ns_semyon "Тогда предлагаю хотя бы несколько минут ничего не переносить и не проверять."
    $ ns_reveal_name('nines')
    ns_nines "Поддерживаю!"
    "Мы устроились на скамейке."
    "Девятка положил закрытую книгу себе на колени, а я вытянул ноги."
    "Со стороны сцены доносился голос очередной участницы."
    "Ветер шевелил листву над нашими головами, и редкие солнечные лучи пробивались сквозь ветви."
    "Вечером я наконец услышу отрывок с начала."
    "А пока вполне можно было просто посидеть рядом с Девяткой и отдохнуть перед ужином."
    "..."
    "Интересно всё-таки, куда может отправиться слон, которому не удалось дождаться поезда?"
    "Уж больно хотелось узнать продолжение."
    "Хотя ещё вчера я был уверен, что до конца смены мы с Девяткой будем обсуждать исключительно радиоприёмники."
    jump ns_ed_3_03008
    jump ns_ed_3_01329
