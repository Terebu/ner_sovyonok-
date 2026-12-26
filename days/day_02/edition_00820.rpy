# -*- coding: utf-8 -*-
label ns_ed_2_00820:
    pass
    $ save_name = "D2R2-02A — У каждого свои планы"
    $ ns_d1_scene_name = "D2R2-02A — У каждого свои планы"
    $ ns_v611_scene = "D2R2-02A"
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
    $ ns_play_music('so_good_to_be_careless', fadein=1.5, loop=True)
    hide ns_ed_frame
    $ ns_background('ext_houses_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 5903: Переход: мягкое затемнение
    # DOCX служебная ремарка, абзац 5905: Фон: ext_path_day — лагерная дорожка у жилых домиков, полдень (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 5906: Музыка: спокойная дневная лагерная тема БЛ
    # DOCX 3.0: абзац 5907
    "Выйдя с тропинки к домикам, я глянул на часы."
    # DOCX 3.0: абзац 5908
    "С утра казалось, что успею и к 6O, и к площадке, и обратно в библиотеку — но разговоры у доски, возня с цветком и прогулка за оградой съели куда больше времени, чем я рассчитывал."
    # DOCX 3.0: абзац 5909
    "До обеда оставалось всего ничего."
    # DOCX 3.0: абзац 5910
    "Тащиться сейчас в библиотеку не имело смысла: 21O наверняка уже сама собирается в столовую."
    # DOCX 3.0: абзац 5911
    "Я проверил, на месте ли карандаш и сложенный черновик в нагрудном кармане, потом машинально коснулся бокового кармана шорт."
    # DOCX 3.0: абзац 5912
    "Бумажный свёрток с холодной пластинкой лежал на месте."
    # DOCX 3.0: абзац 5913
    "Покажу Девятке вечером — или раньше, если пересечёмся."
    # DOCX 3.0: абзац 5914
    "Я поправил галстук и зашагал к столовой."
    # DOCX 3.0: абзац 5915
    "У ближайшей развилки из-за кустов донеслись знакомые голоса."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5916
    ns_devola "Ну так давай сразу после обеда и порепетируем."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5917
    ns_popola "Сразу после обеда не выйдет."
    # DOCX 3.0: абзац 5917
    ns_popola "Я же говорила про волейбол."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5918
    ns_devola "И долго вы там будете мяч гонять?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5919
    ns_popola "Договорились на час."
    # DOCX 3.0: абзац 5919
    ns_popola "Если, конечно, девчонки не решат устроить чемпионат лагеря до темноты."
    # DOCX 3.0: абзац 5920
    "Я сбавил шаг, чтобы не влететь в них на повороте, и через пару мгновений из-за густых кустов сирени действительно вышли Девола и Попола."
    # DOCX 3.0: абзац 5921
    "Шли они не спеша, в ногу, спокойно перекидываясь фразами по дороге к столовой."
    # DOCX служебная ремарка, абзац 5922: Спрайт: Девола и Попола — в пионерской форме (без повязок и визоров), неспешно идут к столовой, переговариваясь
    # DOCX 3.0: абзац 5923
    "Я прибавил шагу, догоняя их."
    # DOCX 3.0: абзац 5924
    ns_semyon "Добрый день, товарищи артисты!"
    # DOCX 3.0: абзац 5925
    "Девола обернулась первой."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5926
    ns_devola "О, Семён!"
    # DOCX 3.0: абзац 5926
    ns_devola "Уже соскучился по нашему концерту?"
    # DOCX 3.0: абзац 5927
    ns_semyon "Ещё не успел."
    # DOCX 3.0: абзац 5927
    ns_semyon "Хотя под вашу вчерашнюю песню просыпаться сегодня было бы куда приятнее, чем под скрип кровати."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5928
    "Попола улыбнулась и сбавила шаг, пропуская меня рядом."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5929
    ns_popola "Опять проспал?"
    # DOCX 3.0: абзац 5930
    ns_semyon "Почему сразу «опять»?"
    # DOCX 3.0: абзац 5930
    ns_semyon "Я здесь всего второй день!"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5931
    ns_devola "Значит, ты феноменально быстро заработал себе репутацию."
    # DOCX 3.0: абзац 5932
    ns_semyon "Отлично."
    # DOCX 3.0: абзац 5932
    ns_semyon "Сарафанное радио тут работает лучше лагерного громкоговорителя."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5933
    "Попола тихо рассмеялась."
    # DOCX 3.0: абзац 5934
    "Мы пошли дальше втроём, и я тут же достал из кармана свой черновик."
    # DOCX 3.0: абзац 5935
    ns_semyon "Кстати, я вас как раз искал."
    # DOCX 3.0: абзац 5935
    ns_semyon "Вы сегодня вечером выступаете?"
    # DOCX 3.0: абзац 5936
    "Девола скосила взгляд на бумагу."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5937
    ns_devola "Да, я утром сказала 21O, что мы можем сыграть пару песен."
    # DOCX 3.0: абзац 5938
    "Попола удивлённо повернулась к сестре."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5939
    ns_popola "Ты уже записала нас?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5940
    ns_devola "Предварительно!"
    # DOCX 3.0: абзац 5940
    ns_devola "Я честно сказала, что сначала с тобой согласую."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5941
    ns_popola "А, ну тогда ладно."
    # DOCX 3.0: абзац 5942
    "Она на мгновение задумалась и кивнула сестре."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5943
    ns_popola "Вечером я свободна."
    # DOCX 3.0: абзац 5943
    ns_popola "Только репетировать смогу уже после волейбола."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5944
    ns_devola "Договорились."
    # DOCX 3.0: абзац 5944
    ns_devola "Приходи после игры прямо к эстраде, я пока гитару принесу и настрою."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5945
    ns_popola "Хорошо."
    # DOCX 3.0: абзац 5945
    ns_popola "Только давай заранее решим, что именно играем."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5946
    ns_devola "Может, две вчерашние?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5947
    ns_popola "Первую можно."
    # DOCX 3.0: абзац 5947
    ns_popola "А вместо второй лучше взять что-нибудь поживее — сегодня всё-таки играем не вдвоём для себя, а на весь лагерь."
    # DOCX 3.0: абзац 5948
    "Я вспомнил тихую мелодию, которой они вчера закончили вечер."
    # DOCX 3.0: абзац 5949
    "В темноте пустой эстрады она звучала идеально — даже слишком лично, чтобы пускать её под гомон и хлопки всего лагеря."
    # DOCX 3.0: абзац 5950
    "Попола была абсолютно права: для тихого вечера на двоих и одного случайного слушателя та песня подходила идеально, а вот на общем концерте перед всем лагерем её просто затопчут перешёптываниями и шорохом."
    # DOCX 3.0: абзац 5951
    "Для публики действительно нужно что-то бодрее и заметнее."
    # DOCX 3.0: абзац 5952
    ns_semyon "А сколько по времени у вас займёт номер?"
    # DOCX 3.0: абзац 5953
    "Девола с притворным удивлением глянула на меня."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5954
    ns_devola "Погоди, ты теперь ещё и режиссёр концерта?"
    # DOCX 3.0: абзац 5955
    ns_semyon "Пока просто слежу, чтобы на сцену не вытолкали кого-нибудь случайно."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5956
    ns_devola "Это ещё как?"
    # DOCX 3.0: абзац 5957
    "Я развернул лист и показал им записи."
    # DOCX 3.0: абзац 5958
    ns_semyon "Утром выяснилось, что помощников по площадке и выступающих свалили в один столбик."
    # DOCX 3.0: абзац 5958
    ns_semyon "Вот теперь хожу и разбираю, кто на что реально подписывался."
    # DOCX 3.0: абзац 5959
    "Попола заглянула в лист."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5960
    ns_popola "А-а, вот откуда там наши имена."
    # DOCX 3.0: абзац 5961
    "Девола ткнула пальцем в строчку ниже."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5962
    ns_devola "Стоп."
    # DOCX 3.0: абзац 5962
    ns_devola "A2 тоже собралась на сцену?"
    # DOCX 3.0: абзац 5963
    ns_semyon "Нет."
    # DOCX 3.0: абзац 5963
    ns_semyon "Она вызвалась таскать скамейки."
    # DOCX 3.0: абзац 5964
    "Девола остановилась посреди дорожки с искренним сожалением на лице."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5965
    ns_devola "Ну вот, какая потеря для искусства."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5966
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5967
    ns_devola "А что?"
    # DOCX 3.0: абзац 5967
    ns_devola "Я бы в первый ряд села на это посмотреть!"
    # DOCX 3.0: абзац 5968
    "Я рассмеялся."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5969
    ns_semyon "Я ей примерно так же сказал."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5970
    ns_devola "И что она ответила?"
    # DOCX 3.0: абзац 5971
    ns_semyon "Предложила мне самому выйти и выступить."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5972
    "Девола довольно улыбнулась и пошла дальше."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5973
    ns_devola "А девушка-то дело говорит."
    # DOCX 3.0: абзац 5974
    "Такими темпами я к вечеру и правда сам окажусь в этом списке — причём без права обжалования."
    # DOCX 3.0: абзац 5975
    "Я придержал бумагу, чтобы её не рвал ветер."
    # DOCX 3.0: абзац 5976
    ns_semyon "Так что пишу про вас?"
    # DOCX 3.0: абзац 5976
    ns_semyon "Две песни?"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5977
    ns_popola "Минут на восемь, если без лишних пауз."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5978
    ns_devola "Ставь десять!"
    # DOCX 3.0: абзац 5978
    ns_devola "Вдруг мне между песнями захочется торжественно поблагодарить зрителей за тёплый приём."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5979
    ns_popola "Главное, чтобы благодарность не вышла длиннее самих песен."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5980
    ns_devola "Ничего обещать не могу!"
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 5981
    "Попола рассмеялась, а я притормозил у пустой скамейки вдоль дорожки и разложил черновик на спинке, чтобы писать нормально, а не на весу."
    # DOCX 3.0: абзац 5982
    ns_semyon "Итак: две песни, до десяти минут."
    # DOCX 3.0: абзац 5982
    ns_semyon "Участвуете обе?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5983
    ns_devola "Да."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5984
    ns_popola "Да, обе."
    # DOCX 3.0: абзац 5984
    ns_popola "После волейбола успеем прогнать."
    # DOCX 3.0: абзац 5985
    "Я достал карандаш и аккуратно вписал напротив их имён:"
    # DOCX 3.0: абзац 5986
    "«Девола и Попола — совместное выступление. Две песни, до десяти минут. Обе подтвердили участие»."
    # DOCX 3.0: абзац 5987
    "И строчкой ниже добавил про репетицию после волейбола."
    # DOCX 3.0: абзац 5988
    "Девола заглянула мне через плечо."
    # DOCX 3.0: абзац 5989
    ns_devola "Ого, прямо официальный документ!"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5990
    ns_semyon "Могу ещё круглую печать шлёпнуть, да вот беда — в карман не влезла."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5991
    ns_devola "Тогда подпись подделаем."
    # DOCX 3.0: абзац 5992
    "Попола взяла сестру под руку и потянула дальше."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 5993
    ns_popola "Пошли уже, а то вместо репетиции будем объяснять Белой, зачем мы подделываем лагерные ведомости."
    # DOCX 3.0: абзац 5994
    ns_devola "Между прочим, это уже готовый сюжет для сценки."
    # DOCX 3.0: абзац 5995
    ns_semyon "Боюсь, такую сценку придётся согласовывать дольше, чем весь концерт."
    # DOCX 3.0: абзац 5996
    "Я убрал карандаш, сложил лист по сгибу, и мы пошли к столовой."
    # DOCX 3.0: абзац 5997
    ns_semyon "Кстати, Девола, а ты сама в волейбол не пойдёшь?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 5998
    ns_devola "Иногда играю, но сегодня пас."
    # DOCX 3.0: абзац 5998
    ns_devola "Хочу после обеда спокойно поваляться, а потом без спешки покрутить гитару."
    # DOCX 3.0: абзац 5999
    "Попола легонько толкнула её плечом."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6000
    ns_popola "Правильно."
    # DOCX 3.0: абзац 6000
    ns_popola "А то в прошлый раз ты полчаса доказывала всей площадке, что мяч обязан был полететь в другую сторону."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6001
    ns_devola "Да он действительно должен был туда полететь!"
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6002
    ns_popola "Ты сама его в сетку отправила."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_serious',):
        show ns_ed_devola pioneer_idle_serious as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 6003
    "Девола секунду подумала."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6004
    ns_devola "Вот поэтому сегодня я выбираю искусство."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 6005
    "Забавная всё-таки штука: вчера, глядя на них в медпункте и на эстраде, мне казалось, что эти две вообще неразлучны и всё на свете делают синхронно, как отражения в зеркале."
    # DOCX 3.0: абзац 6006
    "А сегодня выяснилось, что у каждой есть вполне самостоятельные планы, которые спокойно расходятся на полдня: у Пополы волейбол со своей компанией, у Деволы тихий час и гитара — и при этом вечером они без всяких споров снова встретятся на одной сцене."
    # DOCX 3.0: абзац 6007
    "Наверное, так и выглядят нормальные близкие отношения, когда людям не надо приклеиваться друг к другу намертво."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 6008: Фон: ext_dining_hall_near_day — крыльцо столовой перед обедом (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 6009: Звук: голоса пионеров, звон посуды из открытого окна
    # DOCX 3.0: абзац 6010
    "У крыльца столовой уже собирался народ."
    # DOCX 3.0: абзац 6011
    "Из распахнутого окна потянуло таким густым запахом горячего супа, что я моментально вспомнил — завтрак-то я сегодня благополучно проспал."
    # DOCX 3.0: абзац 6012
    "Живот тут же выдал длинную и выразительную трель."
    # DOCX 3.0: абзац 6013
    "Девола повернулась ко мне с невинным видом."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6014
    ns_devola "Это сейчас кто сказал?"
    # DOCX 3.0: абзац 6015
    ns_semyon "Не я."
    # DOCX 3.0: абзац 6015
    ns_semyon "Внутренние органы пытаются выйти на связь с кухней."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 6016
    "Девола рассмеялась."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.5)
    show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6017
    ns_popola "Ты с утра не ел, что ли?"
    # DOCX 3.0: абзац 6018
    ns_semyon "Не успел."
    # DOCX 3.0: абзац 6018
    ns_semyon "Пока проснулся, пока со списком возились — вот и обед."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6019
    ns_popola "Ну, осталось совсем немного потерпеть."
    # DOCX 3.0: абзац 6020
    "Мы поднялись на крыльцо и встали у перил."
    # DOCX 3.0: абзац 6021
    "Девола кивнула на дорожку."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6022
    ns_devola "Глянь, Попола, вон твоя команда идёт."
    # DOCX 3.0: абзац 6023
    "К столовой приближались несколько девчонок; одна заметила Пополу и помахала ей."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6024
    ns_popola "Сбегаю уточню, во сколько собираемся."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6024
    ns_popola "Занимай места, если раньше зайдёшь."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6025
    ns_devola "Хорошо."
    # DOCX служебная ремарка, абзац 6026: Спрайт: Попола спускается с крыльца к подругам; Девола остаётся рядом с Семёном
    # DOCX 3.0: абзац 6027
    "Девола облокотилась на перила."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6028
    ns_devola "Хоть бы они там не зависли до самого вечера."
    # DOCX 3.0: абзац 6029
    ns_semyon "Боишься остаться без солистки?"
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6030
    ns_devola "Боюсь, что она вернётся и вместо распевки будет полчаса пересказывать каждую подачу."
    # DOCX 3.0: абзац 6031
    "Я глянул на Пополу — та уже оживлённо что-то обсуждала с девчонками, то и дело поглядывая на часы."
    # DOCX 3.0: абзац 6032
    ns_semyon "Зато готов новый хит."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6033
    ns_devola "«Баллада о потерянном мяче»?"
    # DOCX 3.0: абзац 6033
    ns_devola "Надо записать."
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.25
    # DOCX служебная ремарка, абзац 6034: Звук: лагерный горн на обед
    # DOCX 3.0: абзац 6035
    "Со стороны центральной площади раздался протяжный сигнал горна на обед, и вся галдящая толпа у крыльца, мгновенно забыв про свои разговоры, дружно хлынула к распахнутым дверям столовой."
    # DOCX 3.0: абзац 6036
    "Попола быстро попрощалась с девчонками и взбежала обратно по ступенькам."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6037
    ns_popola "Всё, через двадцать минут после обеда встречаемся на площадке."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6038
    ns_devola "Значит, я спокойно успею полежать."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6039
    ns_popola "Только не проспи."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6040
    ns_devola "Ну уж нет, я же не Семён."
    # DOCX 3.0: абзац 6041
    ns_semyon "Мы знакомы сутки с копейками, а ощущение такое, будто вы надо мной уже лет пять шефствуете."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 6042
    "Попола рассмеялась, а Девола просто довольно улыбнулась — спорить она явно не собиралась."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    # DOCX служебная ремарка, абзац 6043: Фон: int_dining_hall_day — столовая в обед, шумно и светло (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 6044: Звук: гул голосов, стук ложек и подносов
    # DOCX 3.0: абзац 6045
    "Внутри стоял плотный обеденный гул: голоса сливались в один непрерывный шум, звенели алюминиевые ложки, со скрипом двигались стулья, а у стойки раздачи то и дело просили передать чистый поднос."
    # DOCX 3.0: абзац 6046
    "Над глубокими кастрюлями поднимался густой пар, и пока мы продвигались в очереди, я вытягивал шею, пытаясь разглядеть, что сегодня дают на второе."
    # DOCX 3.0: абзац 6047
    "Когда парень впереди наконец отошёл, картина оказалась более чем обнадёживающей: горячий суп, приличная порция макарон с гуляшом и стаканы тёмного компота."
    # DOCX 3.0: абзац 6048
    "Я забрал поднос и отошёл в сторону подождать сестёр."
    # DOCX 3.0: абзац 6049
    "Девола с подносом быстро высмотрела два свободных стула неподалёку от волейбольной компании."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6050
    ns_devola "Попола, давай туда."
    # DOCX 3.0: абзац 6051
    "Попола глянула на меня с лёгким сожалением."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6052
    ns_popola "Семён, там только два места."
    # DOCX 3.0: абзац 6053
    "Я оглядел зал и сразу заметил 21O за соседним столом."
    # DOCX 3.0: абзац 6054
    ns_semyon "Не переживайте, вон 21O одна сидит."
    # DOCX 3.0: абзац 6054
    ns_semyon "Мне всё равно надо с ней по списку свериться."
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 6055
    ns_devola "Ну, продуктивного совещания!"
    # DOCX 3.0: абзац 6056
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 6056
    ns_semyon "Приятного аппетита."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 6057
    ns_popola "И тебе."
    # DOCX 3.0: абзац 6058
    "Мы разошлись."
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 6059
    "Я пробрался между столами к 21O, которая уже спокойно ела суп, и поставил поднос на край."
    # DOCX служебная ремарка, абзац 6060: Спрайт: 21O — в пионерской форме (без повязок и визора), поднимает взгляд от тарелки
    # DOCX 3.0: абзац 6061
    ns_semyon "Не занято?"
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.84)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6062
    ns_twentyone "Нет, садись."
    # DOCX 3.0: абзац 6063
    "Я сел напротив и первым делом взялся за ложку."
    # DOCX 3.0: абзац 6064
    "Суп."
    # DOCX 3.0: абзац 6065
    "После первых пяти ложек мир вокруг резко перестал быть враждебным и снова обрёл нормальные очертания."
    # DOCX 3.0: абзац 6066
    "Горячий бульон, обычная лагерная еда и возможность наконец спокойно присесть на стул работали куда лучше любых организационных совещаний и списков."
    # DOCX 3.0: абзац 6067
    "21O тем временем заметила торчащий из моего кармана карандаш."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6068
    ns_twentyone "Успел поговорить с 6O?"
    # DOCX 3.0: абзац 6069
    ns_semyon "Ага."
    # DOCX 3.0: абзац 6069
    ns_semyon "И с A2 ещё раз пересеклись, и с сёстрами по дороге сюда."
    # DOCX 3.0: абзац 6070
    "21O отложила ложку."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6071
    ns_twentyone "Что удалось выяснить?"
    # DOCX 3.0: абзац 6072
    "Я глянул на свой плотно заставленный поднос — разворачивать бумагу рядом с полной тарелкой супа было рискованно."
    # DOCX 3.0: абзац 6073
    ns_semyon "Сейчас покажу."
    # DOCX 3.0: абзац 6073
    ns_semyon "Дай только суп прикончу, а то придётся потом отстирывать нашу программу."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6074
    ns_twentyone "Разумно."
    # DOCX 3.0: абзац 6075
    "Она вернулась к своей тарелке."
    # DOCX 3.0: абзац 6076
    "За соседним столом кто-то громко возмущался количеством варёного лука, ещё дальше спорили за последнюю горбушку хлеба, а я был настолько голоден, что готов был съесть суп вместе с луком и добавкой."
    # DOCX 3.0: абзац 6077
    "Доев, я отодвинул пустую тарелку, достал черновик и развернул его на свободном краю стола перед 21O."
    # DOCX 3.0: абзац 6078
    "Она сразу заметила неровный оторванный край внизу."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6079
    ns_twentyone "Что случилось с листом?"
    # DOCX 3.0: абзац 6080
    ns_semyon "Полоска бумаги понадобилась."
    # DOCX 3.0: абзац 6080
    ns_semyon "Там всё равно пусто было."
    # DOCX 3.0: абзац 6081
    "21O перевернула лист, убедилась, что ни одна строчка не пострадала, и начала читать."
    # DOCX 3.0: абзац 6082
    "Возле имени 6O она задержалась."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6083
    ns_twentyone "Значит, только оформление?"
    # DOCX 3.0: абзац 6084
    ns_semyon "Да."
    # DOCX 3.0: абзац 6084
    ns_semyon "Хочет выставить у сцены цветы в горшках — срезать ей жалко."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6085
    ns_twentyone "А тележка освободится после скамеек…"
    # DOCX 3.0: абзац 6086
    ns_semyon "Точно."
    # DOCX 3.0: абзац 6086
    ns_semyon "Когда именно — A2 не знает, отправила к 2B."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6087
    ns_twentyone "Значит, согласуем время с 2B."
    # DOCX 3.0: абзац 6088
    "Она спустилась глазами к записи о сёстрах."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6089
    ns_twentyone "Две песни, до десяти минут."
    # DOCX 3.0: абзац 6089
    ns_twentyone "Хорошо."
    # DOCX 3.0: абзац 6090
    "Я переключился на макароны с гуляшом."
    # DOCX 3.0: абзац 6091
    ns_semyon "А у тебя как?"
    # DOCX 3.0: абзац 6091
    ns_semyon "Кто-нибудь ещё нашёлся?"
    # DOCX 3.0: абзац 6092
    ns_twentyone "Двое из утреннего списка сами заходили в библиотеку."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6093
    "Она указала на две пустые строчки."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6094
    ns_twentyone "Один готов помочь расставить стулья и скамейки."
    # DOCX 3.0: абзац 6094
    ns_twentyone "Второй пока не уверен — у него могут появиться дела, обещал ответить позже."
    # DOCX 3.0: абзац 6095
    ns_semyon "То есть второго оставляем под вопросом?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6096
    ns_twentyone "Да."
    # DOCX 3.0: абзац 6097
    "Я протянул ей карандаш."
    # DOCX 3.0: абзац 6098
    "21O разложила лист перед собой, прижала край свободной рукой и ровным мелким почерком вписала новые пометки."
    # DOCX 3.0: абзац 6099
    "Я тем временем расправлялся с макаронами — пару раз пришлось отодвигать поднос к самому краю, чтобы не задеть её локтем, но мы быстро притёрлись."
    # DOCX 3.0: абзац 6100
    "Закончив, она ещё раз проверила написанное сверху донизу и вернула мне карандаш."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6101
    ns_twentyone "Остальное пока без изменений."
    # DOCX 3.0: абзац 6102
    "Я посмотрел на свежие строчки, которые ровным почерком вывела 21O."
    # DOCX 3.0: абзац 6103
    "Вопросительных знаков на обороте и правда стало заметно меньше, и наш рабочий черновик наконец перестал напоминать ребус — хотя до чистой афиши, которую не стыдно показать Белой, оставалось ещё несколько уточнений."
    # DOCX 3.0: абзац 6104
    ns_semyon "Уже похоже на нормальный документ."
    # DOCX 3.0: абзац 6105
    ns_twentyone "Осталось зафиксировать точное время подготовки."
    # DOCX 3.0: абзац 6106
    "Я убрал лист и карандаш обратно в карман."
    # DOCX 3.0: абзац 6107
    "Остаток обеда прошёл на удивление мирно."
    # DOCX 3.0: абзац 6108
    "21O изредка поглядывала в окно, явно прикидывая свои библиотечные дела на вторую половину дня, а я, разделавшись с гуляшом, допил компот и принялся старательно вылавливать ложкой со дна стакана размокшие кусочки сушёных яблок."
    # DOCX 3.0: абзац 6109
    "Вот теперь я отлично понимал, чем вчера с таким сосредоточенным видом занимался за столом Девятка — занятие и правда затягивает."
    # DOCX 3.0: абзац 6110
    "Как только я положил ложку на поднос, возле нашего стола остановилась 2B."
    # DOCX служебная ремарка, абзац 6111: Спрайт: 2B — в пионерской форме (без повязок и визора), сдержанная и собранная
    # LIT3: physical entrance/return at source paragraph 6112
    if (not renpy.showing('ns_d1_twob')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
        if renpy.showing('ns_d1_twob'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_twob as ns_d1_twob at Transform(xpos=(.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_twob as ns_d1_twob at ns_middle((.5 + 0) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_nines'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_nines as ns_d1_nines at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_nines as ns_d1_nines at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_a2'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_a2 as ns_d1_a2 at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_a2 as ns_d1_a2 at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_sixo'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_sixo as ns_d1_sixo at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_sixo as ns_d1_sixo at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_twentyone'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_twentyone as ns_d1_twentyone at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_twentyone as ns_d1_twentyone at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_white'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_white as ns_d1_white at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_white as ns_d1_white at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_devola'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_devola as ns_d1_devola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_devola as ns_d1_devola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        if renpy.showing('ns_d1_popola'):
            if ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)) > 3:
                show ns_ed_popola as ns_d1_popola at Transform(xpos=(.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)), xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=config.screen_width * .95 / (945.0 * ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0))))
            else:
                show ns_ed_popola as ns_d1_popola at ns_middle((.5 + (1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0)) / ((1 if renpy.showing('ns_d1_twob') else 0) + (1 if renpy.showing('ns_d1_nines') else 0) + (1 if renpy.showing('ns_d1_a2') else 0) + (1 if renpy.showing('ns_d1_sixo') else 0) + (1 if renpy.showing('ns_d1_twentyone') else 0) + (1 if renpy.showing('ns_d1_white') else 0) + (1 if renpy.showing('ns_d1_devola') else 0) + (1 if renpy.showing('ns_d1_popola') else 0)))
        $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 6112
    ns_twob "21O, найдётся минута?"
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6113
    ns_twentyone "Да."
    hide ns_d1_devola
    hide ns_d1_popola
    hide ns_d1_twentyone
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.28)
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6113
    ns_twentyone "Что по площадке?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 6114
    ns_twob "Я осмотрела эстраду."
    # DOCX 3.0: абзац 6114
    ns_twob "Начать подготовку можно ровно в три часа — до этого там идут репетиции других отрядов."
    # DOCX 3.0: абзац 6115
    "Я глянул на наручные часы и быстро прикинул в уме: до трёх оставалось больше часа чистого времени, так что бежать на эстраду прямо сейчас с полным желудком не придётся."
    # DOCX 3.0: абзац 6116
    ns_twentyone "Хорошо."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6116
    ns_twentyone "Я предупрежу тех, с кем уже есть договорённость."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 6117
    ns_twob "И остальных пока не дёргай, пока не поймём точный объём работы."
    # DOCX 3.0: абзац 6118
    "Я вовремя вспомнил про просьбу 6O."
    # DOCX 3.0: абзац 6119
    ns_semyon "Кстати, 6O хочет забрать тележку сразу после того, как вы закончите со скамейками, чтобы привезти горшки с цветами."
    # DOCX 3.0: абзац 6120
    "2B посмотрела на меня."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 6121
    ns_twob "Принято."
    # DOCX 3.0: абзац 6121
    ns_twob "Как только скамейки встанут на места, я ей сообщу."
    # DOCX 3.0: абзац 6122
    ns_semyon "Отлично."
    # DOCX 3.0: абзац 6122
    ns_semyon "Одним узлом меньше."
    # DOCX 3.0: абзац 6123
    "2B коротко кивнула."
    # DOCX 3.0: абзац 6124
    ns_twob "Я тогда продолжу осмотр."
    hide ns_d1_twob
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 6125: Спрайт: 2B уходит к выходу
    # DOCX 3.0: абзац 6126
    "21O допила компот и сложила приборы на поднос."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6127
    ns_twentyone "После обеда я снова буду в библиотеке — наведу порядок в записях."
    # DOCX 3.0: абзац 6127
    ns_twentyone "Если появятся новые ответы от ребят, заходи."
    # DOCX 3.0: абзац 6128
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 6129
    "Мы встали из-за стола, подхватили подносы и пошли к окну сдачи посуды."
    # DOCX 3.0: абзац 6130
    "В зале по-прежнему стоял привычный гомон: у раздачи очередь уже почти рассосалась, зато возле мойки образовалась небольшая пробка из тех, кто торопился выскочить на улицу."
    # DOCX 3.0: абзац 6131
    "Я пристроил свой поднос на освободившийся край стойки, нашёл глазами 21O у дверей, и мы вместе вышли на крыльцо."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 6132: Фон: ext_dining_hall_near_day — крыльцо столовой после обеда, яркое солнце (стандартный фон БЛ)
    # DOCX 3.0: абзац 6133
    "На улице после полумрака столовой пришлось прищуриться."
    # DOCX 3.0: абзац 6134
    "21O спустилась на дорожку и обернулась."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6135
    ns_twentyone "Если встретишь кого-то из оставшихся по списку — уточни."
    # DOCX 3.0: абзац 6135
    ns_twentyone "Но специально бегать за ними сейчас не обязательно."
    # DOCX 3.0: абзац 6136
    ns_semyon "Понял."
    # DOCX 3.0: абзац 6136
    ns_semyon "До трёх ещё полно времени."
    $ ns_reveal_name('twentyone')
    # DOCX 3.0: абзац 6137
    ns_twentyone "Увидимся позже."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 6138: Спрайт: 21O уходит в сторону библиотеки
    # DOCX 3.0: абзац 6139
    "Я остался у крыльца и ещё раз глянул на часы."
    # DOCX 3.0: абзац 6140
    "До начала подготовки оставалось больше часа — если вычесть дорогу до эстрады, в запасе чистых минут пятьдесят."
    # DOCX 3.0: абзац 6141
    "Вполне достаточно, чтобы спокойно заняться чем-нибудь одним, не оглядываться на часы каждые пять минут и не рваться на части по всему лагерю."
    # DOCX служебная ремарка, абзац 6142: Фон: ext_square_day — развилка дорожек у центральной площади (стандартный фон БЛ)
    # DOCX 3.0: абзац 6143
    "Я спустился к развилке и огляделся."
    # DOCX 3.0: абзац 6144
    "Со стороны спортплощадки уже доносились весёлые голоса — видимо, волейбольная команда Пополы потихоньку собиралась у сетки."
    # DOCX 3.0: абзац 6145
    "Машинально коснулся бокового кармана: бумажный свёрток с холодной пластинкой никуда не делся."
    # DOCX 3.0: абзац 6146
    "За супом и разговорами я про неё почти забыл, а ведь железка всё ещё тихо лежала в кармане и ждала своего часа."
    jump ns_ed_2_01087
