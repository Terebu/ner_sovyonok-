# -*- coding: utf-8 -*-
label ns_ed_1_01204:
    pass
    $ save_name = "Сцена 1. Каждый занят своим делом"
    $ ns_d1_scene_name = "Сцена 1. Каждый занят своим делом"
    $ ns_v611_scene = "Сцена 1. Каждый занят своим делом"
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
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Я посмотрел на дорожку, ведущую к жилым домикам."
    ns_semyon "Ты сейчас за приёмником?"
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ага."
    ns_nines "Потом возьму инструменты в клубе и посмотрю, что там с громкоговорителем."
    ns_semyon "Тогда я пока прогуляюсь."
    ns_semyon "Посмотрю, что здесь изменилось."
    "9S заинтересованно посмотрел на меня."
    $ ns_reveal_name('nines')
    ns_nines "Изменилось?"
    ns_semyon "Я раньше отдыхал в этом лагере."
    ns_semyon "Хочу посмотреть, всё ли на своих местах."
    $ ns_reveal_name('nines')
    ns_nines "О, тогда вечером расскажешь!"
    ns_nines "Мне тоже интересно."
    "Я кивнул."
    "Мы спустились с крыльца столовой и направились к площади."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Возле памятника Генде наши пути разошлись."
    "9S указал на аллею, ведущую к жилым домикам."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Если что, после ремонта громкоговорителя ищи меня в клубе."
    ns_semyon "Хорошо."
    ns_semyon "Удачи с ремонтом."
    $ ns_reveal_name('nines')
    ns_nines "Спасибо!"
    ns_nines "Увидимся!"
    "Он помахал мне рукой и отправился за вещами."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я остался посреди площади."
    "Так."
    "И чем теперь заняться?"
    "Раньше я примерно представлял, где и кого можно встретить в это время."
    "Женя сидела в библиотеке, Шурик с Электроником возились в клубах, а Славя обязательно находила себе какое-нибудь занятие."
    "Теперь же все эти знания оказались практически бесполезными."
    "Впрочем, спортивная площадка наверняка осталась на прежнем месте."
    "Оттуда как раз доносились удары мяча."
    "Я сунул руки в карманы и направился на звук."
    jump ns_ed_1_01235
