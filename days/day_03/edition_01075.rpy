# -*- coding: utf-8 -*-
label ns_ed_3_01075:
    pass
    $ save_name = "D3-03B — Он всё равно прочитал"
    $ ns_d1_scene_name = "D3-03B — Он всё равно прочитал"
    $ ns_v611_scene = "D3-03B"
    # Музыкальный акцент: Публичное чтение 9S: музыка не заслоняет рассказ.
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
    $ ns_background('ext_ns_d3_bg03_stage_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show ns_ed_cg ed3_d3cg_03_9s_reading as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 11003: Локация: эстрада, день — ext_stage_normal_day / Музыка: спокойная дневная лагерная тема — peaceful_day
    # DOCX 3.0: абзац 11004
    "Я обогнул зрительские ряды и пошёл к боковой части сцены."
    # DOCX служебная ремарка, абзац 11005: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11006
    if (ns_edition_route == 1):
        "Два стула, которые мы оставили утром, так и стояли у стенки."
    # DOCX 3.0: абзац 11007
    if (ns_edition_route == 1):
        "А вот кабель теперь лежал ровно и аккуратно, прямо вдоль нижнего края эстрады."
    # DOCX служебная ремарка, абзац 11008: ELSE
    # DOCX 3.0: абзац 11009
    if not (ns_edition_route == 1):
        "Кабель теперь шёл строго по самому краю эстрады."
    # DOCX 3.0: абзац 11010
    if not (ns_edition_route == 1):
        "У стены, где мы утром закончили со стульями, осталась только пустая картонная коробка."
    # DOCX 3.0: абзац 11011
    if not (ns_edition_route == 1):
        "Я глянул на дальний ряд: оба стула, которые я отнёс туда до обеда, стояли на своих местах."
    # DOCX служебная ремарка, абзац 11012: END
    # DOCX 3.0: абзац 11013
    "Проходя мимо ступенек, я даже специально опустил взгляд под ноги."
    # DOCX 3.0: абзац 11014
    "Ничего лишнего."
    # DOCX 3.0: абзац 11015
    "Прогресс налицо."
    # DOCX 3.0: абзац 11016
    "Самого Девятки поблизости не было видно."
    # DOCX 3.0: абзац 11017
    "Я уже собирался прогуляться за ним в мастерскую, когда сверху, со сцены, донёсся знакомый голос."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11018
    ns_nines "Семён!"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 11019: Спрайт: 9S — пионерская форма, без повязки, спускается со сцены с книгой под мышкой
    # DOCX 3.0: абзац 11020
    "Он сбежал по ступенькам, прижимая к боку какую-то книгу."
    # DOCX служебная ремарка, абзац 11021: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11022
    if (ns_edition_route == 1):
        "Подойдя ближе, сосед кивнул на два стула у стены."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11023
    if (ns_edition_route == 1):
        ns_nines "С проводом я разобрался."
    # DOCX 3.0: абзац 11023
    if (ns_edition_route == 1):
        ns_nines "Теперь их можно спокойно переносить."
    # DOCX служебная ремарка, абзац 11024: ELSE
    # DOCX 3.0: абзац 11025
    if not (ns_edition_route == 1):
        "Девятка мотнул головой в сторону сцены — под навесом, по бокам от столика, стояли ещё два стула."
    # DOCX 3.0: абзац 11026
    if not (ns_edition_route == 1):
        ns_nines "Видишь те два?"
    # DOCX 3.0: абзац 11026
    if not (ns_edition_route == 1):
        ns_nines "Двадцать первая попросила спустить их в зал."
    # DOCX 3.0: абзац 11026
    if not (ns_edition_route == 1):
        ns_nines "Решили, что читать все будут стоя."
    # DOCX 3.0: абзац 11027
    if not (ns_edition_route == 1):
        ns_semyon "А я уж обрадовался, что свою норму по мебели закрыл ещё до обеда."
    # DOCX 3.0: абзац 11028
    if not (ns_edition_route == 1):
        ns_nines "Осталось всего два!"
    # DOCX 3.0: абзац 11029
    if not (ns_edition_route == 1):
        "Где-то я сегодня уже слышал эту фразу."
    # DOCX 3.0: абзац 11030
    if not (ns_edition_route == 1):
        "Пока он придерживал книгу локтем, мы вдвоём по очереди спустили стулья со сцены и поставили у стены."
    # DOCX служебная ремарка, абзац 11031: END
    # DOCX 3.0: абзац 11032
    ns_semyon "Аппаратуру тоже прогнал?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11033
    ns_nines "Ага."
    # DOCX 3.0: абзац 11033
    ns_nines "Всё работает чисто."
    # DOCX 3.0: абзац 11033
    ns_nines "Перед самыми чтениями ещё разок проверю на всякий случай."
    # DOCX 3.0: абзац 11034
    "Мой взгляд упал на книгу у него в руках."
    # DOCX служебная ремарка, абзац 11035: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11036
    if (ns_edition_route == 1):
        "Тёмная обложка сразу показалась знакомой."
    # DOCX 3.0: абзац 11037
    if (ns_edition_route == 1):
        ns_semyon "Погоди."
    # DOCX 3.0: абзац 11037
    if (ns_edition_route == 1):
        ns_semyon "Это же твой слон?"
    # DOCX служебная ремарка, абзац 11038: ELSE
    # DOCX 3.0: абзац 11039
    if not (ns_edition_route == 1):
        "Из-под локтя выглядывала тёмная обложка, но название закрывал рукав рубашки."
    # DOCX 3.0: абзац 11040
    if not (ns_edition_route == 1):
        ns_semyon "А что ты вообще собираешься читать?"
    # DOCX служебная ремарка, абзац 11041: END
    # DOCX 3.0: абзац 11042
    "Девятка приподнял книгу, показывая переплёт."
    # DOCX 3.0: абзац 11043
    "«Чёрный слон»."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11044
    ns_nines "21O попросила всех желающих принести что-нибудь для вечерних чтений."
    # DOCX 3.0: абзац 11044
    ns_nines "Вот я и предложил этот рассказ."
    # DOCX 3.0: абзац 11045
    ns_semyon "Прямо со сцены перед всем лагерем будешь читать?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11046
    ns_nines "Согласился."
    # DOCX 3.0: абзац 11046
    ns_nines "Только хочу сначала прочитать небольшой отрывок вслух — проверить, как вообще текст звучит через микрофон."
    # DOCX 3.0: абзац 11047
    "Он кивнул на зрительские ряды."
    # DOCX 3.0: абзац 11048
    "На одной из передних скамеек сидели несколько пионеров с книгами, а у ступенек стояла 21O с раскрытой тетрадью в руках."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11049
    ns_nines "Она предложила прямо сейчас устроить небольшую репетицию."
    # DOCX 3.0: абзац 11049
    ns_nines "Кто уже подошёл со своими книгами, может потренироваться перед остальными."
    # DOCX 3.0: абзац 11050
    ns_semyon "А вечером уже на большую публику?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11051
    ns_nines "Да."
    # DOCX 3.0: абзац 11051
    ns_nines "Если, конечно, не запнусь на первой же строчке."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_neutral',):
        show ns_ed_nines pioneer_reading_neutral as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11052
    "Он раскрыл книгу на странице, отмеченной закладкой."
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11053: IF во второй день после обеда Семён был в мастерской с 9S
    # DOCX 3.0: абзац 11054
    if (ns_edition_route == 1):
        ns_nines "Тебе же вчера понравилось начало, вот я и решил взять именно этот рассказ."
    # DOCX 3.0: абзац 11055
    if (ns_edition_route == 1):
        "В памяти сразу всплыл флегматичный смотритель станции, который как ни в чём не бывало отнёсся к появлению слона на платформе."
    # DOCX 3.0: абзац 11056
    if (ns_edition_route == 1):
        ns_semyon "Погоди, но ты же обещал не читать дальше без меня."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_reading_gentle_smile',):
        show ns_ed_nines pioneer_reading_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_nines pioneer_idle_gentle_smile' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 11057: Спрайт: 9S — хитрая довольная улыбка
    # DOCX 3.0: абзац 11058
    if (ns_edition_route == 1):
        ns_nines "Именно поэтому я его и выбрал."
    # DOCX 3.0: абзац 11058
    if (ns_edition_route == 1):
        ns_nines "Узнаем продолжение вместе, заодно и прогоню текст."
    # DOCX 3.0: абзац 11059
    if (ns_edition_route == 1):
        ns_semyon "Смотри, я запомнил твои слова."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_happy',):
        show ns_ed_nines pioneer_idle_happy as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 11060
    if (ns_edition_route == 1):
        "Он рассмеялся и захлопнул книгу, оставив закладку на месте."
    # DOCX служебная ремарка, абзац 11061: ELSE
    # DOCX 3.0: абзац 11062
    if not (ns_edition_route == 1):
        ns_semyon "Слон-то у тебя хоть настоящий?"
    # DOCX 3.0: абзац 11063
    if not (ns_edition_route == 1):
        ns_nines "А какой ещё бывает?"
    # DOCX 3.0: абзац 11064
    if not (ns_edition_route == 1):
        ns_semyon "Ну, шахматный, например."
    # DOCX 3.0: абзац 11065
    if not (ns_edition_route == 1):
        "Девятка полистал страницы, делая вид, что прикидывает, с какого абзаца начинать."
    # DOCX 3.0: абзац 11066
    if not (ns_edition_route == 1):
        ns_nines "Слушай, если я сейчас отвечу, можно будет сразу весь первый абзац выкидывать."
    # DOCX 3.0: абзац 11067
    if not (ns_edition_route == 1):
        "Он закрыл книгу, не вынимая закладки."
    # DOCX 3.0: абзац 11068
    if not (ns_edition_route == 1):
        "Ну всё, теперь точно придётся остаться и послушать."
    # DOCX служебная ремарка, абзац 11069: END
    # DOCX 3.0: абзац 11070
    "Со стороны сцены нас окликнула 21O."
    show ns_ed_nines pioneer_idle_happy as ns_d1_nines at ns_middle(0.28)
    show expression 'ns_ed_twentyone pioneer_idle_neutral' as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 11071: Спрайт: 21O — на заднем плане у ступенек, держит раскрытую тетрадь
    # DOCX 3.0: абзац 11072
    ns_twentyone "9S, через пару минут твоя очередь."
    # DOCX 3.0: абзац 11072
    ns_twentyone "Первый участник уже заканчивает."
    # DOCX 3.0: абзац 11073
    "Сосед обернулся к ней."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11074
    ns_nines "Понял!"
    # DOCX 3.0: абзац 11074
    ns_nines "Сейчас иду."
    # DOCX 3.0: абзац 11075
    "Потом снова посмотрел на меня."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 11076
    ns_nines "Останешься послушать?"
    # DOCX 3.0: абзац 11077
    "Я бросил взгляд на два оставшихся стула."
    # DOCX 3.0: абзац 11078
    "Их надо было отнести к дальнему краю зрительских рядов, где ещё утром оставили место под дополнительные сиденья."
    # DOCX 3.0: абзац 11079
    "Неподалёку стоял пионер, помогавший нам утром со скамейками — он как раз поставил пустую коробку к стене."
    # DOCX 3.0: абзац 11080
    "Можно было попросить его донести стулья и успеть на выступление Девятки с самого первого слова."
    # DOCX 3.0: абзац 11081
    "С другой стороны, я же сам сюда пришёл, чтобы закрыть это дело."
label ns_ed_3_01121:
    pass
    menu:
        "С самого начала":
            jump ns_ed_3_01124
        "Последняя страница отрывка":
            jump ns_ed_3_01239
    jump ns_ed_3_01124
