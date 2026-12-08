# -*- coding: utf-8 -*-
label ns_ed_1_00977:
    pass
    $ save_name = "Сцена 2. За одним столом"
    $ ns_d1_scene_name = "Сцена 2. За одним столом"
    $ ns_v611_scene = "Сцена 2. За одним столом"
    # Музыкальный акцент: Завтрак: оставить разговоры и столовую.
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
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "К столовой мы подошли уже втроём."
    "Возле входа стояла 2B. Она заметила нас ещё до того, как мы поднялись по ступенькам, и перевела взгляд на 6O."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "Ты закончила с цветами?"
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.28)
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
    "6O, кажется, ничуть не смутилась таким ответом."
    "Она довольно кивнула и направилась к двери."
    "9S придержал створку, пропуская её внутрь, а затем придержал дверь и для меня."
    "Я невольно оглянулся на 2B. Та уже направлялась следом."
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "Внутри оказалось довольно шумно."
    "За столами сидели пионеры, разговаривали, звенели ложки и стаканы."
    "Кто-то передавал соседу хлеб, кто-то пытался привлечь внимание товарища через весь зал."
    "Откуда-то доносился смех."
    "Всё это сопровождалось знакомым запахом завтрака."
    "Манная каша."
    "Вот уж кто пережил все изменения в составе лагеря, все перестановки и, кажется, вообще не собирался никуда уходить."
    "Наша бессмертная манка."
    "Я даже невольно усмехнулся."
    "Не хватало только, чтобы она тоже начала представляться каким-нибудь номером."
    "Мы подошли к раздаче."
    "Я взял тарелку каши, несколько кусков хлеба с маслом и стакан чая."
    "Сотрудница столовой поставила передо мной поднос, и я осторожно подхватил его обеими руками."
    "Пока мы двигались вдоль столов, я успел заметить несколько свободных мест, но 9S, стоявший рядом, вдруг посмотрел куда-то в глубину зала."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    ns_nines "О, там места есть!"
    ns_nines "Пойдём."
    "Я последовал за ним."
    "За столом, к которому мы направлялись, сидели две девушки."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.16)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.5)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Обе рыжие, с зелёными глазами и настолько похожими лицами, что я невольно замедлил шаг."
    "Отличались они главным образом причёсками."
    "У одной волосы свободно лежали на плечах, у другой были аккуратно собраны."
    "Судя по всему, передо мной были близняшки."
    "9S остановился возле стола."
    $ ns_reveal_name('nines')
    ns_nines "Доброе утро!"
    ns_nines "Можно к вам?"
    "Девушка с распущенными волосами посмотрела на свободные стулья."
    ns_devola "Если места хватит."
    "Её соседка подвинула тарелку ближе к себе, освобождая пространство."
    ns_popola "Конечно, садитесь."
    "Я поставил поднос на стол и устроился напротив девушек."
    "9S сел рядом со мной, а 6O заняла оставшееся место."
    "Рыжеволосая девушка с распущенными волосами положила ложку на край тарелки и посмотрела на меня."
    ns_devola "А тебя я раньше не видела."
    $ ns_reveal_name('nines')
    ns_nines "Это Семён."
    ns_nines "Наш новенький."
    ns_semyon "Доброе утро."
    ns_devola "Доброе."
    ns_devola "Я Девола."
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
    "Наконец-то имена без цифр и букв."
    "Хотя с внешностью у них была небольшая проблема: если не обращать внимания на причёски, различить сестёр с первого взгляда оказалось бы непросто."
    "Девола заметила, что я продолжаю переводить взгляд между ними."
    $ ns_reveal_name('devola')
    ns_devola "Уже пытаешься запомнить, кто из нас кто?"
    ns_semyon "Стараюсь."
    ns_semyon "Пока получается не очень уверенно."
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
    "Девола, похоже, осталась вполне довольна собственным объяснением и тоже взялась за ложку."
    "Я последовал её примеру."
    "Каша оказалась вполне съедобной."
    "Даже без комочков, что уже можно было считать небольшим достижением лагерной кухни."
    "Затем я сделал глоток чая."
    "И поморщился."
    "Сахара в нём, похоже, не было совсем."
    "Я оглядел стол."
    "Сахарницы нигде не обнаружилось."
    "На соседнем столе тоже."
    "Зато возле раздачи стояла большая ёмкость с сахаром и несколько ложек."
    "До неё было не так уж далеко."
label ns_ed_1_01043:
    pass
    menu:
        "Сходить за сахаром":
            jump ns_ed_1_01046
        "Сначала съесть кашу":
            jump ns_ed_1_01092
label ns_ed_1_01046:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 0
    "Я посмотрел на свой стакан, затем на сахарницу возле раздачи."
    "Пожалуй, откладывать это дело не стоило."
    ns_semyon "Сейчас вернусь."
    "9S немного подвинул стул, пропуская меня."
    "Я поднялся, взял стакан и направился к раздаче."
    "Возле сахарницы стояла беловолосая девушка."
    "Она как раз набирала сахар в собственный стакан."
    "Я остановился рядом, дожидаясь, пока она закончит."
    "Девушка положила в стакан две ложки и только после этого обратила на меня внимание."
    hide ns_d1_nines
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Длинные белые волосы свободно лежали на спине."
    "Рукава рубашки были слегка подвёрнуты, а красный галстук завязан куда менее аккуратно, чем у 2B."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    ns_edition_voice_0 "Тебе тоже?"
    ns_semyon "Ага."
    "Она положила ложку обратно и немного отступила в сторону."
    ns_edition_voice_0 "Давай."
    "Я придвинул стакан, набрал сахара и размешал чай."
    "Сделал небольшой глоток."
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
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я проводил её взглядом."
    "Не особо разговорчивая."
    "Хотя, с другой стороны, знакомиться со всеми подряд возле сахарницы действительно было несколько странно."
    "Всё-таки я пришёл сюда за завтраком, а не на собеседование."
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
    "Похоже, в этом лагере даже короткое знакомство возле сахарницы могло стать поводом для обсуждения."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    jump ns_ed_1_01126
label ns_ed_1_01092:
    pass
    $ ns_edition_flags['day1_sugar_help'] = 1
    "Я посмотрел на стакан с чаем и решил пока оставить его в покое."
    "Ладно."
    "Чай никуда не денется, а холодную манку есть — удовольствие сомнительное."
    "Я взялся за ложку."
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
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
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
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась."
    show expression 'ns_ed_devola pioneer_idle_cheerful' as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Вот видишь?"
    ns_devola "Уже помогло."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Даже 9S, до этого спокойно занимавшийся своим завтраком, не удержался от улыбки."
    "Попола посмотрела на сестру и покачала головой."
    $ ns_reveal_name('popola')
    ns_popola "Не пугай человека."
    ns_popola "Он к нам потом действительно не придёт."
    "После этого она обратилась ко мне уже серьёзнее."
    $ ns_reveal_name('popola')
    ns_popola "А если что, медпункт находится недалеко от площади."
    ns_semyon "Хорошо."
    ns_semyon "Буду знать."
    "Я вернулся к завтраку."
    "Похоже, у местного медицинского персонала имелось собственное чувство юмора."
    "Причём довольно своеобразное."
    "Доев кашу, я вспомнил про чай."
    "Взяв стакан, отправился за сахаром."
    "Возле раздачи уже никого не было, поэтому я спокойно насыпал себе две ложки, размешал и вернулся к столу."
    "Теперь завтрак наконец-то можно было считать полноценным."
    jump ns_ed_1_01126
    jump ns_ed_1_01126
