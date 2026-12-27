# -*- coding: utf-8 -*-
label ns_lit_d5_b2b:
    $ save_name = "D5-B2B · Выходной без приказа"
    $ ns_v611_scene = "D5-B2B"
    $ ns_d1_scene_name = "Выходной без приказа"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 27817
    "2B подхватила сумку и перенесла её в тень деревянной стойки."
    # DOCX 3.0: абзац 27817
    "Я опустился на тёплые доски, опираясь правой ладонью, и вытянул ноги, положив левое предплечье на колено, чтобы лишний раз не задевать пластырь."
    # DOCX 3.0: абзац 27817
    "2B присела рядом с идеально прямой спиной, аккуратно сложив ладони на коленях."
    # DOCX 3.0: абзац 27817
    "Я покосился на неё."
    # DOCX 3.0: абзац 27818
    ns_semyon "Ты даже на выходном отдыхаешь по стойке «смирно»?"
    # DOCX 3.0: абзац 27819
    "Она бросила взгляд на себя."
    # DOCX 3.0: абзац 27820
    ns_twob "Ничего необычного не замечаю."
    # DOCX 3.0: абзац 27821
    ns_semyon "Устройся поудобнее."
    # DOCX 3.0: абзац 27821
    ns_semyon "Мы же здесь не на две минуты."
    if (('romance' if ns_edition_flags.get('day3_two_b_walk', -1) == 0 else 'friendship')) == "romance":
        # DOCX 3.0: абзац 27823
        "2B заметно опустила плечи и повернулась ко мне."
        # DOCX 3.0: абзац 27824
        ns_twob "Можно опереться на тебя?"
        # DOCX 3.0: абзац 27825
        ns_semyon "Конечно."
        # DOCX 3.0: абзац 27826
        "Я слегка развернул корпус, подставляя ей правое плечо."
        # DOCX 3.0: абзац 27826
        "Она придвинулась вплотную и бережно прислонилась ко мне."
        # DOCX 3.0: абзац 27827
        ns_twob "И правда намного удобнее."
        # DOCX 3.0: абзац 27828
        ns_semyon "А я о чём говорил?"
        # DOCX 3.0: абзац 27829
        "Она улыбнулась и перевела взгляд на озеро."
    else:
        # DOCX 3.0: абзац 27831
        "2B вытянула ноги и расслабила плечи, оставив между нами свободный просвет."
        # DOCX 3.0: абзац 27832
        ns_twob "Так лучше?"
        # DOCX 3.0: абзац 27833
        ns_semyon "Главное, чтобы удобно было тебе самой."
        # DOCX 3.0: абзац 27834
        "Она поправила складку юбки и устроилась свободнее."
        # DOCX 3.0: абзац 27835
        ns_twob "Пожалуй, да."
    # DOCX 27836: Пауза
    # DOCX 3.0: абзац 27837
    "Над озером неспешно плыли редкие облака."
    # DOCX 3.0: абзац 27837
    "Одно из них сразу бросалось в глаза странной вытянутой формой."
    # DOCX 3.0: абзац 27838
    ns_semyon "На что похоже?"
    # DOCX 3.0: абзац 27839
    "2B проследила за моим взглядом."
    # DOCX 3.0: абзац 27840
    ns_twob "На транспортное средство."
    # DOCX 3.0: абзац 27841
    ns_semyon "Какое именно?"
    # DOCX 3.0: абзац 27842
    ns_twob "Вытянутый корпус."
    # DOCX 3.0: абзац 27842
    ns_twob "В носовой части два выступающих элемента…"
    # DOCX 3.0: абзац 27843
    "Пока она оценивала конструкцию, ветер успел перекроить облако: один выступ вытянулся вверх, второй накренился в сторону."
    # DOCX 3.0: абзац 27844
    ns_semyon "По-моему, у твоего транспорта только что выросли уши."
    # DOCX 3.0: абзац 27845
    "2B прищурилась в небо."
    # DOCX 3.0: абзац 27846
    ns_twob "Действительно."
    # DOCX 3.0: абзац 27846
    ns_twob "Теперь больше похоже на зайца."
    # DOCX 3.0: абзац 27847
    ns_semyon "А транспортом оно быть перестало?"
    # DOCX 3.0: абзац 27848
    "Она на пару мгновений задумалась."
    # DOCX 3.0: абзац 27849
    ns_twob "Значит, транспортный заяц."
    # DOCX 3.0: абзац 27850
    "Я повернул к ней голову."
    # DOCX 3.0: абзац 27850
    "Выдала она это с настолько невозмутимым лицом, что я не выдержал и рассмеялся."
    # DOCX 3.0: абзац 27851
    ns_twob "Что смешного?"
    window hide
    menu:
        "Сказать, что «транспортный заяц» — лучший прогресс за весь день, и предложить сыграть в карты":
            # DOCX 27852: SET v6_closeness = v6_closeness + 1
            $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
            # DOCX 3.0: абзац 27853
            ns_semyon "Да ничего."
            # DOCX 3.0: абзац 27853
            ns_semyon "Просто «транспортный заяц» — это, пожалуй, главный прорыв за весь сегодняшний день."
            # DOCX 3.0: абзац 27854
            ns_twob "Даже важнее стабилизации перехода?"
            # DOCX 3.0: абзац 27855
            ns_semyon "В совершенно другой весовой категории."
            # DOCX 3.0: абзац 27856
            "Она снова подняла глаза к облаку."
            # DOCX 3.0: абзац 27857
            ns_twob "Понятия не имею, где могут пригодиться такие наблюдения."
            # DOCX 3.0: абзац 27858
            ns_semyon "Нигде."
            # DOCX 3.0: абзац 27858
            ns_semyon "В этом вся прелесть."
            # DOCX 3.0: абзац 27859
            "Она улыбнулась."
            # DOCX 3.0: абзац 27859
            "Я кивнул на холщовую сумку."
            # DOCX 3.0: абзац 27860
            ns_semyon "Кстати, раз уж ты прихватила карты — может, сыграем?"
            # DOCX 3.0: абзац 27861
            ns_twob "Хочешь проверить мои навыки в мирных условиях?"
            # DOCX 3.0: абзац 27862
            ns_semyon "Именно."
            # DOCX 3.0: абзац 27862
            ns_semyon "Только без расчёта боевой эффективности каждой масти."
            # DOCX 3.0: абзац 27863
            ns_twob "Тут ничего обещать не могу."
            # DOCX 3.0: абзац 27864
            "Она потянулась к сумке."
        "Подыграть ей и устроить «проверку неба» на наличие других странных фигур":
            # DOCX 3.0: абзац 27866
            ns_semyon "Предлагаю продолжить осмотр неба."
            # DOCX 3.0: абзац 27866
            ns_semyon "Вдруг транспортный заяц там не один."
            # DOCX 3.0: абзац 27867
            "2B задрала голову и сосредоточенно пробежала глазами по облакам."
            # DOCX 3.0: абзац 27868
            ns_twob "Вон то похоже на подушку."
            # DOCX 3.0: абзац 27869
            ns_semyon "Сбежавшую с тихого часа?"
            # DOCX 3.0: абзац 27870
            "Она повернулась ко мне."
            # DOCX 3.0: абзац 27871
            ns_twob "Подушки тоже способны нарушать лагерный распорядок?"
            # DOCX 3.0: абзац 27872
            ns_semyon "Эта явно способна."
            # DOCX 3.0: абзац 27872
            ns_semyon "Глянь, с какой скоростью она улепётывает от лагеря."
            # DOCX 3.0: абзац 27873
            "2B проследила за плывущим облаком."
            # DOCX 3.0: абзац 27874
            ns_twob "Преследование нецелесообразно."
            # DOCX 3.0: абзац 27875
            ns_semyon "Согласен."
            # DOCX 3.0: абзац 27875
            ns_semyon "Пусть гуляет на свободе."
            # DOCX 3.0: абзац 27876
            "Она тихо рассмеялась."
            # DOCX 3.0: абзац 27876
            "Мы ещё пару минут следили за небом, пока беглая подушка окончательно не расплылась в дымку."
            # DOCX 3.0: абзац 27876
            "Потом 2B глянула на свою сумку."
            # DOCX 3.0: абзац 27877
            ns_twob "Продолжим метеонаблюдения или займёмся чем-то ещё?"
            # DOCX 3.0: абзац 27878
            ns_semyon "Доставай карты, пока нас принудительно не записали в кружок юных синоптиков."
            # DOCX 3.0: абзац 27879
            ns_twob "Хорошо."
            # DOCX 3.0: абзац 27880
            "Она потянулась к сумке."
    window auto
    # DOCX 3.0: абзац 27882
    "2B расстегнула клапан и вытащила оба яблока."
    # DOCX 3.0: абзац 27882
    "Положив одно рядом с собой, второе она протянула мне."
    # DOCX 3.0: абзац 27883
    ns_twob "Твой выигрыш."
    # DOCX 3.0: абзац 27884
    "Я принял яблоко правой рукой."
    # DOCX 3.0: абзац 27885
    ns_semyon "А твоё?"
    # DOCX 3.0: абзац 27886
    ns_twob "Мой."
    # DOCX 3.0: абзац 27887
    ns_semyon "Вот видишь — безупречное пари."
    # DOCX 3.0: абзац 27888
    "Она оглядела оба яблока."
    # DOCX 3.0: абзац 27889
    ns_twob "При условии, что мы больше не станем выяснять, кто именно победил."
    # DOCX 3.0: абзац 27890
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 27891
    "Я с хрустом откусил кусок."
    # DOCX 3.0: абзац 27891
    "Яблоко оказалось с заметной кислинкой, но сочным и крепким."
    # DOCX 3.0: абзац 27891
    "2B, увидев, как я прищурился, откусила от своего."
    # DOCX 3.0: абзац 27892
    ns_twob "Кислое."
    # DOCX 3.0: абзац 27893
    ns_semyon "Зато сон как рукой сняло."
    # DOCX 3.0: абзац 27894
    "Она улыбнулась и продолжила есть."
    # DOCX 3.0: абзац 27894
    "Когда от яблок остались одни огрызки, 2B аккуратно завернула их в бумагу, в которой они лежали в сумке, и убрала обратно."
    # DOCX 27895: MUSIC lets_be_friends
    $ ns_play_music('lets_be_friends', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 27896
    "Затем она достала колоду карт."
    # DOCX 3.0: абзац 27896
    "Мы развернулись лицом друг к другу, освободив между собой ровный участок досок."
    # DOCX 3.0: абзац 27896
    "2B ловко перетасовала колоду и раздала по шесть карт."
    # DOCX 3.0: абзац 27896
    "Нижней, козырной картой под колодой легла семёрка червей."
    # DOCX 3.0: абзац 27897
    ns_semyon "Значит, козыри — черви."
    # DOCX 3.0: абзац 27898
    ns_twob "Подкидной?"
    # DOCX 3.0: абзац 27899
    ns_semyon "Угу."
    # DOCX 3.0: абзац 27900
    "Я выудил из своего веера шестёрку червей и показал ей."
    # DOCX 3.0: абзац 27900
    "2B сверилась со своими картами."
    # DOCX 3.0: абзац 27901
    ns_twob "Твой ход."
    # DOCX 3.0: абзац 27902
    "Я бросил на доски девятку пик."
    # DOCX 3.0: абзац 27902
    "Она не раздумывая накрыла её пиковым валетом."
    # DOCX 3.0: абзац 27902
    "Подкинуть было нечего, карты ушли в отбой, и мы добрали по одной."
    # DOCX 3.0: абзац 27902
    "Следующий ход 2B начала с восьмёрки пик; у меня нашлась пиковая дама."
    # DOCX 3.0: абзац 27902
    "Я отбился и посмотрел на неё."
    # DOCX 3.0: абзац 27902
    "2B внимательно пробежала глазами по своему вееру, поправила торчащий уголок одной из карт и положила рядом восьмёрку бубен."
    # DOCX 3.0: абзац 27903
    ns_semyon "А я уж обрадовался, что так легко отделаюсь."
    # DOCX 3.0: абзац 27904
    "К счастью, в руке сидел бубновый король."
    # DOCX 3.0: абзац 27904
    "Я отбил и восьмёрку, и 2B смела карты в отбой."
    # DOCX 27905: Пауза
    # DOCX 3.0: абзац 27906
    "Через несколько ходов я подметил одну любопытную мелочь."
    # DOCX 3.0: абзац 27906
    "Каждый раз, когда 2B колебалась, стоит ли сбрасывать ту или иную карту, она машинально поправляла её уголок большим пальцем."
    # DOCX 3.0: абзац 27906
    "Самих карт мне, конечно, видно не было, но по этому движению я быстро научился угадывать моменты, когда у неё в руке оставались не самые удачные варианты."
    # DOCX 3.0: абзац 27906
    "К финалу партии колода закончилась."
    # DOCX 3.0: абзац 27906
    "У меня на руках лежали два валета — трефовый и бубновый."
    # DOCX 3.0: абзац 27906
    "У 2B тоже оставались ровно две карты; одну из них, девятку треф, я запомнил ещё с прошлого круга, когда ей пришлось забирать со стола."
    # DOCX 3.0: абзац 27906
    "Я зашёл с трефового валета."
    # DOCX 3.0: абзац 27906
    "2B глянула на свои карты и поправила уголок одной из них."
    # DOCX 3.0: абзац 27906
    "После короткой паузы она накрыла моего валета трефовой дамой."
    # DOCX 3.0: абзац 27906
    "Я улыбнулся."
    # DOCX 3.0: абзац 27907
    ns_semyon "Вот теперь, кажется, поймал."
    # DOCX 3.0: абзац 27908
    "Она подняла на меня взгляд."
    # DOCX 3.0: абзац 27908
    "Я спокойно положил рядом бубнового валета."
    # DOCX 3.0: абзац 27908
    "2B опустила глаза на последнюю карту в своей руке."
    # DOCX 3.0: абзац 27908
    "Девятка треф."
    # DOCX 3.0: абзац 27908
    "Крыть бубнового валета было нечем."
    # DOCX 3.0: абзац 27908
    "Она молча забрала карты с досок."
    # DOCX 3.0: абзац 27909
    ns_twob "Ты выиграл."
    # DOCX 3.0: абзац 27910
    "Я развёл пустой правой ладонью."
    # DOCX 3.0: абзац 27911
    ns_semyon "Сам от себя не ожидал."
    # DOCX 3.0: абзац 27912
    "2B перевела взгляд с карт на меня."
    # DOCX 3.0: абзац 27913
    ns_twob "Ты запомнил девятку?"
    # DOCX 3.0: абзац 27914
    ns_semyon "Ага."
    # DOCX 3.0: абзац 27914
    ns_semyon "И ещё заметил, что ты поправляешь уголок карты, когда сомневаешься с ходом."
    # DOCX 3.0: абзац 27915
    "Она посмотрела на собственные пальцы."
    # DOCX 3.0: абзац 27916
    ns_twob "Даже не замечала."
    # DOCX 3.0: абзац 27917
    ns_semyon "Теперь в курсе."
    # DOCX 3.0: абзац 27917
    ns_semyon "В следующий раз мне придётся куда сложнее."
    # DOCX 3.0: абзац 27918
    "Она улыбнулась."
    # DOCX 3.0: абзац 27919
    ns_twob "Безусловно."
    if ns_edition_flags.get('v6_closeness', 0) >= 2:
        # DOCX 3.0: абзац 27921
        "2B опустила карты на доски и посмотрела в сторону озера."
        # DOCX 3.0: абзац 27922
        ns_twob "Знаешь, мне сегодня правда понравилось."
        # DOCX 3.0: абзац 27923
        ns_semyon "Даже несмотря на проигрыш?"
        # DOCX 3.0: абзац 27924
        ns_twob "Да."
        # DOCX 3.0: абзац 27924
        ns_twob "И белка, и облака, и эта партия."
        # DOCX 3.0: абзац 27925
        "Она на мгновение замолчала."
        # DOCX 3.0: абзац 27926
        ns_twob "Раньше я не понимала, зачем люди тратят время на вещи, от которых нет никакой практической пользы."
        # DOCX 3.0: абзац 27927
        ns_semyon "А сейчас?"
        # DOCX 3.0: абзац 27928
        "Она опустила взгляд на разложенные между нами карты."
        # DOCX 3.0: абзац 27929
        ns_twob "Сейчас думаю, что именно ради таких пустяков и есть смысл беречь мирную жизнь."
        # DOCX 3.0: абзац 27930
        "Я посмотрел на сверкающее за соснами озеро."
        # DOCX 3.0: абзац 27931
        ns_semyon "Значит, придётся почаще объявлять выходные."
        # DOCX 3.0: абзац 27932
        ns_twob "Я точно возражать не стану."
        # DOCX 3.0: абзац 27933
        "Она тепло улыбнулась."
    else:
        # DOCX 3.0: абзац 27935
        "2B аккуратно собрала карты в стопку."
        # DOCX 3.0: абзац 27936
        ns_twob "Поздравляю."
        # DOCX 3.0: абзац 27936
        ns_twob "Чистая победа."
        # DOCX 3.0: абзац 27937
        ns_semyon "Надеюсь, разбора полётов с занесением в протокол не последует?"
        # DOCX 3.0: абзац 27938
        "Она глянула на колоду."
        # DOCX 3.0: абзац 27939
        ns_twob "Нет."
        # DOCX 3.0: абзац 27939
        ns_twob "Достаточно запомнить, чтобы больше не трогать углы карт."
        # DOCX 3.0: абзац 27940
        ns_semyon "Чёрт."
        # DOCX 3.0: абзац 27940
        ns_semyon "Сам сдал собственную тактику."
        # DOCX 3.0: абзац 27941
        "2B тихо рассмеялась."
        # DOCX 3.0: абзац 27942
        ns_twob "В следующий раз держи секреты при себе."
    # DOCX 27943: Пауза
    # DOCX 3.0: абзац 27944
    "Я собрал с досок карты из отбоя, выровнял их правой рукой и передал всю стопку 2B."
    # DOCX 3.0: абзац 27944
    "Она выровняла колоду по краям и убрала её в сумку."
    # DOCX 27945: Постановка: только если 2B передала Семёну компас и мел по дороге на вышку
    if ns_edition_flags.get('v6_closeness',0) >= 1:
        # DOCX 3.0: абзац 27946
        "Я вспомнил про нагрудный карман."
        # DOCX 3.0: абзац 27946
        "Достав правой рукой компас и обломок мела, я протянул их 2B."
        # DOCX 3.0: абзац 27947
        ns_semyon "Едва не забыл."
        # DOCX 3.0: абзац 27947
        ns_semyon "Возвращаю навигационное оборудование в целости."
        # DOCX 3.0: абзац 27948
        "Она приняла оба предмета и опустила их в сумку."
        # DOCX 3.0: абзац 27949
        ns_twob "Спасибо."
        # DOCX 3.0: абзац 27950
        ns_semyon "Между прочим, ни разу не пригодились."
        # DOCX 3.0: абзац 27951
        ns_twob "Я заметила."
        # DOCX 3.0: абзац 27952
        "Она застегнула клапан."
    # DOCX 27953: Постановка: иначе 2B проверяет содержимое сумки и застёгивает её
    # DOCX 3.0: абзац 27954
    "Я глянул на озеро."
    # DOCX 3.0: абзац 27954
    "Солнце уже ощутимо сдвинулось, и тень от деревянной стойки заметно вытянулась по доскам."
    # DOCX 3.0: абзац 27955
    ns_semyon "Пожалуй, пора двигаться назад."
    # DOCX 3.0: абзац 27956
    "2B проследила за моим взглядом."
    # DOCX 3.0: абзац 27957
    ns_twob "До ужина ещё остаётся время."
    # DOCX 3.0: абзац 27957
    ns_twob "Можем заглянуть на кухню."
    # DOCX 3.0: абзац 27958
    ns_semyon "Разведать, чем сегодня кормят?"
    # DOCX 3.0: абзац 27959
    ns_twob "Возможно, там пригодятся лишние руки."
    # DOCX 3.0: абзац 27960
    ns_semyon "А как же наш выходной без приказов?"
    # DOCX 3.0: абзац 27961
    ns_twob "Если я сама хочу помочь — это не приказ."
    # DOCX 3.0: абзац 27962
    ns_semyon "Справедливо."
    # DOCX 3.0: абзац 27963
    "Она встала и перекинула ремень сумки через плечо."
    # DOCX 3.0: абзац 27963
    "Я упёрся правой ладонью в доски и поднялся следом."
    # DOCX 3.0: абзац 27963
    "2B подошла к лестнице и глянула вниз."
    # DOCX 3.0: абзац 27964
    ns_twob "Я пойду первой."
    # DOCX 3.0: абзац 27965
    "Она взялась за перила и уверенно спустилась по ступеням."
    # DOCX 27966: SFX негромкий скрип деревянных ступеней
    # DOCX 3.0: абзац 27967
    "Оказавшись на земле, 2B отошла от основания и подняла голову."
    # DOCX 3.0: абзац 27968
    ns_twob "Теперь ты."
    # DOCX 3.0: абзац 27968
    ns_twob "Не спеши."
    # DOCX 3.0: абзац 27969
    "Я подошёл к краю помоста, развернулся к лестнице и крепко взялся правой рукой за перила."
    # DOCX 3.0: абзац 27969
    "Ступенька за ступенькой я спустился вниз, бережно придерживая левое запястье."
    # DOCX 3.0: абзац 27969
    "Когда оба ботинка коснулись хвои, я отпустил дерево."
    # DOCX 3.0: абзац 27970
    ns_semyon "Всё."
    # DOCX 3.0: абзац 27970
    ns_semyon "Экспедиция закрыта без потерь."
    # DOCX 3.0: абзац 27971
    "2B посмотрела вверх на вышку."
    # DOCX 3.0: абзац 27972
    ns_twob "И без единого взгляда на компас."
    # DOCX 3.0: абзац 27973
    ns_semyon "Зато открыли новый вид — транспортного зайца."
    # DOCX 3.0: абзац 27974
    "Она негромко рассмеялась, поправила ремень холщовой сумки на плече, и мы вместе вернулись на знакомую лесную тропу."
    # DOCX 27975: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 27975: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 3.0: абзац 27976
    "Обратную дорогу я уже узнавал безошибочно."
    # DOCX 3.0: абзац 27976
    "Возле высокой сосны, с которой раньше прилетела шишка, я задрал голову к ветвям."
    # DOCX 3.0: абзац 27976
    "Белки нигде не было."
    # DOCX 3.0: абзац 27977
    ns_semyon "Похоже, противник оставил огневую точку."
    # DOCX 3.0: абзац 27978
    "2B тоже глянула на крону."
    # DOCX 3.0: абзац 27979
    ns_twob "Может быть, у него сегодня тоже выходной."
    # DOCX 3.0: абзац 27980
    "Я улыбнулся."
    # DOCX 3.0: абзац 27980
    "Мы вышли из-под прохладных сосен обратно на тёплую лагерную дорожку и, никуда не спеша, направились в сторону служебного входа кухни, пока до ужина ещё оставалось достаточно времени."
    # DOCX 27981: HIDE 2B
    hide ns_d1_twob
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
    # DOCX 27981: JUMP V6D5_B2_PREP
    jump ns_lit_d5_b2prep
