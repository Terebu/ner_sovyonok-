# -*- coding: utf-8 -*-
label ns_ed_1_00977:
    pass
    $ save_name = "Сцена 2. За одним столом"
    $ ns_d1_scene_name = "Сцена 2. За одним столом"
    $ ns_v611_scene = "Сцена 2. За одним столом"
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
    "Возле входа в столовую стояла 2B."
    "Заметив нас, она убрала руки с груди и посмотрела на 6O."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Ты закончила с цветами?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_sixo pioneer_idle_neutral' as ns_d1_sixo at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    ns_sixo "Да!"
    ns_sixo "Кстати, представляешь, ещё два распустились!"
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    $ ns_reveal_name('sixo')
    ns_sixo "Я тебе потом покажу!"
    $ ns_reveal_name('twob')
    ns_twob "Если будет время."
    "6O удовлетворённо кивнула и поднялась по ступенькам."
    "9S придержал для неё дверь, пропустив заодно и меня."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "Стоило войти внутрь, как я почувствовал знакомый запах манной каши."
    "Вот уж кто пережил все изменения в составе лагеря."
    "Наша бессмертная манка."
    "Мы подошли к раздаче."
    "Получив тарелку каши, хлеб с маслом и стакан чая, я принялся искать свободное место."
    "9S, стоявший рядом, заметил кого-то в глубине зала."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, там места есть!"
    ns_nines "Пойдём."
    "Я последовал за ним."
    "За столом, к которому мы направлялись, сидели две девушки."
    "Обе рыжие, с зелёными глазами и настолько похожими лицами, что я невольно замедлил шаг."
    "Отличались они главным образом причёсками."
    "У одной волосы были распущены и лежали на плечах, у другой выглядели значительно аккуратнее."
    "9S остановился возле стола."
    $ ns_reveal_name('nines')
    ns_nines "Доброе утро!"
    ns_nines "Можно к вам?"
    "Девушка с распущенными волосами посмотрела на свободные стулья."
    ns_edition_voice_0 "Если места хватит."
    "Её соседка подвинула свою тарелку ближе к себе."
    ns_edition_voice_0 "Конечно, садитесь."
    "Я поставил поднос на стол и устроился напротив них."
    "9S сел рядом со мной, а 6O заняла оставшееся место."
    "Рыжеволосая девушка положила ложку на край тарелки и посмотрела на меня."
    ns_edition_voice_0 "А тебя я раньше не видела."
    $ ns_reveal_name('nines')
    ns_nines "Это Семён."
    ns_nines "Наш новенький."
    ns_semyon "Доброе утро."
    ns_edition_voice_0 "Доброе."
    ns_edition_voice_0 "Я Девола."
    "Она слегка толкнула локтем сидевшую рядом девушку."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "А это моя сестра."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Попола."
    ns_popola "Приятно познакомиться, Семён."
    "Я посмотрел сначала на одну, затем на другую."
    ns_semyon "Взаимно."
    "Девола и Попола."
    "Наконец-то имена без цифр."
    "Девола заметила, что я продолжаю переводить взгляд между ними."
    $ ns_reveal_name('devola')
    ns_devola "Уже пытаешься запомнить, кто из нас кто?"
    ns_semyon "Стараюсь."
    $ ns_reveal_name('devola')
    ns_devola "Ничего, привыкнешь."
    ns_devola "Хотя некоторые до сих пор путают."
    "Попола посмотрела на сестру."
    $ ns_reveal_name('popola')
    ns_popola "Особенно когда ты намеренно на это не обращаешь внимания."
    $ ns_reveal_name('devola')
    ns_devola "А что?"
    ns_devola "Человек со мной разговаривает."
    ns_devola "Зачем его перебивать?"
    "Попола покачала головой и вернулась к завтраку."
    "Девола, довольная собственным объяснением, тоже взялась за ложку."
    "Я попробовал кашу."
    "На удивление, без комочков."
    "Затем сделал глоток чая и поморщился."
    "Сахара в нём, похоже, не было совсем."
    "Я оглядел стол, но сахарницы нигде не обнаружил."
    "На соседнем столе она тоже отсутствовала."
    "Зато возле раздачи стояла большая ёмкость с сахаром и несколько ложек."
    "К ней как раз подошла незнакомая беловолосая девушка."
label ns_ed_1_01043:
    pass
    menu:
        "Сходить за сахаром":
            jump ns_ed_1_01046
        "Сначала съесть кашу, пока не остыла":
            jump ns_ed_1_01092
label ns_ed_1_01046:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 0
    "Я взял стакан и поднялся из-за стола."
    ns_semyon "Сейчас вернусь."
    "9S немного подвинул стул, пропуская меня."
    "Подойдя к раздаче, я остановился возле девушки, которая как раз набирала сахар."
    hide ns_d1_nines
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_devola
    $ renpy.with_statement(Dissolve(.55), always=True)
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Длинные белые волосы свободно лежали у неё на спине."
    "Рукава рубашки были слегка подвёрнуты, а галстук завязан гораздо менее аккуратно, чем у 2B."
    "Девушка положила в стакан две ложки сахара и только тогда обратила на меня внимание."
    ns_edition_voice_0 "Тебе тоже?"
    ns_semyon "Ага."
    "Она положила ложку обратно в сахарницу и отступила в сторону."
    ns_edition_voice_0 "Давай."
    "Я насыпал в чай сахар, размешал его и попробовал."
    "Теперь жить можно."
    "Девушка тем временем взяла свой стакан, но уходить не спешила."
    "Она внимательно посмотрела на меня."
    ns_edition_voice_0 "Раньше тебя здесь не было."
    ns_semyon "Сегодня приехал."
    ns_edition_voice_0 "Понятно."
    "Она уже повернулась, собираясь уйти, когда я решил всё-таки представиться."
    ns_semyon "Кстати, Семён."
    "Девушка остановилась и посмотрела на меня через плечо."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    ns_a2 "A2."
    "Ну конечно."
    "Я уже начал привыкать к нормальным именам."
    ns_semyon "Приятно познакомиться."
    $ ns_reveal_name('a2')
    ns_a2 "Угу."
    "Она направилась к своему столу."
    "Я проводил её взглядом."
    "Не особо разговорчивая."
    "Хотя, с другой стороны, знакомиться со всеми подряд возле сахарницы действительно было несколько странно."
    "Я вернулся к нашему столу."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    "9S немного подвинулся, позволяя мне сесть."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "Ты уже с A2 познакомился?"
    "Я поставил стакан рядом с тарелкой."
    ns_semyon "Если обмен именами можно считать знакомством, то да."
    "Девола посмотрела в сторону стола, за которым теперь сидела A2."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Для неё это вполне полноценное знакомство."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    ns_devola "А что?"
    ns_devola "Я же ничего плохого не сказала."
    "Я усмехнулся и вернулся к завтраку."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    jump ns_ed_1_01126
label ns_ed_1_01092:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 1
    "Я оставил стакан на столе и взялся за ложку."
    "Ладно."
    "Чай никуда не денется, а холодную манку есть — удовольствие сомнительное."
    "Девола тем временем отодвинула пустую тарелку и посмотрела на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Попола, ты сегодня в медпункте до обеда?"
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Нужно ещё проверить, что у нас осталось из перевязочных материалов."
    $ ns_reveal_name('devola')
    ns_devola "Тогда я с тобой."
    ns_devola "Вчера в шкафу так и не разобралась."
    "Услышав про медпункт, я поднял голову."
    ns_semyon "Так вы обе в медпункте работаете?"
    "Попола повернулась ко мне."
    $ ns_reveal_name('popola')
    ns_popola "Да."
    ns_popola "Если что-нибудь понадобится, можешь обращаться к нам."
    "Девола придвинула к себе стакан."
    $ ns_reveal_name('devola')
    ns_devola "Хотя лучше, конечно, чтобы ничего не понадобилось."
    ns_semyon "Почему?"
    ns_semyon "Плохо лечите?"
    "Девола на мгновение замерла со стаканом в руке."
    "Затем поставила его обратно и посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Ну всё, Попола."
    ns_devola "Первый день, а нашу квалификацию уже ставят под сомнение."
    "Попола улыбнулась."
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Полагаю, Семён просто пошутил."
    ns_semyon "Исключительно в научных целях."
    $ ns_reveal_name('devola')
    ns_devola "Тогда ради науки можем провести полный медицинский осмотр."
    ns_devola "Начнём с самого неприятного."
    "Я положил ложку на край тарелки."
    ns_semyon "Я внезапно почувствовал себя совершенно здоровым."
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот видишь?"
    ns_devola "Уже помогло."
    "Даже 9S, до этого спокойно занимавшийся своим завтраком, не удержался от улыбки."
    "Попола посмотрела на сестру и покачала головой."
    $ ns_reveal_name('popola')
    ns_popola "Не пугай человека."
    ns_popola "Он к нам потом действительно не придёт."
    "После этого она обратилась ко мне."
    $ ns_reveal_name('popola')
    ns_popola "А если серьёзно, медпункт находится недалеко от площади."
    ns_semyon "Хорошо."
    ns_semyon "Буду знать."
    "Доев кашу, я вспомнил про чай."
    "Взяв стакан, отправился за сахаром."
    "Возле раздачи уже никого не было, поэтому я спокойно насыпал себе две ложки и вернулся к столу."
    jump ns_ed_1_01126
    jump ns_ed_1_01126
