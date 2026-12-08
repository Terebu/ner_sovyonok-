# -*- coding: utf-8 -*-
label ns_ed_3_01012:
    pass
    $ save_name = "D3-03A-2 — Реванш"
    $ ns_d1_scene_name = "D3-03A-2 — Реванш"
    $ ns_v611_scene = "D3-03A-2"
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
    $ ns_edition_flags['day3_two_b_walk'] = 1
    ns_semyon "Ну что, пока я непобедим, предлагаю закончить."
    "2B приподняла бровь."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Боишься проиграть следующую партию?"
    ns_semyon "Предпочитаю сохранить положительную статистику."
    show ns_ed_cg ed3_d3cg_02_2b_cards as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    "Она усмехнулась и принялась пересчитывать карты."
    "Я пододвинул к ней несколько оставшихся на скамейке, чтобы ни одна случайно не затерялась между досками."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Дойдя до конца колоды, девушка ещё раз проверила последние карты."
    $ ns_reveal_name('twob')
    ns_twob "Все на месте."
    ns_semyon "Тогда пойдём вернём?"
    ns_semyon "А то A2 ещё решит, что мы её имущество присвоили."
    $ ns_reveal_name('twob')
    ns_twob "Пойдём."
    "Она убрала колоду в карман, и мы поднялись со скамейки."
    "До спортивной площадки добрались обычной аллеей."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    "A2 удалось найти возле ограды."
    "Она сидела на скамейке и завязывала шнурок на кеде."
    "Заметив нас, девушка закончила с обувью и выпрямилась."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "О. Наигралась?"
    "2B достала колоду."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Держи."
    "A2 протянула руку и приняла карты."
    play sound "mods/Nier sovyonok/audio/stock/cards.ogg" noloop volume 0.60000000
    "Первым делом осмотрела их края, после чего быстро пролистнула колоду большим пальцем."
    $ ns_reveal_name('a2')
    ns_a2 "Ничего не потеряла?"
    $ ns_reveal_name('twob')
    ns_twob "Все карты на месте."
    ns_twob "Проверила."
    "A2 убрала колоду в карман."
    "Затем посмотрела на меня."
    $ ns_reveal_name('a2')
    ns_a2 "А ты чего с ней ходишь?"
    "Я немного расправил плечи."
    ns_semyon "Я сегодня выступал в качестве достойного противника."
    $ ns_reveal_name('a2')
    ns_a2 "И кто выиграл?"
    ns_semyon "Я."
    "Девушка повернулась к 2B."
    $ ns_reveal_name('a2')
    ns_a2 "Серьёзно?"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_a2') != ('pioneer_relaxed_gentle_smile',):
        show ns_ed_a2 pioneer_relaxed_gentle_smile as ns_d1_a2 at renpy.get_at_list('ns_d1_a2')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "A2 рассмеялась."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Ну надо же!"
    ns_semyon "Почему вас обеих настолько удивляет моя победа?"
    $ ns_reveal_name('a2')
    ns_a2 "Потому что теперь интересно, как долго ты сможешь ей хвастаться."
    "Она достала колоду обратно и постучала ею по ладони."
    $ ns_reveal_name('a2')
    ns_a2 "В следующий раз втроём сыграем."
    ns_a2 "Посмотрим, какой ты достойный противник."
    "Я посмотрел на 2B."
    ns_semyon "Что скажешь?"
    $ ns_reveal_name('twob')
    ns_twob "Не возражаю."
    ns_twob "Мне всё равно нужен реванш."
    ns_semyon "Чувствую, зря я сюда пришёл."
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_a2') != ('pioneer_relaxed_gentle_smile',):
        show ns_ed_a2 pioneer_relaxed_gentle_smile as ns_d1_a2 at renpy.get_at_list('ns_d1_a2')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "A2 рассмеялась и снова убрала карты."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "Поздно."
    ns_a2 "Уже договорились."
    "В принципе, ничего страшного."
    "Правда, если 2B почти не выдавала своих эмоций, то A2, судя по её нынешнему выражению лица, могла получить огромное удовольствие от одного только моего проигрыша."
    "2B посмотрела на часы."
    $ ns_reveal_name('twob')
    ns_twob "Ладно."
    ns_twob "Мне скоро к эстраде нужно."
    "A2 поднялась со скамейки."
    $ ns_reveal_name('a2')
    ns_a2 "А я ещё побегаю."
    ns_a2 "Увидимся вечером."
    ns_semyon "Давай."
    "Она направилась к спортивной площадке, оставив нас возле ограды."
    "2B повернулась ко мне."
    $ ns_reveal_name('twob')
    ns_twob "Спасибо за игру."
    ns_semyon "И тебе."
    ns_semyon "В следующий раз постараюсь не смотреть на твоё лицо вместо собственных карт."
    $ ns_reveal_name('twob')
    ns_twob "Разумное решение."
    "Она улыбнулась и направилась к основной аллее."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я пошёл рядом."
    ns_semyon "Ты сейчас сразу к эстраде?"
    $ ns_reveal_name('twob')
    ns_twob "Да."
    ns_twob "Хочу проверить, закончили ли с оборудованием."
    ns_semyon "Тогда мне с тобой по пути."
    ns_semyon "Всё равно вечером там собираемся."
    "Мы свернули на дорожку, ведущую к площади."
    "Интересно, насколько сложно будет играть сразу против обеих?"
    "Судя по всему, следующая партия обещала быть гораздо веселее сегодняшней."
    "Хотя не факт, что весело будет именно мне."
    "..."
    "До вечерних чтений ещё оставалось время."
    "Можно было спокойно добраться до эстрады и посмотреть, как там идут последние приготовления."
    "Впрочем, после сегодняшней партии даже перспектива снова увидеть несколько десятков стульев меня уже не особенно огорчала."
    jump ns_ed_3_03008
    jump ns_ed_3_01075
