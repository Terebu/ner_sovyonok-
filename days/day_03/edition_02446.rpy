# -*- coding: utf-8 -*-
label ns_ed_3_02446:
    pass
    $ save_name = "D3-03F-2 — Приятный перерыв"
    $ ns_d1_scene_name = "D3-03F-2 — Приятный перерыв"
    $ ns_v611_scene = "D3-03F-2"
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
    $ ns_edition_flags['day3_white_tea'] = 1
    "Я допил остатки чая и посмотрел на часы."
    ns_semyon "Ладно, не буду вас больше отвлекать."
    ns_semyon "Спасибо за чай."
    show ns_ed_cg ed3_d3cg_07_white_mug_plan as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Белая поставила свою кружку."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    ns_white "Не за что."
    ns_white "Мне тоже было приятно отдохнуть."
    "Я посмотрел на отложенную папку."
    ns_semyon "Надеюсь, хотя бы следующие полчаса никто не придёт с очередным вопросом."
    "Она усмехнулась."
    $ ns_reveal_name('white')
    ns_white "Посмотрим."
    ns_semyon "Если что, можете сказать, что заняты."
    ns_white "А если дело действительно срочное?"
    ns_semyon "Тогда хотя бы успейте допить чай."
    "Она рассмеялась."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Поднявшись со стула, я взял пустую кружку."
    ns_semyon "Возле чайника оставить?"
    $ ns_reveal_name('white')
    ns_white "Да, пожалуйста."
    "Я поставил кружку на столик и задвинул стул."
    "Белая тем временем допила свой чай, но за документы пока не взялась."
    $ ns_reveal_name('white')
    ns_white "Ты сейчас куда?"
    ns_semyon "Наверное, к эстраде загляну."
    ns_semyon "Посмотрю, как там с подготовкой."
    "Она указала на схему, лежавшую поверх закрытой папки."
    $ ns_reveal_name('white')
    ns_white "Насчёт столов я сама поговорю с 21O. Не нужно тебе ещё и этим заниматься."
    ns_semyon "Прекрасно."
    ns_semyon "Значит, могу туда прийти исключительно как зритель."
    $ ns_reveal_name('white')
    ns_white "Именно."
    ns_semyon "Даже если увижу неправильно стоящий стул?"
    ns_white "Попробуй пройти мимо."
    "Я улыбнулся."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Тогда увидимся вечером."
    $ ns_reveal_name('white')
    ns_white "До встречи, Семён."
    "Я направился к двери."
    "Прежде чем выйти, оглянулся."
    "Белая отнесла свою кружку к чайнику и остановилась возле открытого окна."
    "Документы так и остались лежать там, куда она их отодвинула перед чаепитием."
    "Похоже, перерыв ещё немного продлится."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Закрыв за собой дверь, я спустился с крыльца."
    "Всё-таки приятно иногда зайти к человеку не потому, что тебе от него что-то нужно."
    "Да и чай у Белой оказался неплохой."
    "..."
    "Солнце уже не так сильно припекало, и по лагерю можно было гулять, не перебегая от одного тенистого участка к другому."
    "Я поправил галстук и направился к площади."
    "В голове невольно всплыл наш утренний разговор возле закрытой тропинки."
    "Странно было вспоминать ту серьёзную Белую, внимательно изучавшую неизвестную пластинку и отдававшую распоряжения, после того как мы только что вместе смеялись над моими привычками собирать вещи перед поездкой."
    "Приятно, что хотя бы ненадолго ей удалось отвлечься."
    "Да и мне тоже."
    jump ns_ed_3_03008
    jump ns_ed_3_02481
