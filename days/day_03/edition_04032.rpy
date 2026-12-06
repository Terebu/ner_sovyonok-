# -*- coding: utf-8 -*-
label ns_ed_3_04032:
    pass
    $ save_name = "D3-05F — Путь, который можно проверить"
    $ ns_d1_scene_name = "D3-05F — Путь, который можно проверить"
    $ ns_v611_scene = "D3-05F"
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
    scene black
    $ renpy.with_statement(Dissolve(.4), always=True)
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Машина продолжала приближаться."
    "Я приготовился отступить за бетонную плиту, когда из прохода между соседними зданиями донёсся женский голос."
    show expression 'ns_ed_twentyone automata_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Семён!"
    ns_twentyone "Отойди от дороги!"
    "Я повернул голову."
    "Возле входа в проход стояла беловолосая девушка."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Здесь можно укрыться."
    ns_twentyone "Иди ко мне, только внимательно смотри под ноги."
    ns_semyon "21O?!"
    "Я узнал её по голосу ещё прежде, чем успел как следует рассмотреть."
    "Девушка указала на тротуар, тянувшийся вдоль стены здания."
    $ ns_reveal_name('twentyone')
    ns_twentyone "По этой стороне."
    ns_twentyone "Здесь меньше обломков."
    "Я убрал левую руку с бетонной плиты и направился к ней."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    ns_edition_voice_1 "Человек…"
    ns_edition_voice_1 "Подожди."
    "Услышав голос машины, я невольно ускорил шаг."
    show ns_ed_cg ed3_d3cg_19_21o_rescue as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "До 21O оставалось несколько метров, когда она резко выставила перед собой ладонь."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Стой!"
    ns_twentyone "Не наступай на решётку!"
    "Я остановился, едва успев перенести правую ногу обратно."
    "Передо мной находилась широкая металлическая решётка, покрытая пылью и мелкими камнями."
    "На первый взгляд она ничем не отличалась от обычной решётки водостока."
    ns_semyon "Что с ней?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Посмотри под неё."
    ns_twentyone "С правой стороны."
    "Я наклонился."
    "Между металлическими прутьями виднелась темнота."
    "Присмотревшись, я обнаружил, что часть бетона, на котором должна была лежать решётка, обвалилась."
    "Один её край практически висел в воздухе."
    ns_semyon "Вот же чёрт…"
    "Я осторожно отступил."
    "21O указала на узкую бетонную полосу возле стены."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Обойди слева."
    ns_twentyone "Видишь основание стены?"
    "Я посмотрел в указанную сторону."
    ns_semyon "Да."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Поставь ногу на него."
    ns_twentyone "Не на решётку."
    ns_twentyone "Затем вдоль стены до водосточной трубы, а от неё прямо ко мне."
    "Я приблизился к стене."
    "Прежде чем перенести вес, внимательно осмотрел бетонный выступ."
    "Он действительно являлся частью основания здания, а не отдельным обломком."
    "Опираясь левой ладонью о стену, я поставил на него правую ногу."
    "Убедившись, что опора не шатается, перенёс вторую."
    "Оцарапанное запястье я продолжал держать возле груди."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Хорошо."
    ns_twentyone "Теперь вдоль стены."
    "Я начал осторожно продвигаться по выступу."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    "Машина продолжала идти по улице."
    "Мне хотелось поскорее преодолеть оставшееся расстояние, однако стоило посмотреть на провал под решёткой, как желание торопиться исчезло."
    "Добравшись до водосточной трубы, я обнаружил, что бетонный выступ здесь расширялся и переходил в уцелевшую часть тротуара."
    ns_semyon "Дошёл!"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Отлично."
    ns_twentyone "Теперь сюда."
    "Я переступил на тротуар и поспешил к ней."
    "Только оказавшись рядом, смог нормально рассмотреть девушку."
    "Вместо белой пионерской рубашки на ней был строгий чёрный наряд с высоким воротником и длинными рукавами."
    ns_semyon "21O…"
    ns_semyon "Почему ты так одета?"
    "Она посмотрела на меня, но отвечать не стала."
    "Вместо этого перевела взгляд на улицу."
    "Машина приблизилась к решётке."
    "Остановившись возле неё, она опустила голову, а затем повернула корпус в сторону проезжей части."
    "Похоже, препятствие она тоже заметила."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Она может обойти этот участок по дороге."
    ns_twentyone "Нам нужно уходить."
    "Девушка указала на арку в глубине прохода."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Туда."
    ns_twentyone "Дорога до неё свободна."
    "Я направился к арке, а 21O пошла следом."
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(.4), always=True)
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Оказавшись под аркой, я отошёл к внутренней стене и остановился."
    "21O вошла следом за мной."
    "Я прислонился левым плечом к бетону и попытался отдышаться."
    "Девушка заметила, что я придерживаю правую руку."
    show expression 'ns_ed_twentyone automata_idle_neutral' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Запястье повреждено?"
    "Я разжал пальцы и показал ей царапину."
    ns_semyon "Об бетон задел."
    ns_semyon "Двигать рукой могу."
    "Она наклонилась, чтобы рассмотреть повреждение, не прикасаясь к нему."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Пока постарайся больше ничем его не задевать."
    ns_semyon "Постараюсь."
    "Я посмотрел в сторону входа."
    ns_semyon "Спасибо, что остановила."
    ns_semyon "Я ведь даже не посмотрел, что под этой решёткой находится."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Ты смотрел на машину."
    ns_twentyone "Вполне понятно, почему не заметил."
    "Она выпрямилась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Но хорошо, что перед следующим шагом всё-таки проверил опору самостоятельно."
    "Я невольно улыбнулся."
    show expression 'ns_ed_twentyone automata_idle_subtle_smile' as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Ты даже здесь умудряешься говорить так, будто мы в библиотеке."
    "21O посмотрела на меня."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Сейчас особенно важно, чтобы мы правильно понимали друг друга."
    play sound "sound/sfx/fall_metal_door.ogg" noloop volume 0.172385
    "Улыбка исчезла с моего лица."
    "21O повернулась к входу и подняла ладонь, призывая меня к тишине."
    "Я остался возле стены."
    "Несмотря на совершенно незнакомую одежду, передо мной была всё та же 21O."
    "Она не просто сказала, куда идти, а показала, почему именно туда."
    "И сейчас, когда происходящее совершенно не укладывалось у меня в голове, возможность проверить хотя бы следующий собственный шаг оказалась на удивление важной."
    "Я опустил раненую руку и прислушался вместе с ней."
    jump ns_ed_3_04407
    jump ns_ed_3_04123
