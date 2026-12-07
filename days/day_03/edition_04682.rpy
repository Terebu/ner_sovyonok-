# -*- coding: utf-8 -*-
label ns_ed_3_04682:
    pass
    $ save_name = "Вариант 1 — Дать Девятке одну попытку"
    $ ns_d1_scene_name = "Вариант 1 — Дать Девятке одну попытку"
    $ ns_v611_scene = "Вариант 1 — Дать Девятке одну попытку"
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
    $ ns_edition_flags['day3_save_record'] = 0
    "Я ещё раз посмотрел на своё имя."
    "Пожалуй, если сейчас уйду отсюда, так и не узнав, что скрывается за этой надписью, потом долго буду об этом жалеть."
    ns_semyon "Попробуй."
    ns_semyon "Только один раз."
    "Девятка кивнул и снова поднёс прибор к панели."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_nines "Сейчас…"
    "Я продолжал удерживать створку, пока он занимался светящейся панелью."
    "На экране прибора появилось несколько строк."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    "Девятка нажал кнопку сбоку, после чего под ними возникла тонкая полоска, которая начала постепенно заполняться."
    "Я посмотрел в сторону входа под арку."
    "2B стояла возле стены, прислушиваясь к звукам снаружи."
    "Пока всё было тихо."
    "Я снова перевёл взгляд на прибор."
    "Полоска успела заполниться примерно наполовину."
    "Почему-то вспомнилось, как дома я ждал окончания загрузки какого-нибудь файла."
    "Тогда меня тоже раздражало, когда в самый неподходящий момент всё начинало работать медленнее обычного."
    "Правда, за стеной моей комнаты никогда не бродили говорящие железяки."
    "Снаружи раздался тяжёлый металлический шаг."
    "2B немного наклонилась, выглядывая из-за стены."
    play sound "sound/sfx/far_steps.ogg" noloop volume 0.250000
    ns_edition_voice_1 "Человек…"
    "Я невольно сильнее надавил на створку."
    ns_semyon "Девятка, долго ещё?"
    $ ns_reveal_name('nines')
    ns_nines "Почти закончил."
    "Я посмотрел на экран."
    "Оставалось совсем немного."
    "Девятка старался держать прибор неподвижно, внимательно следя за изменениями на панели."
    "Ещё несколько секунд."
    "Полоска добралась до противоположного края."
    "Раздался короткий звуковой сигнал."
    $ ns_reveal_name('nines')
    ns_nines "Есть!"
    ns_nines "Сохранилась!"
    "Я почувствовал некоторое облегчение."
    "Девятка сразу закрыл запись на приборе и убрал его обратно во внутренний карман куртки."
    ns_semyon "Посмотрим потом?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Сейчас не будем."
    "2B повернулась к нам."
    show expression 'ns_ed_nines automata_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_twob automata_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Закончили?"
    $ ns_reveal_name('nines')
    ns_nines "Да."
    ns_nines "Отключаю."
    "Я ещё раз взглянул на светящиеся буквы."
    "Теперь, по крайней мере, не придётся оставаться здесь ради того, чтобы прочитать их."
    "Осталось только выбраться."
    jump ns_ed_3_04716
    jump ns_ed_3_04704
