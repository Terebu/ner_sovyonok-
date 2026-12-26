# -*- coding: utf-8 -*-
label ns_lit_d5_wbb:
    $ save_name = "D5-WBB · Середина озера"
    $ ns_v611_scene = "D5-WBB"
    $ ns_d1_scene_name = "Середина озера"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 32917
    "Лодочная станция с середины озера казалась совсем крошечной."
    # DOCX 3.0: абзац 32917
    "В тёмной воде на мелкой ряби плавно покачивались отражения сосен."
    window hide
    menu:
        "Предложить ещё немного подрейфовать и не трогать вёсла":
            # DOCX 32918: SET v6_closeness = 3
            $ ns_edition_flags['v6_closeness'] = 3
            # DOCX 3.0: абзац 32919
            ns_semyon "А может, просто подрейфуем ещё немного?"
            # DOCX 3.0: абзац 32919
            ns_semyon "Не обязательно же каждую минуту куда-то грести."
            # DOCX 3.0: абзац 32920
            "Белая окинула взглядом береговую линию."
            # DOCX 3.0: абзац 32921
            ns_white "Ветер потихоньку сносит нас обратно к лодочной."
            # DOCX 3.0: абзац 32921
            ns_white "Здесь спокойно."
            # DOCX 3.0: абзац 32921
            ns_white "Пока держимся вдоль берега, вполне можем никуда не спешить."
            # DOCX 3.0: абзац 32922
            ns_semyon "Тогда официально объявляю десять минут абсолютно бесполезного времяпрепровождения."
            # DOCX 3.0: абзац 32923
            "Она улыбнулась."
            # DOCX 3.0: абзац 32924
            ns_white "Принимается."
            # DOCX 3.0: абзац 32925
            "Белая парой ленивых гребков вывела лодку ближе к берегу, на чистую полосу воды, и отпустила вёсла."
            # DOCX 3.0: абзац 32925
            "Они так и остались лежать в уключинах, а она просто опустила ладони на рукояти, положив их на колени."
            # DOCX 3.0: абзац 32925
            "Лодка едва заметно скользила вдоль кромки леса."
            # DOCX 3.0: абзац 32925
            "Поравнявшись с невысокой сосной у самой воды, я стал наблюдать, как её ствол медленно уплывает за корму."
            # DOCX 32926: SFX тихий плеск воды о борт
            # DOCX 3.0: абзац 32927
            "Белая откинулась назад."
            # DOCX 3.0: абзац 32928
            ns_white "Хорошо."
            # DOCX 3.0: абзац 32929
            ns_semyon "Что именно?"
            # DOCX 3.0: абзац 32930
            ns_white "Да всё."
            # DOCX 3.0: абзац 32931
            "Она запрокинула голову, разглядывая медленные облака."
            # DOCX 3.0: абзац 32932
            ns_white "Даже разговаривать не хочется."
            # DOCX 3.0: абзац 32933
            ns_semyon "Значит, и не будем."
            # DOCX 3.0: абзац 32934
            "Она улыбнулась."
            # DOCX 3.0: абзац 32934
            "И мы действительно замолчали."
            # DOCX 3.0: абзац 32934
            "Я следил за белыми отражениями облаков на воде, а Белая время от времени поглядывала на берег, прикидывая, куда нас сносит течением."
            # DOCX 3.0: абзац 32934
            "Прошло минут десять."
            # DOCX 3.0: абзац 32934
            "За это время мы проплыли мимо нескольких старых сосен, заметно приблизившись к лодочной."
            # DOCX 3.0: абзац 32934
            "Когда деревянный настил оказался совсем рядом, Белая выпрямилась."
            # DOCX 3.0: абзац 32935
            ns_white "Пожалуй, теперь пора к берегу."
            # DOCX 3.0: абзац 32936
            ns_semyon "Ну и как впечатления после десяти минут честного безделья?"
            # DOCX 3.0: абзац 32937
            "Она снова перехватила рукояти вёсел."
            # DOCX 3.0: абзац 32938
            ns_white "Хотелось бы повторить."
            # DOCX 3.0: абзац 32939
            ns_semyon "Значит, завтра выкроим ещё десять минут."
            # DOCX 3.0: абзац 32940
            "Белая улыбнулась и развернула нос лодки к пристани."
        "Предложить не спеша выгребать к пристани, чтобы застать закат на берегу":
            # DOCX 3.0: абзац 32942
            ns_semyon "Может, потихоньку двинем обратно к пристани?"
            # DOCX 3.0: абзац 32942
            ns_semyon "Заодно успеем поймать закат уже с берега."
            # DOCX 3.0: абзац 32943
            "Белая оглянулась на лодочную станцию."
            # DOCX 3.0: абзац 32944
            ns_white "Хорошая мысль."
            # DOCX 3.0: абзац 32945
            "Я покосился на вёсла."
            # DOCX 3.0: абзац 32946
            ns_semyon "Может, подменить?"
            # DOCX 3.0: абзац 32947
            "Она перевела взгляд на моё левое запястье."
            # DOCX 3.0: абзац 32948
            ns_white "Грести я прекрасно справлюсь сама."
            # DOCX 3.0: абзац 32948
            ns_white "А ты лучше следи за курсом."
            # DOCX 3.0: абзац 32949
            ns_semyon "Производите меня в штурманы?"
            # DOCX 3.0: абзац 32950
            ns_white "Если тебе так комфортнее."
            # DOCX 3.0: абзац 32951
            ns_semyon "В таком случае вступаю в должность."
            # DOCX 3.0: абзац 32952
            "Она рассмеялась и снова взялась за вёсла."
            # DOCX 32953: SFX размеренный скрип уключин
            # DOCX 3.0: абзац 32954
            "Лодка плавно описала дугу и легла на курс к пристани."
            # DOCX 3.0: абзац 32954
            "Я смотрел на берег и время от времени подсказывал ей поправки."
            # DOCX 3.0: абзац 32955
            ns_semyon "Возьмите левее."
            # DOCX 3.0: абзац 32955
            ns_semyon "Прямо по курсу снова кувшинки."
            # DOCX 3.0: абзац 32956
            "Она оглянулась через плечо и выровняла ход."
            # DOCX 3.0: абзац 32957
            ns_white "Надеюсь, на обратном пути обойдёмся без водных сюрпризов."
            # DOCX 3.0: абзац 32958
            "Я глянул на свой почти просохший правый рукав."
            # DOCX 3.0: абзац 32959
            ns_semyon "По крайней мере, правая половина формы уже прошла проверку озером."
            # DOCX 3.0: абзац 32960
            "Белая улыбнулась."
            # DOCX 3.0: абзац 32960
            "Островок кувшинок мы обошли чисто и без брызг."
            # DOCX 3.0: абзац 32960
            "Вскоре среди стволов показалась крыша лодочного сарая."
            # DOCX 3.0: абзац 32961
            ns_semyon "Вот теперь идём практически по линейке."
            # DOCX 3.0: абзац 32962
            ns_white "Благодарю за столь высокую оценку."
            # DOCX 3.0: абзац 32963
            ns_semyon "Всегда рад зафиксировать профессиональный рост капитана."
            # DOCX 3.0: абзац 32964
            "Она рассмеялась и уверенно довела лодку до причала."
    window auto
    # DOCX 32966: Пауза
    # DOCX 32967: BG ext_boathouse_sunset
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_boathouse_sunset', 'ext_boathouse_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_boathouse_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_boathouse_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 32967: AMB ambience_boat_station_evening
    $ ns_play_ambience('ambience_lake_shore_evening')
    # DOCX 3.0: абзац 32968
    "По мере приближения к пристани с берега снова потянулись приглушённые голоса."
    # DOCX 3.0: абзац 32968
    "Дежурный заметил нас и вышел на край деревянного настила."
    # DOCX 3.0: абзац 32968
    "Белая притормозила ход вёслами."
    # DOCX 3.0: абзац 32968
    "Я подхватил со дна лодки свободный конец причальной верёвки и бросил его дежурному."
    # DOCX 3.0: абзац 32968
    "Тот подтянул шлюпку к свае и накинул петлю."
    # DOCX 32969: SFX лёгкий удар деревянного борта о сваю
    # DOCX 3.0: абзац 32970
    "Дежурный" "Держу."
    # DOCX 3.0: абзац 32970
    "Дежурный" "Выходите."
    # DOCX 3.0: абзац 32971
    "Белая вытащила вёсла из уключин и аккуратно уложила их вдоль бортов."
    # DOCX 3.0: абзац 32971
    "Потом осторожно поднялась со средней скамейки и шагнула на причал, пока дежурный фиксировал нос."
    # DOCX 3.0: абзац 32971
    "Оказавшись на досках, она обернулась ко мне."
    # DOCX 3.0: абзац 32972
    ns_white "Теперь ты, Семён."
    # DOCX 3.0: абзац 32973
    "Я встал с кормовой банки и шагнул к борту."
    # DOCX 3.0: абзац 32973
    "Белая присела на краю настила, придерживая лодку в паре с дежурным."
    # DOCX 3.0: абзац 32973
    "Опираясь правой ладонью на доски, я аккуратно перенёс на причал сначала одну ногу, затем вторую."
    # DOCX 3.0: абзац 32973
    "Белая поднялась только после того, как я твёрдо встал на ноги."
    # DOCX 3.0: абзац 32974
    ns_white "Всё в порядке?"
    # DOCX 3.0: абзац 32975
    ns_semyon "Да."
    # DOCX 3.0: абзац 32975
    ns_semyon "Даже рукав уже почти высох."
    # DOCX 3.0: абзац 32976
    "Она глянула на рубашку и улыбнулась."
    # DOCX 3.0: абзац 32976
    "Дежурный вынул вёсла из лодки и отнёс их под навес."
    # DOCX 3.0: абзац 32976
    "Белая дождалась, пока он вернётся."
    # DOCX 3.0: абзац 32977
    ns_white "Спасибо."
    # DOCX 3.0: абзац 32977
    ns_white "Никаких сообщений для меня не приходило?"
    # DOCX 3.0: абзац 32978
    "Дежурный" "Нет."
    # DOCX 3.0: абзац 32978
    "Дежурный" "Всё спокойно."
    # DOCX 3.0: абзац 32979
    ns_white "Отлично."
    # DOCX 3.0: абзац 32979
    ns_white "Лодку сдаём."
    # DOCX 3.0: абзац 32980
    "Он кивнул и на всякий случай проверил узел на свае."
    # DOCX 3.0: абзац 32980
    "Мы сошли с настила на берег, освобождая проход."
    # DOCX 32981: Пауза
    # DOCX 3.0: абзац 32982
    "У самой кромки Белая притормозила и обернулась к озеру."
    # DOCX 3.0: абзац 32982
    "Солнце уже садилось за дальний лес, заливая воду густым золотом."
    # DOCX 3.0: абзац 32983
    ns_semyon "Что ж, капитан благополучно довёл судно до порта."
    # DOCX 3.0: абзац 32984
    ns_white "Вопреки крайне разговорчивому штурману."
    # DOCX 3.0: абзац 32985
    ns_semyon "Зато ни разу не сбились с курса."
    # DOCX 3.0: абзац 32986
    "Она рассмеялась."
    if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal" and ns_edition_flags.get('v6_closeness', 0) >= 3:
        # DOCX 3.0: абзац 32988
        "Белая ещё пару мгновений постояла у воды, затем повернулась ко мне."
        # DOCX 3.0: абзац 32989
        ns_white "Семён, у тебя есть дела на сегодняшний вечер?"
        # DOCX 3.0: абзац 32990
        ns_semyon "Пока нет."
        # DOCX 3.0: абзац 32990
        ns_semyon "А что?"
        # DOCX 3.0: абзац 32991
        ns_white "Заходи ко мне после ужина, когда стемнеет."
        # DOCX 3.0: абзац 32992
        "Она машинально поправила воротник рубашки."
        # DOCX 3.0: абзац 32993
        ns_white "Мне хочется ещё побыть с тобой."
        # DOCX 3.0: абзац 32993
        ns_white "Уже без расписания, без посторонних ушей и служебных тем."
        # DOCX 3.0: абзац 32994
        "Я улыбнулся."
        # DOCX 3.0: абзац 32995
        ns_semyon "С удовольствием."
        # DOCX 3.0: абзац 32996
        ns_white "Хорошо."
        # DOCX 3.0: абзац 32996
        ns_white "Буду ждать."
        # DOCX 3.0: абзац 32997
        "Она снова перевела взгляд на озеро."
        # DOCX 3.0: абзац 32998
        ns_white "Сегодня мне правда совсем не хочется обрывать наш день сразу после ужина."
    else:
        # DOCX 3.0: абзац 33000
        "Белая посмотрела в сторону лагеря."
        # DOCX 3.0: абзац 33001
        ns_white "Если после ужина освободишься, заглядывай на чай."
        # DOCX 3.0: абзац 33002
        ns_semyon "Опять настоящий, а не лагерный?"
        # DOCX 3.0: абзац 33003
        ns_white "Постараюсь раздобыть."
        # DOCX 3.0: абзац 33004
        ns_semyon "Тогда точно зайду."
        # DOCX 3.0: абзац 33005
        "Она улыбнулась."
        # DOCX 3.0: абзац 33006
        ns_white "Посидим, спокойно поговорим."
        # DOCX 3.0: абзац 33006
        ns_white "Сегодня у нас это выходит на удивление легко."
        # DOCX 3.0: абзац 33007
        ns_semyon "Полностью согласен."
    # DOCX 33009: Пауза
    # DOCX 33010: BG ext_path_sunset
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_sunset', 'ext_path_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 33010: AMB ambience_forest_evening
    $ ns_play_ambience('ambience_forest_evening')
    # DOCX 33010: MUSIC just_think
    $ ns_play_music('just_think', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 33011
    "Мы ушли с лодочной станции и зашагали обратно в лагерь."
    # DOCX 3.0: абзац 33011
    "Между соснами уже протянулись длинные вечерние тени, а воздух заметно посвежел."
    # DOCX 3.0: абзац 33011
    "Белая коснулась кармана юбки, где лежали её часы, но доставать их не стала."
    # DOCX 3.0: абзац 33012
    ns_white "До ужина ещё должно оставаться немного времени."
    # DOCX 3.0: абзац 33013
    ns_semyon "Куда сначала?"
    # DOCX 3.0: абзац 33014
    "Она посмотрела на тропинку, уводившую к лесному повороту."
    # DOCX 3.0: абзац 33015
    ns_white "Хочу по дороге уточнить обстановку у дежурных."
    # DOCX 3.0: абзац 33015
    ns_white "Обещала проверить стабилизатор до ужина."
    # DOCX 3.0: абзац 33016
    ns_semyon "Тогда составлю компанию."
    # DOCX 3.0: абзац 33017
    "Белая улыбнулась."
    # DOCX 3.0: абзац 33018
    ns_white "Хорошо."
    # DOCX 3.0: абзац 33019
    "Мы свернули на разрешённую лагерную тропу, ведущую к наблюдательному посту."
    # DOCX 3.0: абзац 33019
    "Впереди между соснами уже проступала знакомая развилка."
    # DOCX 33020: HIDE Белая
    hide ns_d1_white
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
    # DOCX 33020: JUMP V6D5_WHITE_SEAM
    jump ns_lit_d5_wseam
