# -*- coding: utf-8 -*-
label ns_ed_3_00945:
    pass
    $ save_name = "D3-03A-1 — Без поручений"
    $ ns_d1_scene_name = "D3-03A-1 — Без поручений"
    $ ns_v611_scene = "D3-03A-1"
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
    $ ns_edition_flags['day3_two_b_walk'] = 0
    ns_semyon "Слушай, а ты сейчас куда-нибудь собираешься?"
    show ns_ed_cg ed3_d3cg_02_2b_cards as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "2B перестала перебирать карты."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Пока нет."
    ns_twob "А что?"
    "Я посмотрел на аллею, ведущую от площади к жилым домикам."
    ns_semyon "Может, прогуляемся?"
    ns_semyon "Просто так."
    ns_semyon "Без необходимости что-нибудь проверять или переносить."
    "2B посмотрела в ту же сторону."
    $ ns_reveal_name('twob')
    ns_twob "Просто прогуляться?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    ns_semyon "Представляешь, оказывается, в лагере и такое возможно."
    "Она убрала колоду в карман юбки и на несколько секунд задумалась."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Только недолго."
    ns_twob "К вечеру мне нужно вернуться к эстраде."
    ns_semyon "Договорились."
    "Я поднялся со скамейки."
    "2B поправила юбку и встала следом."
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Мы направились по основной аллее."
    "Поначалу я ожидал, что 2B выберет какую-нибудь конкретную дорогу и поведёт меня к определённому месту."
    "Однако возле первой развилки она остановилась."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Куда хочешь?"
    "Я посмотрел на обе дорожки."
    ns_semyon "Да мне, собственно, всё равно."
    ns_semyon "Можно вокруг жилых домиков пройтись."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    "Мы свернули на указанную дорожку."
    "В тени деревьев было прохладнее, чем на площади."
    "Из открытых окон домиков доносились разговоры, а возле одного из крылец несколько пионерок развешивали выстиранную одежду."
    "2B шла рядом со мной, никуда не торопясь."
    ns_semyon "Кстати, тебе самой карты нравятся?"
    "Она повернула голову."
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Иначе я бы не играла."
    ns_semyon "А с A2 ты так же спокойно играешь?"
    $ ns_reveal_name('twob')
    ns_twob "Она говорит больше."
    ns_semyon "И, подозреваю, не всё цензурное."
    "Уголок её губ дрогнул."
    $ ns_reveal_name('twob')
    ns_twob "Особенно если проигрывает."
    "Я рассмеялся."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Хочу это увидеть."
    ns_semyon "Позовёте в следующий раз?"
    $ ns_reveal_name('twob')
    ns_twob "Спрошу её."
    "Мы продолжили прогулку."
    "Возле одного из домиков я замедлил шаг, пропуская пионера с ведром воды."
    "2B тоже остановилась, а когда дорожка освободилась, мы снова пошли рядом."
    "У следующей развилки я не стал сразу поворачивать к площади."
    ns_semyon "Ещё немного пройдёмся?"
    ns_semyon "Если ты не спешишь."
    "2B остановилась рядом и посмотрела вдоль дорожки."
    $ ns_reveal_name('twob')
    ns_twob "Успеем обойти следующий домик."
    ns_semyon "Тогда идём."
    "Она поравнялась со мной, и мы продолжили прогулку."
    hide ns_ed_frame
    $ ns_background('ext_square_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Обойдя жилые домики, мы вернулись на площадь."
    "2B достала из кармана колоду и посмотрела на часы."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Нужно найти A2."
    ns_twob "Потом я пойду к эстраде."
    "Я остановился возле той самой скамейки, на которой мы играли."
    ns_semyon "Спасибо за прогулку."
    "Она повернулась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Мне тоже понравилось."
    "Убрав колоду обратно, девушка посмотрела в сторону спортивной площадки."
    $ ns_reveal_name('twob')
    ns_twob "Завтра после обеда у меня, скорее всего, будет свободное время."
    ns_twob "Если ничего не изменится, можем снова пройтись."
    "Я удивлённо посмотрел на неё."
    ns_semyon "С удовольствием."
    $ ns_reveal_name('twob')
    ns_twob "Тогда завтра уточним."
    ns_semyon "Хорошо."
    "Она направилась к аллее, ведущей к спортивной площадке."
    "Я же остался возле скамейки."
    "Прогулка уже запланирована."
    "Осталось только не проспать до обеда."
    "Улыбнувшись, я посмотрел на часы."
    "До вечерних чтений ещё оставалось время."
    "Можно было спокойно прогуляться до эстрады и посмотреть, как там идут последние приготовления."
    jump ns_ed_3_03008
    jump ns_ed_3_01012
