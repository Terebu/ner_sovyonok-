# -*- coding: utf-8 -*-
label ns_lit_d4_o21c:
    $ save_name = "D4-O21C · Второй том без номера"
    $ ns_v611_scene = "D4-O21C"
    $ ns_d1_scene_name = "Второй том без номера"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    window hide
    menu:
        "Сказать, что ей очень идёт, когда она смеётся и забывает про журнал":
            # DOCX 23742: SET v6_closeness = 2
            $ ns_edition_flags['v6_closeness'] = 2
            # DOCX 3.0: абзац 23743
            ns_semyon "Знаешь, тебе очень идёт, когда ты смеёшься."
            # DOCX 3.0: абзац 23744
            "21O подняла голову."
            # DOCX 3.0: абзац 23745
            ns_semyon "Особенно когда забываешь про свой журнал и весь остальной учёт."
            # DOCX 3.0: абзац 23746
            "Она машинально покосилась в сторону стола выдачи."
            # DOCX 3.0: абзац 23747
            ns_twentyone "Журнал, между прочим, остался там."
            # DOCX 3.0: абзац 23748
            ns_semyon "Вот именно."
            # DOCX 3.0: абзац 23748
            ns_semyon "И ты уже довольно долго даже не проверяешь, на месте ли он."
            # DOCX 3.0: абзац 23749
            "21O несколько секунд изучающе смотрела на меня, потом опустила карандаш обратно на тетрадь."
            # DOCX 3.0: абзац 23750
            ns_twentyone "Ты сейчас подшучиваешь надо мной или говоришь серьёзно?"
            # DOCX 3.0: абзац 23751
            ns_semyon "Серьёзно."
            # DOCX 3.0: абзац 23752
            "Она отвела взгляд на раскрытую книгу."
            # DOCX 3.0: абзац 23753
            ns_twentyone "В таком случае спасибо."
            # DOCX 3.0: абзац 23754
            "Уголки её губ снова приподнялись."
            # DOCX 3.0: абзац 23755
            ns_twentyone "Хотя не припоминаю, чтобы кто-нибудь раньше делал мне комплименты за потерю интереса к журналу."
            # DOCX 3.0: абзац 23756
            ns_semyon "Значит, буду первым."
            # DOCX 3.0: абзац 23757
            "Она негромко рассмеялась."
        "Признать, что порядок и правда иногда спасает — даже в книгах":
            # DOCX 23758: SET v6_closeness = 1
            $ ns_edition_flags['v6_closeness'] = 1
            # DOCX 3.0: абзац 23759
            "Я ещё раз перечитал строчку про квитанции."
            # DOCX 3.0: абзац 23760
            ns_semyon "Ладно."
            # DOCX 3.0: абзац 23760
            ns_semyon "Признаю, что порядок иногда и правда выручает."
            # DOCX 3.0: абзац 23760
            ns_semyon "Даже если для него требуется чугунный утюг."
            # DOCX 3.0: абзац 23761
            "21O улыбнулась."
            # DOCX 3.0: абзац 23762
            ns_twentyone "Представь, что следующий смотритель приходит на станцию и ему не приходится начинать смену с разбора чужого бардака."
            # DOCX 3.0: абзац 23763
            ns_semyon "По нынешним временам — довольно приятный сюрприз."
            # DOCX 3.0: абзац 23764
            ns_twentyone "Вот именно."
            # DOCX 3.0: абзац 23764
            ns_twentyone "Ключ и дрова нужны тому, кто придёт."
            # DOCX 3.0: абзац 23764
            ns_twentyone "Квитанции тоже могут пригодиться."
            # DOCX 3.0: абзац 23764
            ns_twentyone "Но это не значит, что сам Павел Петрович обязан оставаться караулить утюг."
            # DOCX 3.0: абзац 23765
            ns_semyon "Так мы, получается, всё-таки сошлись во мнениях?"
            # DOCX 3.0: абзац 23766
            "Она подвинула ко мне мой экземпляр."
            # DOCX 3.0: абзац 23767
            ns_twentyone "Я просто дочитала твою главу."
            # DOCX 3.0: абзац 23768
            ns_semyon "Уже отличный результат."
            # DOCX 3.0: абзац 23769
            "Она кивнула и аккуратно обвела карандашом пометку на полях."
        "Подшутить, что она защищает коллегу по учёту из солидарности":
            # DOCX 23770: SET v6_closeness = 1
            $ ns_edition_flags['v6_closeness'] = 1
            # DOCX 3.0: абзац 23771
            "Я ещё раз глянул на выведенное в тетради слово."
            # DOCX 3.0: абзац 23772
            ns_semyon "Теперь понятно, почему ты так рьяно защищаешь Павла Петровича."
            # DOCX 3.0: абзац 23773
            ns_twentyone "Почему же?"
            # DOCX 3.0: абзац 23774
            ns_semyon "Профессиональная солидарность."
            # DOCX 3.0: абзац 23774
            ns_semyon "Коллега по учёту документации."
            # DOCX 3.0: абзац 23775
            "Она перевела взгляд на раскрытую страницу."
            # DOCX 3.0: абзац 23776
            ns_twentyone "Если бы выяснилось, что он бросил квитанции вразброс, я бы потребовала переписать заключительную главу ещё раз."
            # DOCX 3.0: абзац 23777
            "Я рассмеялся."
            # DOCX 3.0: абзац 23778
            ns_semyon "Даже если он всё-таки уйдёт к заливу?"
            # DOCX 3.0: абзац 23779
            ns_twentyone "Пусть уходит."
            # DOCX 3.0: абзац 23779
            ns_twentyone "Но сначала приведёт бумаги в порядок."
            # DOCX 3.0: абзац 23780
            ns_semyon "Надеюсь, тебе самой когда-нибудь удастся выбраться на прогулку без журнала, карандаша и чугунного утюга."
            # DOCX 3.0: абзац 23781
            "Она посмотрела на лежавшую перед ней тетрадь и захлопнула её."
            # DOCX 3.0: абзац 23782
            ns_twentyone "Я над этим работаю."
            # DOCX 3.0: абзац 23783
            "На этот раз она улыбнулась первой."
    window auto
    # DOCX 23784: Общая ветка
    # DOCX 23784: SFX отдалённые голоса пионеров со стороны площади
    # DOCX 3.0: абзац 23785
    "За открытым окном кто-то громко окликнул товарища, и следом по дорожке простучал топот нескольких пар ног."
    # DOCX 3.0: абзац 23785
    "21O бросила взгляд на настенные часы."
    # DOCX 3.0: абзац 23786
    ns_twentyone "Надо же."
    # DOCX 3.0: абзац 23786
    ns_twentyone "Уже столько времени прошло."
    # DOCX 3.0: абзац 23787
    ns_semyon "А ведь начинали мы всего-то с номера тома."
    # DOCX 3.0: абзац 23788
    "Она закрыла серо-зелёную книгу."
    # DOCX 3.0: абзац 23789
    ns_twentyone "Мне осталось закончить пару записей в журнале."
    # DOCX 3.0: абзац 23789
    ns_twentyone "Потом я свободна."
    # DOCX 3.0: абзац 23790
    "Я придвинул к себе свой экземпляр и уже собирался его закрыть, когда она снова заговорила."
    # DOCX 3.0: абзац 23791
    ns_twentyone "Семён, ты сегодня вечером занят?"
    # DOCX 3.0: абзац 23792
    ns_semyon "Пока нет."
    # DOCX 3.0: абзац 23792
    ns_semyon "А что?"
    # DOCX 3.0: абзац 23793
    ns_twentyone "Можем немного пройтись по аллее."
    # DOCX 3.0: абзац 23793
    ns_twentyone "Если ты не против, конечно."
    # DOCX 3.0: абзац 23794
    ns_semyon "С удовольствием."
    # DOCX 3.0: абзац 23795
    "Она кивнула."
    # DOCX 3.0: абзац 23796
    ns_twentyone "Тогда встретимся после ужина возле библиотеки."
    # DOCX 3.0: абзац 23797
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 23798
    "Я захлопнул книгу и подхватил её правой рукой."
    # DOCX 3.0: абзац 23798
    "На нижнем краю обложки заметно отогнулся потрёпанный уголок, и 21O сразу это подметила."
    # DOCX 3.0: абзац 23799
    ns_twentyone "Подожди."
    # DOCX 3.0: абзац 23799
    ns_twentyone "Покажи, пожалуйста."
    # DOCX 3.0: абзац 23800
    "Я положил том обратно на стол."
    # DOCX 3.0: абзац 23800
    "Она аккуратно приподняла расслоившийся край картона."
    # DOCX 3.0: абзац 23801
    ns_twentyone "Здесь нужно подклеить."
    # DOCX 3.0: абзац 23801
    ns_twentyone "Иначе скоро совсем оторвётся."
    # DOCX 3.0: абзац 23802
    ns_semyon "Да, всё собирался дойти до ремонта, да руки не доходили."
    # DOCX 3.0: абзац 23803
    ns_twentyone "Оставь её у меня."
    # DOCX 3.0: абзац 23803
    ns_twentyone "До вечера успею поправить."
    # DOCX 3.0: абзац 23804
    ns_semyon "Только, пожалуйста, не заводи на неё отдельную учётную карточку."
    # DOCX 3.0: абзац 23805
    "21O посмотрела на книгу."
    # DOCX 3.0: абзац 23806
    ns_twentyone "Не обещаю."
    # DOCX 3.0: абзац 23807
    "Я рассмеялся."
    # DOCX 3.0: абзац 23807
    "Она заложила страницу карандашом, закрыла тетрадь и положила её поверх своего тома."
    # DOCX 23808: SFX скрип отодвигаемого стула
    # DOCX 3.0: абзац 23809
    "Поднявшись, 21O перенесла книгу и тетрадь к столу выдачи, сунула карандаш в деревянный стаканчик, а серо-зелёный экземпляр поставила на полку за своим креслом."
    # DOCX 3.0: абзац 23809
    "Потом вернулась за моей книгой."
    # DOCX 3.0: абзац 23809
    "Я проследил, как она положила её на свободный край стола — рядом с баночкой клея и полосками бумаги для починки переплётов."
    # DOCX 3.0: абзац 23810
    ns_twentyone "Вот."
    # DOCX 3.0: абзац 23810
    ns_twentyone "Теперь точно не забуду."
    # DOCX 3.0: абзац 23811
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 23812
    "Я встал и задвинул стул правой рукой."
    # DOCX 3.0: абзац 23812
    "21O раскрыла журнал выдачи, но, прежде чем взяться за работу, ещё раз подняла на меня глаза."
    # DOCX 3.0: абзац 23813
    ns_twentyone "До вечера, Семён."
    # DOCX 3.0: абзац 23814
    ns_semyon "До вечера."
    # DOCX 23815: HIDE 21O
    hide ns_d1_twentyone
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
    # DOCX 23815: BG библиотека, вид снаружи, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_library_day', 'ext_library_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_library_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_library_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 23815: AMB пение птиц, шелест листвы, голоса пионеров
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 23816
    "Я вышел на крыльцо и прикрыл за собой дверь."
    # DOCX 3.0: абзац 23816
    "Спустившись по ступенькам, я направился в сторону площади."
    # DOCX 23817: JUMP V6D4_O21_EVE
    jump ns_lit_d4_o21e1
