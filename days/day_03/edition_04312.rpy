# -*- coding: utf-8 -*-
label ns_ed_3_04312:
    pass
    $ save_name = "D3-05I — Пока не больно"
    $ ns_d1_scene_name = "D3-05I — Пока не больно"
    $ ns_v611_scene = "D3-05I"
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
    "Я приготовился отступить за бетонную плиту, когда из прохода между зданиями раздался знакомый голос."
    show expression 'ns_ed_popola automata_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Семён!"
    ns_popola "Я здесь!"
    "Я повернул голову."
    "Возле входа под арку стояла рыжеволосая девушка, которая махала мне рукой."
    ns_semyon "Попола?!"
    $ ns_reveal_name('popola')
    ns_popola "Да!"
    ns_popola "Иди ко мне."
    ns_popola "Только не через середину дороги!"
    "Она указала на уцелевший тротуар."
    "Я убрал левую руку с бетонной плиты и направился в указанную сторону."
    "Только теперь заметил, что на Пополе была совершенно незнакомая одежда."
    "Вместо пионерской рубашки и юбки — тёмный наряд с высоким воротником и длинными рукавами."
    "Однако её голос и знакомая манера внимательно следить за моими движениями не оставляли сомнений."
    "Это действительно была Попола."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    ns_edition_voice_1 "Человек…"
    ns_edition_voice_1 "Подожди."
    "Я прибавил шаг."
    $ ns_reveal_name('popola')
    ns_popola "Осторожно!"
    ns_popola "Перед тобой ступенька!"
    "Я посмотрел под ноги."
    show ns_ed_cg ed3_d3cg_22_popola_rescue as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Часть тротуара просела, образовав неровный перепад высотой почти до колена."
    "Попытаться перепрыгнуть его с разбега было бы не самой удачной идеей."
    $ ns_reveal_name('popola')
    ns_popola "Правее есть широкая плита."
    ns_popola "Через неё удобнее!"
    "Я заметил указанный обломок."
    "Один его край лежал на нижнем участке тротуара, а другой упирался в верхний."
    "Получилось что-то вроде наклонной ступеньки."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Я поставил на неё правую ногу и осторожно перенёс вес."
    "Плита выдержала."
    "Поднявшись выше, я попытался переставить вторую ногу, однако подошва скользнула по покрывавшей бетон пыли."
    ns_semyon "Чёрт!"
    "Я качнулся в сторону."
    "Попола, успевшая подойти ближе, подхватила меня за левое предплечье."
    $ ns_reveal_name('popola')
    ns_popola "Держу!"
    "Я поставил левую ногу на уцелевший тротуар и восстановил равновесие."
    ns_semyon "Всё."
    ns_semyon "Стою."
    "Она ослабила хватку."
    $ ns_reveal_name('popola')
    ns_popola "Дальше сам сможешь?"
    ns_semyon "Да."
    "Попола отпустила мою руку, но осталась рядом."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    "Я посмотрел через плечо."
    "Машина двигалась вдоль тротуара."
    "Добравшись до просевшего участка, она остановилась и начала разворачивать корпус в сторону проезжей части."
    $ ns_reveal_name('popola')
    ns_popola "Она обходит плиту."
    ns_popola "Нам лучше поторопиться."
    "Девушка указала на арку."
    $ ns_reveal_name('popola')
    ns_popola "Отсюда до входа дорога ровная."
    "Я направился туда, а Попола пошла рядом, подстраиваясь под мой шаг."
    "Попола держалась слева, а я не выпускал из виду вход под арку."
    "Добравшись до арки, я первым переступил порог."
    "Попола вошла следом."
    hide ns_ed_frame
    scene black
    $ renpy.with_statement(Dissolve(.4), always=True)
    scene black
    $ renpy.with_statement(Dissolve(.75), always=True)
    stop ambience fadeout 1.0
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Мы отошли за выступ внутренней стены."
    "Я прислонился к бетону левым плечом и попытался отдышаться."
    "Попола остановилась рядом."
    "Её взгляд задержался на моём правом запястье."
    show expression 'ns_ed_popola automata_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Семён, можно посмотреть твою руку?"
    "Я опустил взгляд."
    "За время беготни на царапине снова выступила кровь."
    ns_semyon "Да."
    ns_semyon "Конечно."
    "Я протянул ей правую руку."
    "Попола осторожно поддержала её снизу, не касаясь самой царапины."
    $ ns_reveal_name('popola')
    ns_popola "Пальцами пошевели, пожалуйста."
    "Я несколько раз сжал и разжал кулак."
    $ ns_reveal_name('popola')
    ns_popola "Больно?"
    ns_semyon "Пока не больно."
    ns_semyon "Только саднит."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    "Она отпустила мою руку и достала из кармана сложенный чистый платок."
    "Развернув его, приложила ткань к повреждённому участку."
    $ ns_reveal_name('popola')
    ns_popola "Придержи левой рукой."
    ns_popola "Пока просто прикроем царапину, чтобы туда больше ничего не попало."
    "Я прижал платок к запястью."
    ns_semyon "А настоящая повязка?"
    $ ns_reveal_name('popola')
    ns_popola "Когда вернёмся в лагерь."
    ns_popola "Там нормально обработаем."
    "Я поднял голову."
    ns_semyon "Когда вернёмся…"
    "Попола посмотрела на меня."
    "Наверное, по моему лицу было нетрудно догадаться, о чём я сейчас думал."
    $ ns_reveal_name('popola')
    ns_popola "Давай пока побудем здесь."
    "Я кивнул."
    "Она осталась рядом, не пытаясь забрать у меня руку или осмотреть её повторно."
    ns_semyon "Спасибо, Попола."
    $ ns_reveal_name('popola')
    ns_popola "Не за что."
    ns_popola "Ты и сам неплохо справился."
    ns_semyon "Если не считать того момента, когда чуть не растянулся на бетоне."
    $ ns_reveal_name('popola')
    ns_popola "Для этого я и была рядом."
    "Она тепло улыбнулась."
    show expression 'ns_ed_popola automata_idle_gentle_smile' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    play sound "sound/sfx/fall_metal_door.ogg" noloop volume 0.172385
    "Мы оба повернулись в сторону входа."
    "Попола перестала улыбаться и прислушалась."
    "Я поправил чистую ткань на запястье, стараясь больше не задевать повреждённую руку."
    "Вопросов у меня оставалось предостаточно."
    "Но сейчас хотелось хотя бы несколько минут постоять здесь, отдышаться и убедиться, что машина не последовала за нами."
    "Попола не отходила."
    "И я был ей за это благодарен."
    jump ns_ed_3_04407
    jump ns_ed_3_04406
