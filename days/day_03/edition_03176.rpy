# -*- coding: utf-8 -*-
label ns_ed_3_03176:
    pass
    $ save_name = "D3-04B — У реки"
    $ ns_d1_scene_name = "D3-04B — У реки"
    $ ns_v611_scene = "D3-04B"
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
    $ ns_background('ext_ns_d3_bg03_stage_dusk', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    show ns_ed_cg ed3_d3cg_10_devola_concert as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Девола расстегнула молнию и осторожно достала гитару из чехла."
    "Из внешнего кармана она вынула сложенный пополам лист бумаги, после чего оставила чехол возле ступенек и поднялась на сцену."
    "Один из организаторов поставил для неё стул и опустил микрофон до нужной высоты."
    "Девола поблагодарила его и села."
    "Развернув лист, она положила его на пол возле правой ноги, чтобы при необходимости можно было взглянуть на текст."
label ns_ed_3_03185:
    pass
    if not (ns_edition_flags.get('day3_sixo_rest', -1) == 0):
        jump ns_ed_3_03192
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "6O заметила меня и подошла, но остановилась, увидев Пополу у соседней скамейки."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Семён, пойдём к ней?"
    ns_sixo "Тут и для нас место есть."
    "Я поднялся с оставленного свободным края."
    ns_semyon "А я тебе здесь сохранял."
    $ ns_reveal_name('sixo')
    ns_sixo "Правда?"
    ns_sixo "Спасибо!"
    ns_sixo "Давай тогда вместе пересядем, чтобы Попола одна не сидела."
    "Попола подвинулась, и мы сели рядом с ней."
    "6O оказалась между нами."
    jump ns_ed_3_03198
label ns_ed_3_03192:
    pass
    if not (True):
        jump ns_ed_3_03198
    "К Пополе подошла 6O."
    $ ns_reveal_name('sixo')
    ns_sixo "Здесь свободно?"
    "Попола подвинулась."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Конечно."
    ns_popola "Садись."
    "6O устроилась рядом и повернулась к сцене."
label ns_ed_3_03198:
    pass
    "Попола вытянула ноги, и в свете фонарей на её колене отчётливо виднелся пластырь."
    "Девола взяла тихий аккорд и прислушалась."
    "Затем несколько раз дёрнула одну струну, чуть повернула колок и снова сыграла аккорд."
    "На этот раз она удовлетворённо кивнула."
    "Оставшиеся разговоры среди зрителей постепенно стихли."
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Всем добрый вечер!"
    "Несколько человек ответили ей из первых рядов."
    $ ns_reveal_name('devola')
    ns_devola "Обычно мы с сестрой выступаем вместе."
    ns_devola "Но сегодня я решила попробовать кое-что самостоятельно."
    "Она посмотрела в сторону Пополы."
    "Та улыбнулась и подняла большой палец."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Надеюсь, получится."
    ns_devola "Песня называется «У реки»."
    "Она придвинулась к микрофону и поправила положение гитары."
    show ns_ed_cg ed3_d3cg_10_devola_concert as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    play music "mods/Nier sovyonok/audio/ost/asnam_late_august_peace.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    "Первые несколько аккордов Девола сыграла довольно тихо."
    "Я перестал ёрзать на скамейке и прислушался."
    "Мелодия была неторопливой."
    "Девушка перебирала струны пальцами, позволяя каждой ноте прозвучать прежде, чем перейти к следующей."
    "Закончив вступление, она подняла голову."
    $ ns_reveal_name('devola')
    "♪ Тёплый ветер играет листвой,"
    "♪ На воде засыпает дорожка."
    "Ветер и в самом деле шевелил листву над зрительскими рядами."
    "На мгновение мне даже захотелось закрыть глаза и представить вечернюю реку, на берегу которой мы проводили столько времени."
    "Девола сменила аккорд."
    "После второй строки её голос стих."
    "Она продолжала играть, оставив между строчками несколько гитарных нот."
    "Попола, сидевшая среди зрителей, едва заметно шевельнула губами, словно собиралась вступить по привычке."
    "Но Девола сама набрала воздух и продолжила."
    $ ns_reveal_name('devola')
    "♪ Я вернусь к этой речке весной,"
label ns_ed_3_03231:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_03236
    "Я невольно улыбнулся."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Вступила сама."
    "То самое место, над которым днём мучилась."
    "Девола на мгновение посмотрела в мою сторону."
    "Мне показалось, что она тоже улыбнулась, однако на этот раз мелодию не прервала."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_3_03236:
    pass
    $ ns_reveal_name('devola')
    "♪ Ты меня подожди здесь немножко."
    "Последнюю строчку девушка исполнила тише предыдущих."
    "Она закончила куплет и продолжила песню."
    "Я слушал, следя за неторопливым перебором: больше ни одной заминки в ожидании сестры."
    "Лишь после последнего припева голос стих, а знакомые аккорды перешли в заключительный перебор."
    "Я посмотрел на Пополу."
    "Она внимательно слушала сестру, слегка отбивая ритм пальцами по колену здоровой ноги."
    "Рядом с ней сидела 6O, которая, кажется, за всё выступление ни разу не отвела взгляда от сцены."
    "Девола сыграла последний аккорд."
    "Её пальцы остались на струнах, пока звук окончательно не стих."
    stop music fadeout 2
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Несколько секунд никто не хлопал."
    "Кто-то в дальнем ряду уже поднял руки, но, заметив, что Девола ещё держит гитару в прежнем положении, опустил их обратно."
    "Наконец девушка убрала руку со струн и посмотрела на зрителей."
    $ ns_reveal_name('devola')
    ns_devola "Спасибо."
    play sound "sound/sfx/concert_applause.ogg" noloop volume 0.250000
    "Первой среди сидевших поблизости захлопала Попола."
    "6O тут же присоединилась к ней, а следом за ними зааплодировала вся площадка."
    $ ns_reveal_name('sixo')
    ns_sixo "Девола!"
    ns_sixo "Очень красиво!"
    "Девола услышала её и рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Спасибо!"
    "Она поднялась со стула, придерживая гитару за гриф, и слегка поклонилась."
    "Я продолжал хлопать вместе с остальными."
    "Всё-таки непривычно было слышать только её голос."
    "До сегодняшнего вечера я привык к тому, что, когда одна из сестёр заканчивала строчку, другая подхватывала мелодию."
    "Однако теперь песня вполне обходилась без второго голоса."
    "И от этого ничуть не становилась хуже."
    "Девола подняла с пола лист с текстом и направилась к ступенькам."
    "Попола повернулась к 6O."
    $ ns_reveal_name('popola')
    ns_popola "Я сейчас вернусь."
    $ ns_reveal_name('sixo')
    ns_sixo "Хорошо!"
    ns_sixo "Место займу!"
    "Попола поднялась со скамейки и направилась навстречу сестре."
    "Я тоже встал, освобождая ей проход, и решил подойти поздороваться с Деволой."
    "Когда мы встретились возле ступенек, Попола первой обратилась к сестре."
    $ ns_reveal_name('popola')
    ns_popola "Ну вот!"
    ns_popola "А ты переживала, что остановишься на моей части."
    "Девола посмотрела на лежавший у неё в руке лист."
    $ ns_reveal_name('devola')
    ns_devola "Чуть не остановилась."
    ns_devola "Даже успела подумать, что сейчас тебя услышу."
    $ ns_reveal_name('popola')
    ns_popola "Я сама чуть не запела."
    "Обе рассмеялись."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Заметила!"
    $ ns_reveal_name('popola')
    ns_popola "Мне понравилось."
    ns_popola "Особенно переход перед последними строчками."
    $ ns_reveal_name('devola')
    ns_devola "Правда?"
    $ ns_reveal_name('popola')
    ns_popola "Ага."
    ns_popola "Дома потом попробуем вместе?"
    ns_popola "Интересно, как теперь с двумя голосами получится."
    "Девола улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Давай."
    ns_devola "Только уже не сегодня на сцене."
    ns_devola "На сегодня мне хватит."
    $ ns_reveal_name('popola')
    ns_popola "Конечно."
    "Заметив меня рядом, Девола повернулась."
    $ ns_reveal_name('devola')
    ns_devola "О, Семён!"
    ns_devola "Ну как тебе?"
label ns_ed_3_03286:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_03294
    ns_semyon "Отлично."
    ns_semyon "Особенно понравилось, что обошлось без гребного инвентаря."
    "Девола на секунду закрыла глаза и рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Я так и знала, что ты это вспомнишь!"
    "Попола с любопытством посмотрела сначала на сестру, затем на меня."
    $ ns_reveal_name('popola')
    ns_popola "Какого ещё инвентаря?"
    "Девола махнула рукой."
    $ ns_reveal_name('devola')
    ns_devola "Потом расскажу."
    jump ns_ed_3_03300
label ns_ed_3_03294:
    pass
    if not (True):
        jump ns_ed_3_03300
    ns_semyon "Мне понравилось."
    ns_semyon "Даже удивительно, насколько по-другому ты звучишь, когда поёшь одна."
    "Девола посмотрела на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Да я сама ещё не привыкла."
    $ ns_reveal_name('popola')
    ns_popola "Зато теперь знаешь, что можешь."
    "Девола улыбнулась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
label ns_ed_3_03300:
    pass
    "Со сцены донёсся голос ведущего, объявлявшего следующего участника."
    "Девола посмотрела на оставленный возле ступенек чехол."
    $ ns_reveal_name('devola')
    ns_devola "Ладно."
    ns_devola "Надо освободить место."
    "Она присела возле чехла, раскрыла его и осторожно уложила внутрь гитару."
    "Лист с текстом сложила по прежнему сгибу и убрала во внешний карман."
    "Проверив, что ничего не осталось возле ступенек, Девола застегнула обе молнии и перекинула ремень через плечо."
    $ ns_reveal_name('popola')
    ns_popola "Пойдём к нам?"
    ns_popola "Там ещё место есть."
    $ ns_reveal_name('devola')
    ns_devola "Пойдём."
    ns_devola "Теперь и я хочу кого-нибудь послушать."
    "Сёстры направились к скамейке, где их ждала 6O."
    "Я вернулся на своё место."
    "Девола поставила закрытый чехол возле своих ног и устроилась рядом с Пополой."
    "На сцену тем временем поднялся следующий участник."
    "Вечер продолжался, а Девола теперь могла спокойно наслаждаться им вместе со всеми остальными."
    jump ns_ed_3_03314
