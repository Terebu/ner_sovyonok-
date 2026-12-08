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
    "Когда я вышел с тропинки, между деревьями уже показались крыши жилых домиков."
    "Я посмотрел на часы."
    "С утра всё казалось, что успею ещё и в библиотеку зайти, но разговоры у доски, возня с цветами и дорога заняли куда больше времени, чем я рассчитывал."
    "До обеда оставалось не так уж много времени."
    "Возвращаться сейчас в библиотеку особого смысла не было."
    "Скорее всего, 21O и сама скоро отправится в столовую."
    "Я проверил, на месте ли карандаш, и поправил торчавший из кармана край списка."
    "Затем машинально коснулся бокового кармана шорт."
    "Бумажный свёрток никуда не делся."
    "Вечером покажу Девятке."
    "Или раньше, если будет возможность."
    "Я поправил галстук и направился к столовой."
    "На одной из развилок из-за кустов донеслись знакомые голоса."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Ну, тогда можем сразу после обеда попробовать."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Сразу после обеда не получится."
    ns_popola "Я же тебе говорила про волейбол."
    $ ns_reveal_name('devola')
    ns_devola "А во сколько вы заканчиваете?"
    $ ns_reveal_name('popola')
    ns_popola "Договорились играть около часа."
    ns_popola "Если, конечно, никто не решит устроить полноценный турнир."
    "Я немного сбавил шаг."
    "Из-за поворота показались Девола и Попола."
    "Они неспешно шли в сторону столовой, продолжая обсуждать что-то между собой."
    "Я прибавил шагу, чтобы их догнать."
    ns_semyon "Добрый день, товарищи артисты!"
    "Девола обернулась на мой голос."
    $ ns_reveal_name('devola')
    ns_devola "О, Семён!"
    ns_devola "Уже соскучился?"
    ns_semyon "Не успел ещё."
    ns_semyon "Хотя с вашей вчерашней песней сегодня утром проснулся бы гораздо охотнее."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола улыбнулась и немного замедлила шаг, позволяя мне поравняться с ними."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Опять проспал?"
    ns_semyon "Почему сразу «опять»?"
    ns_semyon "Я здесь только второй день."
    "Девола посмотрела на меня."
    $ ns_reveal_name('devola')
    ns_devola "Значит, уже успел приобрести репутацию."
    ns_semyon "Прекрасно."
    ns_semyon "Быстро же здесь распространяется информация."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола тихо рассмеялась."
    "Мы продолжили путь втроём."
    "Я вспомнил об утреннем списке и достал его из кармана."
    ns_semyon "Кстати, я вас как раз хотел найти."
    ns_semyon "Вы сегодня вечером играть собираетесь?"
    "Девола посмотрела на бумагу в моих руках."
    $ ns_reveal_name('devola')
    ns_devola "Да."
    ns_devola "Я утром сказала 21O, что мы можем что-нибудь исполнить."
    "Попола повернулась к сестре."
    $ ns_reveal_name('popola')
    ns_popola "Ты уже записалась?"
    $ ns_reveal_name('devola')
    ns_devola "Предварительно."
    ns_devola "Сказала, что сначала с тобой договорюсь."
    $ ns_reveal_name('popola')
    ns_popola "А, понятно."
    "Она ненадолго задумалась, после чего посмотрела на Деволу."
    $ ns_reveal_name('popola')
    ns_popola "Вечером я свободна."
    ns_popola "Только репетировать смогу после волейбола."
    "Девола несколько секунд прикидывала что-то про себя."
    $ ns_reveal_name('devola')
    ns_devola "Тогда после игры приходи к эстраде."
    ns_devola "Я пока гитару принесу и настрою."
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    ns_popola "Только давай заранее решим, что будем играть."
    "Девола посмотрела на сестру."
    $ ns_reveal_name('devola')
    ns_devola "Может, две вчерашние?"
    $ ns_reveal_name('popola')
    ns_popola "Первую можно."
    ns_popola "А вместо второй я бы выбрала что-нибудь повеселее."
    ns_popola "Всё-таки сегодня выступаем не только для себя."
    "Я вспомнил спокойную мелодию, которую они исполняли вчера последней."
    "В вечерней тишине она звучала замечательно."
    "Даже слишком хорошо для того, чтобы её хотелось перебивать разговорами и шумом собравшегося лагеря."
    "Но Попола, пожалуй, была права."
    "Для небольшого вечера на двоих такая песня подходила идеально, а вот для мероприятия со всем лагерем стоило подобрать что-нибудь поживее."
    ns_semyon "А сколько времени вам примерно понадобится на выступление?"
    "Девола перестала смотреть на дорожку и повернулась ко мне."
    $ ns_reveal_name('devola')
    ns_devola "А ты теперь ещё и концерты организовываешь?"
    ns_semyon "Пока пытаюсь сделать так, чтобы никто случайно на сцене не оказался."
    $ ns_reveal_name('devola')
    ns_devola "В каком смысле?"
    "Я развернул лист и показал ей записи."
    ns_semyon "Утром выяснилось, что добровольцев по подготовке и выступающих записали вместе."
    ns_semyon "Теперь уточняем, кто на что действительно согласился."
    "Попола наклонилась немного ближе, рассматривая список."
    $ ns_reveal_name('popola')
    ns_popola "А-а."
    ns_popola "Вот почему здесь наши имена."
    "Девола указала пальцем на одну из строк."
    $ ns_reveal_name('devola')
    ns_devola "Подожди."
    ns_devola "A2 тоже собиралась выступать?"
    ns_semyon "Нет."
    ns_semyon "Она собиралась переносить скамейки."
    "Девола остановилась посреди дорожки."
    $ ns_reveal_name('devola')
    ns_devola "Какая жалость."
    "Попола посмотрела на неё."
    $ ns_reveal_name('popola')
    ns_popola "Девола…"
    $ ns_reveal_name('devola')
    ns_devola "Ну а что?"
    ns_devola "Я бы с удовольствием посмотрела."
    "Я невольно рассмеялся."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    ns_semyon "Вот и я ей примерно то же самое сказал."
    $ ns_reveal_name('devola')
    ns_devola "И как она отреагировала?"
    ns_semyon "Предложила мне самому выступить."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола довольно улыбнулась и снова пошла вперёд."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Разумное предложение."
    "Кажется, такими темпами в списке действительно появится ещё одно имя."
    "Причём совершенно добровольно."
    "Я сложил бумагу, чтобы не помять её на ходу."
    ns_semyon "Так что насчёт вашего выступления?"
    ns_semyon "Две песни?"
    "Попола посмотрела на Деволу."
    $ ns_reveal_name('popola')
    ns_popola "Минут восемь, наверное."
    ns_popola "Если без длинных вступлений."
    $ ns_reveal_name('devola')
    ns_devola "Ну, выделите нам десять."
    ns_devola "Вдруг я между песнями захочу поблагодарить публику за невероятно тёплый приём."
    $ ns_reveal_name('popola')
    ns_popola "Главное, чтобы благодарность не оказалась длиннее самих песен."
    $ ns_reveal_name('devola')
    ns_devola "Ничего не обещаю."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола рассмеялась."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Я же остановился возле свободной скамейки и развернул черновик."
    "Пожалуй, здесь можно было спокойно записать всё необходимое, не пытаясь одновременно идти, разговаривать и удерживать лист от ветра."
    ns_semyon "Так."
    ns_semyon "Две песни, до десяти минут."
    ns_semyon "Вы обе участвуете?"
    $ ns_reveal_name('devola')
    ns_devola "Да."
    "Я перевёл взгляд на Пополу."
    $ ns_reveal_name('popola')
    ns_popola "Да, обе."
    ns_popola "После волейбола успеем отрепетировать."
    "Достав карандаш, я положил лист на спинку скамейки и нашёл оставленное утром свободное место напротив их имён."
    "Аккуратно вывел:"
    "«Девола и Попола — совместное выступление. Две песни, до десяти минут. Обе подтвердили участие»."
    "Чуть ниже добавил, что репетиция состоится после волейбола."
    "Девола заглянула мне через плечо."
    $ ns_reveal_name('devola')
    ns_devola "Ого."
    ns_devola "Теперь всё серьёзно."
    ns_semyon "Могу ещё печать поставить."
    ns_semyon "Только печати нет."
    $ ns_reveal_name('devola')
    ns_devola "Тогда подпись подделаем."
    "Попола взяла сестру под руку."
    $ ns_reveal_name('popola')
    ns_popola "Пойдём уже."
    ns_popola "А то такими темпами вместо репетиции будем объяснять командующей, зачем подделывали подпись."
    ns_devola "Между прочим, это уже похоже на отдельное мероприятие."
    ns_semyon "Боюсь, его придётся согласовывать дольше, чем ваше выступление."
    "Я убрал карандаш и сложил лист по прежнему сгибу."
    "Мы продолжили путь."
    ns_semyon "Кстати, а ты, Девола, в волейбол не играешь?"
    "Она посмотрела на Пополу."
    $ ns_reveal_name('devola')
    ns_devola "Иногда играю."
    ns_devola "Но сегодня не собиралась."
    ns_devola "Хочу после обеда немного отдохнуть, а потом спокойно заняться гитарой."
    "Попола слегка подтолкнула её плечом."
    $ ns_reveal_name('popola')
    ns_popola "Правильно."
    ns_popola "А то в прошлый раз ты полчаса объясняла, почему мяч должен был полететь в другую сторону."
    $ ns_reveal_name('devola')
    ns_devola "Он действительно должен был полететь в другую сторону!"
    $ ns_reveal_name('popola')
    ns_popola "Ты его сама туда отправила."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_serious',):
        show ns_ed_devola pioneer_idle_serious as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола ненадолго задумалась."
    $ ns_reveal_name('devola')
    ns_devola "Вот поэтому сегодня и не играю."
    "Я усмехнулся."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    "Забавно."
    "Вчера мне показалось, что эти двое вообще всё делают вместе."
    "Сегодня выяснилось, что у каждой вполне имеются собственные планы, которые иногда даже не совпадают."
    "Попола собиралась играть в волейбол, Девола хотела отдохнуть и позаниматься гитарой."
    "И всё же вечером они снова встретятся, чтобы сыграть вместе."
    "Наверное, именно так и выглядело нормальное совместное времяпрепровождение."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "Когда мы добрались до столовой, возле крыльца уже начали собираться пионеры."
    "Из открытого окна доносился звон посуды, а запах свежеприготовленного супа напомнил мне, что сегодня утром я так и не позавтракал."
    "Желудок тут же довольно выразительно отозвался."
    "Стоявшая рядом Девола повернулась ко мне."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Это ты сейчас был?"
    "Я посмотрел на неё."
    ns_semyon "Нет."
    ns_semyon "Внутренние органы пытаются установить связь с внешним миром."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_laugh_laughing',):
        show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола рассмеялась."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.5)
    show ns_ed_devola pioneer_laugh_laughing as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Ты утром не ел?"
    ns_semyon "Не успел."
    ns_semyon "Пока проснулся, пока с вашим списком разбирались…"
    "Попола посмотрела на часы."
    $ ns_reveal_name('popola')
    ns_popola "Ну, теперь уже недолго осталось."
    "Мы поднялись на крыльцо и остановились возле перил."
    "Девола тем временем посмотрела в сторону приближавшихся пионеров."
    $ ns_reveal_name('devola')
    ns_devola "Смотри, Попола."
    ns_devola "Вон твоя команда."
    "По дорожке к столовой направлялись несколько девушек."
    "Одна из них, заметив Пополу, помахала ей рукой."
    "Попола ответила тем же."
    $ ns_reveal_name('popola')
    ns_popola "Пойду уточню, когда встречаемся после обеда."
    "Она спустилась на пару ступенек и повернулась к сестре."
    $ ns_reveal_name('popola')
    ns_popola "Ты пока занимай места, если раньше войдёшь."
    $ ns_reveal_name('devola')
    ns_devola "Хорошо."
    "Попола направилась к девушкам, а Девола прислонилась к перилам рядом со мной."
    $ ns_reveal_name('devola')
    ns_devola "Надеюсь, они сегодня не будут играть до вечера."
    ns_semyon "Боишься остаться без вокалиста?"
    $ ns_reveal_name('devola')
    ns_devola "Боюсь, что она вернётся и будет вместо песен рассказывать, как они играли."
    "Я посмотрел на Пополу."
    "Та уже о чём-то оживлённо разговаривала с остальными девушками, время от времени поглядывая на часы."
    ns_semyon "Зато будет о чём песню написать."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола улыбнулась."
    show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Баллада о потерянном мяче."
    ns_devola "Надо запомнить."
    # Один фактический сигнал горна; повторные описания не запускают его заново.
    play sound "sound/sfx/dinner_horn_processed.ogg" noloop volume 0.25
    "Со стороны площади раздался сигнал к обеду."
    "Стоявшие возле крыльца пионеры сразу направились к дверям."
    "Девола выпрямилась и посмотрела на сестру."
    "Попола, услышав горн, закончила разговор и поспешила к нам."
    $ ns_reveal_name('popola')
    ns_popola "Всё."
    ns_popola "Через двадцать минут после обеда встречаемся на площадке."
    $ ns_reveal_name('devola')
    ns_devola "Тогда я спокойно успею полежать."
    $ ns_reveal_name('popola')
    ns_popola "Только не усни."
    $ ns_reveal_name('devola')
    ns_devola "Вот ещё."
    ns_devola "Я же не Семён."
    "Я посмотрел на неё."
    ns_semyon "Мы знакомы чуть больше суток, а у меня уже такое чувство, будто вы знаете меня всю жизнь."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Попола рассмеялась."
    if renpy.showing('ns_d1_devola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_devola') != ('pioneer_idle_cheerful',):
        show ns_ed_devola pioneer_idle_cheerful as ns_d1_devola at renpy.get_at_list('ns_d1_devola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    "Девола лишь довольно улыбнулась, словно моё замечание вполне соответствовало действительности."
    "После этого мы вместе направились внутрь."
    show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    hide ns_ed_frame
    $ ns_background('int_dining_hall_people_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_dining_hall_full')
    "В столовой, как обычно, было шумно."
    "Голоса перемешивались в один непрерывный гул, где-то звенели ложки, двигались стулья, а возле раздачи то и дело слышались короткие замечания и просьбы подать поднос."
    "От горячего супа поднимался пар."
    "Я почувствовал, как желудок снова напомнил о своём существовании."
    "Пока мы стояли в очереди, я пытался разглядеть, что сегодня дают на второе."
    "Когда впереди стоявший пионер наконец отошёл от раздачи, передо мной открылась вполне приятная картина: тарелки с супом, макароны с гуляшом и стаканы компота."
    "Наконец-то."
    "Получив поднос, я отошёл в сторону, чтобы дождаться сестёр."
    "Девола, забрав свою порцию, заметила два свободных места за столиком неподалёку от девушек, с которыми только что разговаривала Попола."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    ns_devola "Попола, вон там можно сесть."
    "Попола проследила за её взглядом."
    show ns_ed_devola pioneer_idle_neutral as ns_d1_devola at ns_middle(0.28)
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    ns_popola "Хорошо."
    "Затем она посмотрела на меня."
    $ ns_reveal_name('popola')
    ns_popola "Семён, там только два места."
    "Я осмотрел соседние столики."
    ns_semyon "Ничего страшного."
    ns_semyon "Вон 21O сидит."
    ns_semyon "Мне всё равно с ней ещё поговорить нужно."
    "Девола посмотрела в указанную сторону."
    $ ns_reveal_name('devola')
    ns_devola "Ну, удачного совещания."
    ns_semyon "Спасибо."
    ns_semyon "Вам приятного аппетита."
    $ ns_reveal_name('popola')
    ns_popola "И тебе."
    "Мы разошлись."
    "Девола с Пополой направились к выбранному столику, а я осторожно пробрался между пионерами к месту, где сидела 21O."
    hide ns_d1_devola
    hide ns_d1_popola
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Она уже успела приступить к супу."
    "Подойдя ближе, я поставил поднос на свободный край стола."
    ns_semyon "Здесь не занято?"
    "21O подняла голову."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.84)
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Нет, садись."
    "Я отодвинул стул и устроился напротив неё."
    "Сначала решил заняться самым важным делом."
    "Суп."
    "После нескольких ложек я почувствовал, что окружающий мир постепенно начинает приобретать более приятные очертания."
    "Горячий бульон, обычная столовая еда и возможность наконец-то спокойно посидеть оказались куда приятнее, чем очередные переговоры о распределении обязанностей."
    "21O тем временем заметила торчавший из моего кармана карандаш."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Удалось поговорить с 6O?"
    "Я проглотил очередную ложку супа."
    ns_semyon "Да."
    ns_semyon "И с A2 ещё раз, и с сёстрами по дороге сюда."
    "21O отложила ложку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Что выяснил?"
    "Я посмотрел на заставленный поднос."
    "На столе ещё оставалось место рядом с подносом, но разворачивать бумагу возле полной тарелки не хотелось."
    ns_semyon "Сейчас покажу."
    ns_semyon "Только давай сначала суп доем, а то ещё придётся отмывать список."
    "21O посмотрела на поднос."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Разумно."
    "Она вернулась к обеду."
    "За соседним столом кто-то громко возмущался количеством лука в супе, а ещё чуть дальше несколько пионеров пытались выяснить, кому достался последний кусок хлеба."
    "Я же был настолько голоден, что количество лука в моей тарелке меня совершенно не интересовало."
    "Закончив с супом, я отодвинул пустую тарелку и достал лист."
    "Развернув его на свободном краю стола, придвинул ближе к 21O."
    "Она сразу обратила внимание на неровный нижний край."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А что с листом?"
    "Я посмотрел на место, от которого оторвал полоску бумаги."
    ns_semyon "Кусочек понадобился."
    ns_semyon "Там ничего не было написано."
    "21O перевернула лист, убедилась, что записи сохранились, и принялась читать."
    "Дойдя до имени 6O, она немного задержалась."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Значит, только оформление?"
    ns_semyon "Да."
    ns_semyon "Хочет поставить возле сцены цветы в горшках."
    ns_semyon "Срезать их жалко."
    "21O дочитала следующую строку."
    $ ns_reveal_name('twentyone')
    ns_twentyone "А тележка освободится после скамеек…"
    ns_semyon "Именно."
    ns_semyon "Когда конкретно — A2 пока не знает."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда это нужно будет согласовать с 2B."
    "Она перевела взгляд на запись о сёстрах."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Две песни, десять минут."
    ns_twentyone "Хорошо."
    "Я взялся за вилку."
    ns_semyon "А у тебя как?"
    ns_semyon "С остальными поговорила?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Только с несколькими."
    ns_twentyone "Пока была в библиотеке, ко мне заходили двое из тех, кого мы записали утром."
    "Она указала на две строки, в которых до сих пор не было пояснений."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Один готов помочь с расстановкой стульев."
    ns_twentyone "Второй пока не решил, сможет ли участвовать."
    ns_twentyone "У него могут появиться другие дела."
    ns_semyon "То есть второго пока оставляем под вопросом?"
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Он обещал дать ответ позже."
    "Я достал карандаш и передал его ей."
    "21O аккуратно положила лист перед собой и начала вносить дополнения."
    "Пока она писала, я занялся макаронами."
    "Пару раз приходилось немного отодвигать поднос, чтобы не задеть её руку, но в целом мы довольно быстро нашли удобное положение."
    "21O закончила запись, ещё раз просмотрела лист и вернула мне карандаш."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Остальное пока без изменений."
    "Я посмотрел на добавленные строки."
    "Вопросительных знаков стало меньше, хотя до полностью готовой программы нам было ещё далеко."
    ns_semyon "Уже хоть на что-то похоже."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Только время подготовки ещё необходимо уточнить."
    "Я сложил лист и убрал его вместе с карандашом в нагрудный карман."
    "Остаток обеда мы провели гораздо спокойнее."
    "21O время от времени поглядывала в сторону окна, а я, покончив с макаронами, принялся вылавливать из компота небольшие кусочки сухофруктов."
    "Вот теперь понимаю, чем вчера за обедом занимался Девятка."
    "В стакане ещё оставалось немного жидкости, а на дне уже скопилось несколько кусочков яблока."
    "Я достал последний и положил ложку на поднос."
    "В этот момент возле нашего столика остановилась 2B."
    hide ns_d1_devola
    hide ns_d1_popola
    hide ns_d1_twentyone
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    ns_twob "21O, есть минутка?"
    "21O поставила стакан на стол."
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(0.28)
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Что выяснила?"
    $ ns_reveal_name('twob')
    ns_twob "Осмотрела эстраду."
    ns_twob "Начать подготовку можно в три часа."
    ns_twob "До этого площадку будут использовать для занятий."
    "Я посмотрел на часы."
    "До трёх оставалось больше часа."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Тогда я предупрежу тех, с кем уже договорилась."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Остальных не привлекай, пока не выясним, какая именно помощь от них потребуется."
    "Я вспомнил о тележке."
    ns_semyon "Кстати, 6O нужны будут цветочные горшки на эстраде."
    ns_semyon "Она хочет воспользоваться тележкой после того, как закончите со скамейками."
    "2B посмотрела на меня."
    $ ns_reveal_name('twob')
    ns_twob "Хорошо."
    ns_twob "Когда расставим скамейки, сообщу ей."
    ns_semyon "Отлично."
    ns_semyon "Тогда хотя бы с этим разобрались."
    "2B коротко кивнула."
    ns_twob "Хорошо."
    ns_twob "Я тогда продолжу осмотр."
    "После этого она направилась к выходу."
    hide ns_d1_twob
    show ns_ed_twentyone as ns_d1_twentyone at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    "21O допила компот и собрала посуду."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Я после обеда вернусь в библиотеку."
    ns_twentyone "Если получишь ещё какие-нибудь ответы, заходи."
    ns_semyon "Хорошо."
    "Мы поднялись из-за стола и отнесли подносы."
    "В столовой по-прежнему стоял шум."
    "Очередь возле раздачи постепенно уменьшалась, зато у окна сдачи посуды уже начали собираться те, кто закончил обедать."
    "Я поставил свой поднос на освободившееся место и отошёл в сторону."
    "21O подождала меня возле двери."
    "Мы вместе вышли на улицу."
    hide ns_ed_frame
    $ ns_background('ext_dining_hall_near_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    "После шумной столовой на крыльце было удивительно спокойно."
    "Солнце продолжало освещать дорожку, но после помещения яркий свет на несколько секунд заставил меня прищуриться."
    "21O спустилась по ступенькам и остановилась возле дорожки."
    show ns_ed_twentyone pioneer_idle_neutral as ns_d1_twentyone at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    ns_twentyone "Если увидишь кого-нибудь из оставшихся, можешь уточнить их планы."
    ns_twentyone "Но специально обходить весь лагерь сейчас необязательно."
    ns_semyon "Понял."
    ns_semyon "До трёх ещё есть время."
    $ ns_reveal_name('twentyone')
    ns_twentyone "Да."
    ns_twentyone "Увидимся позже."
    "Она направилась к библиотеке."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    "Я остался возле крыльца и ещё раз посмотрел на часы."
    "До начала подготовки оставалось чуть больше часа."
    "Если учесть время на дорогу до эстрады, в моём распоряжении имелось примерно пятьдесят минут."
    "Вполне достаточно, чтобы спокойно заняться чем-нибудь одним."
    "Я спустился с крыльца и остановился возле развилки."
    "Со стороны спортивной площадки уже начали доноситься голоса."
    "Судя по всему, любители волейбола постепенно собирались."
    "Я вспомнил, что Девола собиралась немного отдохнуть, прежде чем идти за гитарой."
    "Затем машинально коснулся бокового кармана."
    "Под тканью прощупывался небольшой бумажный свёрток."
    "Пластинка."
    "За последние несколько часов я успел совершенно забыть о ней, хотя находка всё ещё лежала при мне."
    "Впрочем, спешить было некуда."
    "9S утром отправился в технический клуб."
    jump ns_ed_2_01087
