# -*- coding: utf-8 -*-
label ns_ed_3_04863:
    pass
    $ save_name = "D3-06C — Что вы не сказали"
    $ ns_d1_scene_name = "D3-06C — Что вы не сказали"
    $ ns_v611_scene = "D3-06C"
    # Музыкальный акцент: Медицинская помощь и серьёзные ответы Белой: закончить тему возвращения.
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
    $ ns_background('ext_ns_d3_bg02_camp_alley_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 15753: Фон: ext_path_night — ночная аллея лагеря по пути к домику Белой / SFX: ровные шаги нескольких человек по асфальту, ночной стрекот цикад
    # DOCX 3.0: абзац 15754
    "До домика Белой мы шли по основной аллее."
    # DOCX 3.0: абзац 15755
    "На этот раз я держался вплотную к остальным: стоило кому-то ускорить шаг на полметра, как тут же тянуло его окликнуть."
    # DOCX 3.0: абзац 15757
    "Даже когда впереди показались знакомые деревянные ступеньки под жёлтым светом фонаря над крыльцом, голова не сразу поверила, что мы правда дошли."
    # DOCX 3.0: абзац 15760
    "Я оглядел тёмные окна, потом обернулся на дорожку за спиной."
    # DOCX 3.0: абзац 15762
    "Только сосны, трава и спокойный свет лагерных фонарей."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
label ns_ed_3_04871:
    pass
    if not (ns_edition_route == 5):
        jump ns_ed_3_04875
    # DOCX служебная ремарка, абзац 15763: IF Семёна привела под арку Белая
    # DOCX 3.0: абзац 15764
    "Белая поднялась на крыльцо, достала ключ и отперла замок."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15765
    ns_white "Заходите."
    # DOCX 3.0: абзац 15765
    ns_white "Поговорим внутри."
    # DOCX 3.0: абзац 15766
    "Она придержала дверь, и мы с Девяткой вошли следом."
    jump ns_ed_3_04885
label ns_ed_3_04875:
    pass
    if not (True):
        jump ns_ed_3_04885
    play sound "sound/sfx/knock_door7_polite.ogg" noloop volume 0.65000000
    # DOCX служебная ремарка, абзац 15767: END
    # DOCX служебная ремарка, абзац 15768: IF Семёна привёл под арку другой персонаж
    # DOCX 3.0: абзац 15769
    "2B поднялась на крыльцо и коротко постучала."
    # Голос Белой за закрытой дверью; спрайт появляется после открытия.
    # DOCX 3.0: абзац 15770
    "За дверью сразу послышались быстрые шаги."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15771
    ns_white "2B?"
    # DOCX 3.0: абзац 15771
    ns_white "Что случилось?"
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 15772
    "Она распахнула дверь шире и увидела меня у неё за спиной."
    # DOCX 3.0: абзац 15773
    "Взгляд её почти сразу упал на моё запястье."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.28)
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15774
    ns_twob "Семён оказался на той стороне."
    # DOCX 3.0: абзац 15774
    ns_twob "Мы только что вывели его обратно."
    # DOCX 3.0: абзац 15775
    "Белая на миг замерла, потом отступила вглубь комнаты, освобождая проход."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15776
    ns_white "Заходите."
    # DOCX 3.0: абзац 15776
    ns_white "Все."
    # DOCX 3.0: абзац 15777
    "Я поднялся по ступенькам и перешагнул порог."
label ns_ed_3_04885:
    pass
    hide ns_ed_frame
    $ ns_background('int_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_night')
    # DOCX служебная ремарка, абзац 15778: END
    # DOCX служебная ремарка, абзац 15779: Переход: dissolve / Фон: int_house_of_mt_night — домик Белой ночью, горит настольная лампа / Музыка: quiet_tension_night — тихая, сдержанная, настороженная ночная тема
    # DOCX 3.0: абзац 15781
    "На письменном столе лежали аккуратные стопки бумаг, у окна стоял чайник, на спинке стула висело полотенце."
    # DOCX 3.0: абзац 15782
    "Всё выглядело настолько мирно и обыденно, что внутри даже заворочалось какое-то глухое раздражение."
    # DOCX 3.0: абзац 15785
    "Увидев, что я застыл у порога, Белая пододвинула ко мне стул."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15786
    ns_white "Садись."
    # DOCX 3.0: абзац 15787
    "Я опустился на сиденье."
    # DOCX 3.0: абзац 15788
    "Она взяла со стола кувшин, налила воды в стакан и поставила передо мной."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15789
    ns_white "Выпей."
    # DOCX 3.0: абзац 15790
    "Я взял стакан правой рукой и только после первых глотков понял, до какой степени пересохло в горле."
    # DOCX 3.0: абзац 15792
    "Белая посмотрела на моё левое запястье, а затем обернулась к 2B."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15793
    ns_white "2B, сначала предупреди дежурных."
    # DOCX 3.0: абзац 15793
    ns_white "Участок аллеи со стороны эстрады, где вы вышли, закрыть с обоих концов."
    # DOCX 3.0: абзац 15793
    ns_white "Никто не должен туда соваться."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.28)
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15794
    ns_twob "Поставлю людей у ближайших развилок."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15795
    ns_white "Остальных, кто ещё у сцены, проведите в обход."
    # DOCX 3.0: абзац 15795
    ns_white "И проверьте, все ли дошли до домиков."
    # DOCX 3.0: абзац 15797
    ns_white "Причину разберём утром, но до рассвета там никто ходить не будет."
    # DOCX 3.0: абзац 15798
    "2B коротко кивнула и шагнула к двери."
label ns_ed_3_04903:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04909
    # DOCX служебная ремарка, абзац 15799: IF Семёна привела под арку Попола
    # DOCX 3.0: абзац 15800
    "Попола подошла к столу."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.16)
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(0.5)
    show ns_ed_popola automata_idle_neutral as ns_d1_popola at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15801
    ns_popola "Я успела только прикрыть царапину чистой тканью."
    # DOCX 3.0: абзац 15801
    ns_popola "Надо нормально обработать."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15802
    ns_white "Аптечка в шкафу, на средней полке."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 15803
    "Попола достала из шкафа белую коробку, пока за 2B закрывалась входная дверь, поставила её передо мной и придвинула себе свободный стул."
    jump ns_ed_3_04922
label ns_ed_3_04909:
    pass
    if not (True):
        jump ns_ed_3_04922
    $ ns_reveal_name('white')
    # DOCX служебная ремарка, абзац 15804: END
    # DOCX служебная ремарка, абзац 15805: IF Семёна привёл под арку другой персонаж
    # DOCX 3.0: абзац 15806
    "Белая окликнула 2B уже у самого порога."
    # DOCX 3.0: абзац 15807
    ns_white "И позови Пополу, пожалуйста, как предупредишь дежурных."
    # DOCX 3.0: абзац 15807
    ns_white "Она либо у медпункта, либо у себя."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15808
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 15809
    "Дверь за 2B закрылась."
    hide ns_d1_twob
    show ns_ed_white as ns_d1_white at ns_middle(.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 15810
    "Белая достала из шкафа аптечку и поставила её на край стола."
    # DOCX 3.0: абзац 15811
    "Пока мы ждали, я медленно допил воду."
    # DOCX 3.0: абзац 15812
    "Девятка стоял неподалёку и время от времени бросал на меня короткие взгляды."
    # DOCX 3.0: абзац 15813
    "Мне хотелось хоть что-то сказать ему, но стоило поднять глаза и наткнуться на его чужую чёрную куртку, как слова вылетали из головы."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 15814
    "Через несколько минут на крыльце зазвучали шаги и голоса, дверь открылась, и вместе с 2B вошла Попола."
    show ns_ed_white as ns_d1_white at ns_middle(.5)
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(.16)
    show ns_ed_popola automata_idle_neutral as ns_d1_popola at ns_middle(.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX служебная ремарка, абзац 15815: Спрайт: Попола (встревоженное, но собранное выражение лица)
    # DOCX 3.0: абзац 15816
    ns_popola "Семён, что случилось?"
    # DOCX 3.0: абзац 15818
    ns_semyon "Об бетон, блин."
    # DOCX 3.0: абзац 15818
    ns_semyon "Что там смотреть, царапина."
    # DOCX 3.0: абзац 15819
    "Попола быстро подошла и придвинула к моему стулу свой."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15820
    ns_popola "Давай я сама решу, царапина это или нет."
label ns_ed_3_04922:
    pass
    # DOCX служебная ремарка, абзац 15821: END
    # DOCX 3.0: абзац 15822
    "Попола раскрыла аптечку и разложила на столе всё нужное."
    $ ns_reveal_name('popola')
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('automata_thoughtful_worried',):
        show ns_ed_popola automata_thoughtful_worried as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 15823
    ns_popola "Положи руку на край стола, пожалуйста."
    # DOCX 3.0: абзац 15824
    "Я положил левое предплечье на стол."
label ns_ed_3_04926:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04928
    # DOCX служебная ремарка, абзац 15825: IF Семёна привела под арку Попола
    # DOCX 3.0: абзац 15826
    "Она аккуратно развязала узел, сняла платок с запястья и отложила в сторону."
    # DOCX 3.0: абзац 15827
    ns_popola "Хорошо, что сразу прикрыли."
    # DOCX 3.0: абзац 15829
    ns_semyon "Платок-то хоть отстирается?"
    # DOCX 3.0: абзац 15830
    ns_popola "Не забивай голову."
    # DOCX 3.0: абзац 15830
    ns_popola "Сейчас точно не об этом думать надо."
label ns_ed_3_04928:
    pass
    # DOCX служебная ремарка, абзац 15831: END
    # DOCX служебная ремарка, абзац 15832: SFX: тихое шипение антисептика, шуршание бинта
    # DOCX 3.0: абзац 15833
    "Попола тщательно промыла ссадину, смывая прилипшую к коже серую бетонную пыль."
    # DOCX 3.0: абзац 15834
    "Когда раствор попал в ранку, я резко поморщился."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15835
    ns_popola "Потерпи секунду."
    # DOCX 3.0: абзац 15835
    ns_popola "Почти всё."
    # DOCX 3.0: абзац 15836
    ns_semyon "Ай!"
    # DOCX 3.0: абзац 15836
    ns_semyon "Да нормально, нормально..."
    # DOCX 3.0: абзац 15837
    "Она промокнула кожу стерильной салфеткой, наложила аккуратную повязку и поправила края."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15838
    ns_popola "Не тянет?"
    # DOCX 3.0: абзац 15839
    "Я осторожно провернул кисть — бинт не мешал."
    # DOCX 3.0: абзац 15840
    ns_semyon "Нет."
    # DOCX 3.0: абзац 15840
    ns_semyon "Спасибо."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 15841
    ns_popola "Хорошо."
    # DOCX 3.0: абзац 15841
    ns_popola "До завтра постарайся не мочить."
    # DOCX 3.0: абзац 15842
    "Она сложила всё обратно и защёлкнула крышку аптечки."
    # DOCX 3.0: абзац 15844
    "Кровь смыли, ссадину закрыли, но произошедшее никуда не делось."
label ns_ed_3_04942:
    pass
    if not (ns_edition_route == 7):
        jump ns_ed_3_04944
    # DOCX служебная ремарка, абзац 15846: IF Семёна привела под арку Попола
    # DOCX 3.0: абзац 15847
    "На крыльце раздались быстрые шаги."
    play sound "sound/sfx/open_door_1.ogg" noloop volume 0.25000000
    # DOCX 3.0: абзац 15848
    "Дверь открылась, и в комнату вернулась 2B, плотно прикрыв створку и повернувшись к Белой."
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(.16)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    play sound "sound/sfx/close_door_campus_1.ogg" noloop volume 0.25000000
label ns_ed_3_04944:
    pass
    $ ns_reveal_name('twob')
    # DOCX служебная ремарка, абзац 15849: END
    # DOCX 3.0: абзац 15850
    ns_twob "Дежурные на местах."
    # DOCX 3.0: абзац 15850
    ns_twob "От эстрады всех пустили в обход."
    # DOCX 3.0: абзац 15850
    ns_twob "Сейчас проверяют домики."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15851
    ns_white "Хорошо."
    # DOCX 3.0: абзац 15851
    ns_white "Как закончат, пусть доложат мне."
    # DOCX 3.0: абзац 15853
    "Белая придвинула ещё один стул и села напротив меня."
    $ ns_reveal_name('white')
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('automata_reserved_strict',):
        show ns_ed_white automata_reserved_strict as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 15854
    ns_white "Семён."
    # DOCX 3.0: абзац 15854
    ns_white "Постарайся вспомнить точно, где ты был перед переходом."
    # DOCX 3.0: абзац 15855
    ns_semyon "На асфальтовой аллее."
    # DOCX 3.0: абзац 15855
    ns_semyon "Между эстрадой и жилыми домиками."
    # DOCX 3.0: абзац 15856
    "Я поставил пустой стакан на край стола."
    # DOCX 3.0: абзац 15857
    ns_white "Ты шёл один?"
    # DOCX 3.0: абзац 15858
    ns_semyon "Впереди несколько ребят шли."
    # DOCX 3.0: абзац 15858
    ns_semyon "Я отошёл к сосне, камушек из кеда вытряхнул, потом за ними."
    # DOCX 3.0: абзац 15858
    ns_semyon "Шум какой-то, стекло под ногой..."
    # DOCX 3.0: абзац 15858
    ns_semyon "И всё, развалины."
    # DOCX 3.0: абзац 15860
    ns_semyon "Как свет выключили."
    # DOCX 3.0: абзац 15860
    ns_semyon "То есть..."
    # DOCX 3.0: абзац 15860
    ns_semyon "не выключили, чёрт."
    # DOCX 3.0: абзац 15860
    ns_semyon "Другим стал."
    # DOCX 3.0: абзац 15860
    ns_semyon "Открываю глаза — многоэтажки разбитые."
    # DOCX 3.0: абзац 15861
    ns_white "С аллеи никуда не сворачивал?"
    # DOCX 3.0: абзац 15862
    ns_semyon "Нет."
    # DOCX 3.0: абзац 15862
    ns_semyon "Шёл строго прямо."
    # DOCX 3.0: абзац 15863
    "Она перевела взгляд на Девятку."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15864
    ns_white "Что ты нашёл на той стороне?"
    hide ns_d1_white
    hide ns_d1_twob
    hide ns_d1_popola
    show ns_ed_nines automata_idle_neutral as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15866
    ns_nines "Под аркой работал узел."
    # DOCX 3.0: абзац 15866
    ns_nines "Он удерживал конкретный участок дороги."
    # DOCX 3.0: абзац 15866
    ns_nines "Как только я его отключил, открылся обратный проход."
    show ns_ed_nines automata_idle_neutral as ns_d1_nines at ns_middle(0.28)
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15867
    ns_white "А причина самого первого перехода?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15869
    ns_nines "Не знаю."
    # DOCX 3.0: абзац 15869
    ns_nines "Узел объясняет, почему этот кусок держался открытым, но не объясняет, почему Семён туда попал."
    # DOCX 3.0: абзац 15870
    ns_semyon "То есть хрен поймёшь, где я в следующий раз провалюсь?"
    # DOCX 3.0: абзац 15871
    ns_nines "Я..."
    # DOCX 3.0: абзац 15871
    ns_nines "Пока не могу тебе сказать."
    # DOCX 3.0: абзац 15871
    ns_nines "И вовсе не факт, что ты сделал что-то не так."
    # DOCX 3.0: абзац 15872
    "Мой взгляд скользнул по письменному столу, и в голове всплыла вещь, с которой вчера всё завертелось."
    # DOCX 3.0: абзац 15873
    ns_semyon "А пластинка?"
    # DOCX 3.0: абзац 15875
    ns_semyon "Та, которую я вчера нашёл."
    # DOCX 3.0: абзац 15875
    ns_semyon "Она ещё здесь?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15876
    ns_white "Да."
    # DOCX 3.0: абзац 15877
    "Она встала, взяла ключ и отперла верхний ящик стола."
    # DOCX 3.0: абзац 15878
    "Она достала знакомый бумажный свёрток."
    # DOCX 3.0: абзац 15879
    "Белая осторожно развернула плотный верхний лист, под ним оказался второй, в который я заматывал находку в первый раз."
    # DOCX 3.0: абзац 15880
    "Внутри лежала тонкая металлическая пластинка со светлой полоской по краю."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15882
    ns_white "После вашего визита она из этого ящика не выходила."
    # DOCX 3.0: абзац 15884
    ns_semyon "Значит, с собой я её туда точно не утащил."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15885
    ns_nines "Точно нет."
    # DOCX 3.0: абзац 15885
    ns_nines "И в том шкафу стояла другая деталь — просто похожая."
    # DOCX 3.0: абзац 15886
    ns_semyon "Почему похожая?"
    # DOCX 3.0: абзац 15887
    ns_nines "Пока не знаю."
    # DOCX 3.0: абзац 15887
    ns_nines "Надо сравнивать."
    # DOCX 3.0: абзац 15888
    "Белая снова завернула пластинку в оба слоя бумаги, убрала в ящик и повернула ключ."
    # DOCX 3.0: абзац 15889
    "Я проводил её руку глазами: ещё вчера эта железка казалась просто любопытной загадкой, а сегодня на неё даже смотреть было противно."
    # DOCX 3.0: абзац 15890
    ns_semyon "Погодите."
    # DOCX 3.0: абзац 15890
    ns_semyon "А вы меня там вообще как нашли?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15892
    ns_nines "Я вернулся в домик после того, как помог убрать аппаратуру."
    # DOCX 3.0: абзац 15892
    ns_nines "Тебя нет, хотя ты ушёл раньше."
    # DOCX 3.0: абзац 15892
    ns_nines "Подождал немного и пошёл обратно к эстраде."
label ns_ed_3_04978:
    pass
    if not (ns_edition_route == 1):
        jump ns_ed_3_04980
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 15893: IF Семён днём проводил время с 9S
    # DOCX 3.0: абзац 15894
    ns_nines "Книгу на столе бросил — думал, по пути пересечёмся."
    # DOCX 3.0: абзац 15895
    "Вспомнился наш уговор дочитать «Чёрного слона»."
    # DOCX 3.0: абзац 15896
    "Как будто целая жизнь прошла с того момента, когда это было нашей главной заботой."
label ns_ed_3_04980:
    pass
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 15897: END
    # DOCX 3.0: абзац 15898
    ns_nines "Потом позвал 2B, и мы пошли искать вместе."
    # DOCX 3.0: абзац 15900
    ns_semyon "И вы тоже просто шли по аллее?"
    show ns_ed_nines automata_idle_neutral as ns_d1_nines at ns_middle(0.16)
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.5)
    show ns_ed_twob automata_idle_neutral as ns_d1_twob at ns_middle(0.84)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15901
    ns_twob "На обычной дорожке увидели чужой свет и дома."
    # DOCX 3.0: абзац 15901
    ns_twob "Перед тем как шагнуть туда, переоделись и собрались — не знали, на что нарвёмся."
    # DOCX 3.0: абзац 15903
    "Значит, они переоделись заранее."
    # DOCX 3.0: абзац 15904
    "Вот только зачем?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15905
    ns_twob "Внутри пошли на твой голос."
    # DOCX 3.0: абзац 15905
    ns_twob "У перекрёстка разделились, чтобы обойти завал и проверить второй вход, поэтому вышли к тебе не одновременно."
    # DOCX 3.0: абзац 15906
    ns_semyon "А обратно тем же путём не получилось?"
    # DOCX 3.0: абзац 15907
    "Девятка покачал головой."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15908
    ns_nines "Пробовали."
    # DOCX 3.0: абзац 15908
    ns_nines "За поворотом уже стояли те же руины, поэтому пришлось искать другой выход."
    # DOCX 3.0: абзац 15910
    ns_semyon "Замечательно."
    # DOCX 3.0: абзац 15912
    "Несколько долгих мгновений я молча переводил взгляд с Девятки на Белую, чувствуя, как внутри наконец собирается в один узел вся сегодняшняя усталость и злость."
    # DOCX 3.0: абзац 15913
    ns_semyon "А теперь объясните."
    # DOCX 3.0: абзац 15913
    ns_semyon "Откуда вы знаете, что это за железо?"
    # DOCX 3.0: абзац 15913
    ns_semyon "Откуда одежда?"
    # DOCX 3.0: абзац 15913
    ns_semyon "Почему среди этих развалин вообще ходят говорящие железяки?!"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15915
    ns_white "Семён…"
    # DOCX 3.0: абзац 15916
    ns_semyon "Да не надо мне сейчас «Семён»!"
    # DOCX 3.0: абзац 15918
    ns_semyon "Сегодня утром мы втроём ходили за спортплощадку."
    # DOCX 3.0: абзац 15918
    ns_semyon "Вы увидели там странный кусок покрытия и закрыли тропинку."
    # DOCX 3.0: абзац 15919
    "Я указал подбородком на перевязанное запястье."
    # DOCX 3.0: абзац 15920
    ns_semyon "Я вас послушал."
    # DOCX 3.0: абзац 15920
    ns_semyon "Пошёл обычной аллеей."
    # DOCX 3.0: абзац 15920
    ns_semyon "И всё равно провалился туда."
    # DOCX 3.0: абзац 15922
    ns_semyon "А там стоял и смотрел на вас как идиот."
    # DOCX 3.0: абзац 15922
    ns_semyon "Все всё знают, кроме меня."
    # DOCX 3.0: абзац 15924
    ns_semyon "Ты подошёл к этому шкафу, вытащил прибор и спокойно начал искать выход."
    # DOCX 3.0: абзац 15924
    ns_semyon "Ты даже не удивился, что такая штука вообще существует."
    # DOCX 3.0: абзац 15925
    "Он дёрнулся ответить, но я снова перевёл взгляд прямо на Белую."
    # DOCX 3.0: абзац 15926
    ns_semyon "Ну?"
    # DOCX 3.0: абзац 15926
    ns_semyon "Что ещё вы мне не сказали?"
    # DOCX 3.0: абзац 15928
    "Она не стала просить меня сбавить тон, не стала откладывать разговор до утра и не прятала глаза."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15929
    ns_white "Место, в которое ты сегодня попал, принадлежит другому миру."
    # DOCX 3.0: абзац 15931
    ns_semyon "Другому миру?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15932
    ns_white "Да."
    # DOCX 3.0: абзац 15932
    ns_white "И мы пришли оттуда."
    # DOCX 3.0: абзац 15933
    "Я медленно обвёл взглядом комнату."
    # DOCX 3.0: абзац 15934
    "Никто не дёрнулся и не возразил."
    # DOCX 3.0: абзац 15935
    ns_semyon "Все вы?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15936
    ns_white "Да."
    # DOCX 3.0: абзац 15938
    "Эти слова никак не стыковались с деревянными стенами домика."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15941
    ns_white "В нашем мире давно идёт война между андроидами и машинными формами жизни."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15943
    ns_white "Одежда, в которой ты их сегодня видел, — оттуда."
    # DOCX 3.0: абзац 15943
    ns_white "Здесь мы носим лагерную форму."
    # DOCX 3.0: абзац 15943
    ns_white "Это было моё распоряжение."
    # DOCX 3.0: абзац 15944
    "Перед глазами снова встала круглая ржавая голова, два светящихся отверстия и спокойный ломаный голос."
    # DOCX 3.0: абзац 15945
    ns_semyon "Те штуки на улице…"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15946
    ns_white "Машинные формы жизни."
    # DOCX 3.0: абзац 15947
    "Девятка стоял рядом со столом, держась за спинку стула."
    # DOCX 3.0: абзац 15948
    ns_semyon "А вы тогда…"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15949
    ns_white "Андроиды, Семён."
    # DOCX 3.0: абзац 15952
    "Я смотрел на соседа, с которым уже третий день делил домик."
    # DOCX 3.0: абзац 15953
    ns_semyon "Значит, ты…"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15954
    ns_nines "Да."
    # DOCX 3.0: абзац 15956
    "Я перевёл глаза на 2B, стоявшую у самой двери."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 15957
    ns_twob "Я тоже."
    # DOCX 3.0: абзац 15958
    "Попола, всё ещё сидевшая рядом со мной, опустила ладони на колени."
    # DOCX 3.0: абзац 15959
    "Я посмотрел на аккуратную белую повязку, которую она только что завязала."
    # DOCX 3.0: абзац 15961
    "Чего угодно я ждал от этого лагеря за все свои круги, но точно не этого."
    # DOCX 3.0: абзац 15962
    "Я же ел с ними за одним столом, спорил, таскал скамейки, слушал гитару."
    # DOCX 3.0: абзац 15963
    "Девятка выступал с «Чёрным слоном», 6O возилась с цветами, Девола пела."
    # DOCX 3.0: абзац 15965
    "Не мог же Девятка всё это время притворяться."
    # DOCX 3.0: абзац 15965
    "Или мог?"
    # DOCX 3.0: абзац 15965
    "Я уже не знал, во что верить."
    # DOCX 3.0: абзац 15966
    ns_semyon "И когда вы собирались мне это рассказать?"
    # DOCX 3.0: абзац 15966
    ns_semyon "Когда меня оттуда по кусочкам принесут?"
    # DOCX 3.0: абзац 15967
    "Белая не отвела взгляда."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15968
    ns_white "Не надо."
    # DOCX 3.0: абзац 15968
    ns_white "Я решила отложить разговор."
    # DOCX 3.0: абзац 15968
    ns_white "Ты только приехал, я хотела дать тебе время освоиться."
    # DOCX 3.0: абзац 15969
    ns_semyon "А остальные?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15970
    ns_white "Я попросила их придерживаться этого решения."
    # DOCX 3.0: абзац 15972
    ns_semyon "За меня решили."
    # DOCX 3.0: абзац 15972
    ns_semyon "Как удобно, да?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15973
    ns_white "Да."
    # DOCX 3.0: абзац 15973
    ns_white "Я считала, что так тебе будет спокойнее."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15975
    ns_white "Я ошиблась."
    # DOCX 3.0: абзац 15977
    "За открытым окном ровно стрекотали сверчки, вдалеке приглушённо переговаривались последние припозднившиеся пионеры."
    # DOCX 3.0: абзац 15978
    "Внутри ещё оставалось достаточно злости, чтобы высказать всё, что накопилось за этот час."
    # DOCX 3.0: абзац 15979
    "Но с каждой секундой доходило, что кричать здесь бессмысленно — особенно когда человек напротив не выкручивается и не прячется за приказами, а прямо признаёт собственный просчёт."
    # DOCX 3.0: абзац 15980
    ns_semyon "Так."
    # DOCX 3.0: абзац 15980
    ns_semyon "Хватит."
    # DOCX 3.0: абзац 15980
    ns_semyon "Я сейчас не вынесу лекции про всю историю вашего мира."
    # DOCX 3.0: абзац 15982
    ns_semyon "У меня голова..."
    # DOCX 3.0: абзац 15982
    ns_semyon "Да я половины из того, что услышал, пока не понимаю."
    # DOCX 3.0: абзац 15984
    ns_semyon "Только больше за меня не решайте, ладно?"
    # DOCX 3.0: абзац 15986
    ns_semyon "Знаете, что рядом такая дрянь, — скажите."
    # DOCX 3.0: абзац 15986
    ns_semyon "Не знаете — так и скажите."
    # DOCX 3.0: абзац 15986
    ns_semyon "Не надо придумывать ответ."
    # DOCX 3.0: абзац 15988
    ns_semyon "Я чуть там не остался."
    # DOCX 3.0: абзац 15988
    ns_semyon "И если вокруг всё трещит по швам, не делайте вид, что всё в порядке."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15989
    ns_white "Понимаю."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 15991
    ns_white "С этого момента все сведения, от которых зависит твоя безопасность, ты будешь получать наравне с остальными."
    # DOCX 3.0: абзац 15993
    ns_semyon "Даже если вам снова покажется, что мне спокойнее этого не слышать?"
    # DOCX 3.0: абзац 15994
    ns_white "Даже тогда."
    # DOCX 3.0: абзац 15996
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 15996
    ns_semyon "Я запомню."
    # DOCX 3.0: абзац 15997
    "Девятка тихо отодвинул свободный стул и сел рядом."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 15998
    ns_nines "Семён…"
    # DOCX 3.0: абзац 16000
    "Несколько мгновений он молча смотрел на собственные ладони."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16001
    ns_nines "Помнишь, вчера вечером ты принёс ту пластинку и попросил посмотреть?"
    # DOCX 3.0: абзац 16002
    ns_semyon "Помню."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16003
    ns_nines "И мы вместе решили отнести её Белой."
    # DOCX 3.0: абзац 16004
    ns_semyon "Да."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16006
    ns_nines "Я правда не знал, что это за деталь!"
    # DOCX 3.0: абзац 16006
    ns_nines "И сейчас не знаю, почему дорога..."
    # DOCX 3.0: абзац 16006
    ns_nines "Семён, я ведь не нарочно."
    # DOCX 3.0: абзац 16007
    "Он запнулся."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16008
    ns_nines "А про себя мог сказать."
    # DOCX 3.0: абзац 16008
    ns_nines "Я знаю."
    # DOCX 3.0: абзац 16009
    ns_semyon "Вот именно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16010
    ns_nines "Прости."
    # DOCX 3.0: абзац 16011
    "Я отвёл взгляд к тёмному окну."
    # DOCX 3.0: абзац 16012
    "Проще всего было бы бросить дежурное «да ладно, проехали» — он ведь помог мне выбраться из города."
    # DOCX 3.0: абзац 16013
    "Вот только прямо сейчас это было бы чистым враньём."
    # DOCX 3.0: абзац 16014
    ns_semyon "Девятка, пожалуйста."
    # DOCX 3.0: абзац 16014
    ns_semyon "Мне время нужно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16015
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 16016
    "Он не стал упрашивать, оправдываться или договаривать что-то вдогонку — и за это я сейчас был благодарен ему куда больше, чем за любые извинения."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16018
    ns_white "Кроме самого узла, удалось вытащить что-нибудь ещё?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16020
    ns_nines "Там была старая запись."
    # DOCX 3.0: абзац 16020
    ns_nines "Название лагеря и имя Семёна."
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('automata_reserved_strict',):
        show ns_ed_white automata_reserved_strict as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16022
    ns_white "Ты её сохранил?"
label ns_ed_3_05094:
    pass
    if not (ns_edition_flags.get('day3_save_record', -1) == 0):
        jump ns_ed_3_05106
    # DOCX служебная ремарка, абзац 16023: IF Семён разрешил одну попытку сохранения записи
    # DOCX 3.0: абзац 16024
    "Девятка достал из внутреннего кармана куртки свой компактный прибор."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16025
    ns_nines "Да, она здесь."
    # DOCX 3.0: абзац 16025
    ns_nines "После копирования я её не открывал."
    # DOCX 3.0: абзац 16026
    "Он положил прибор на стол экраном вниз, не включая."
    # DOCX 3.0: абзац 16028
    ns_semyon "Значит, внутри правда что-то про меня?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16029
    ns_nines "По крайней мере, твоё имя там стояло."
    # DOCX 3.0: абзац 16029
    ns_nines "Что именно в самом файле — ещё предстоит увидеть."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16031
    ns_white "Предлагаю открыть запись завтра."
    # DOCX 3.0: абзац 16031
    ns_white "Всем вместе."
    # DOCX 3.0: абзац 16032
    ns_semyon "При мне?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16033
    ns_white "Разумеется."
    # DOCX 3.0: абзац 16034
    "Я на миг заколебался: с одной стороны, руки чесались потребовать открыть её прямо сейчас, с другой — голова уже трещала от сегодняшних откровений."
    # DOCX 3.0: абзац 16035
    ns_semyon "Давайте завтра."
    # DOCX 3.0: абзац 16036
    "Девятка убрал прибор обратно в карман."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16037
    ns_nines "До завтра я его не трону."
    jump ns_ed_3_05117
label ns_ed_3_05106:
    pass
    if not (ns_edition_flags.get('day3_save_record', -1) == 1):
        jump ns_ed_3_05117
    # DOCX служебная ремарка, абзац 16038: END
    # DOCX служебная ремарка, абзац 16039: IF Семён решил отключить узел без задержки
    # DOCX 3.0: абзац 16040
    "Девятка покачал головой."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16041
    ns_nines "Нет."
    # DOCX 3.0: абзац 16041
    ns_nines "Мы решили не рисковать и не задерживаться."
    # DOCX 3.0: абзац 16042
    ns_semyon "Это я сказал рубить сразу."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16044
    ns_white "В той обстановке это было трезвое решение."
    # DOCX 3.0: абзац 16045
    "Девятка достал из кармана компактный прибор."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16046
    ns_nines "Остались только короткие сигналы и запросы, которые я снял до того, как вылезла запись."
    # DOCX 3.0: абзац 16046
    ns_nines "Самого файла у нас нет."
    # DOCX 3.0: абзац 16047
    "Может, и в коротких строчках найдётся зацепка."
    # DOCX 3.0: абзац 16047
    "Но разбираться сейчас не было сил."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16048
    ns_white "Завтра посмотрим всё, что сохранилось."
    # DOCX 3.0: абзац 16048
    ns_white "Вместе с Семёном."
    # DOCX 3.0: абзац 16049
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 16050
    "Девятка спрятал прибор обратно в карман."
label ns_ed_3_05117:
    pass
    # DOCX служебная ремарка, абзац 16051: END
    # DOCX 3.0: абзац 16052
    "Белая взяла со стола чистый лист бумаги и положила рядом карандаш."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16053
    ns_white "К утру набросаю общую схему."
    # DOCX 3.0: абзац 16053
    ns_white "Нанесу утреннюю находку, закрытый обход, основную аллею и точку, где вы вышли."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16055
    ns_white "После завтрака соберёмся и спокойно всё разберём — отдельно то, что знаем точно, и отдельно предположения."
    # DOCX 3.0: абзац 16056
    ns_semyon "И про ваш мир тоже?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16057
    ns_white "Да."
    # DOCX 3.0: абзац 16057
    ns_white "Расскажу всё, что смогу объяснить."
    # DOCX 3.0: абзац 16059
    ns_semyon "Хорошо."
    # DOCX 3.0: абзац 16059
    ns_semyon "Только на сегодня давайте правда закончим."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16061
    ns_white "Конечно."
    # DOCX 3.0: абзац 16062
    "2B отступила к выходу."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 16063
    ns_twob "Переоденусь и вернусь к дежурным."
    # DOCX 3.0: абзац 16063
    ns_twob "Если что-то заметим — сразу доложу."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16064
    ns_white "Спасибо."
    # DOCX 3.0: абзац 16065
    "Она открыла дверь и вышла первой."
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
label ns_ed_3_05132:
    pass
    if not (ns_edition_route == 2):
        jump ns_ed_3_05135
    hide ns_d1_nines
    hide ns_d1_white
    hide ns_d1_twob
    $ renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 2:
        show ns_ed_a2 automata_idle_neutral as ns_d1_a2 at ns_middle(0.5)
        $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 16066: IF Семёна привела под арку A2
    # DOCX 3.0: абзац 16068
    ns_a2 "Я с ней."
    # DOCX 3.0: абзац 16068
    ns_a2 "Помогу перекрыть подход у развилки."
    hide ns_d1_a2
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 16069
    "Она коротко попрощалась и вышла на крыльцо — через приоткрытую дверь я увидел, как она догнала 2B на ступеньках."
    jump ns_ed_3_05147
label ns_ed_3_05135:
    pass
    if not (ns_edition_route == 3):
        jump ns_ed_3_05139
    if ns_edition_route == 2:
        show ns_ed_a2 automata_idle_neutral as ns_d1_a2 at ns_middle(0.28)
        $ renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 3:
        show ns_ed_sixo automata_idle_neutral as ns_d1_sixo at ns_middle(0.72)
        $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('sixo')
    # DOCX служебная ремарка, абзац 16070: END
    # DOCX служебная ремарка, абзац 16071: IF Семёна привела под арку 6O
    # DOCX 3.0: абзац 16072
    "6O задержалась у самой двери и обернулась ко мне."
    # DOCX 3.0: абзац 16073
    ns_sixo "Я заскочу к себе, а потом немного посижу на площади."
    # DOCX 3.0: абзац 16073
    ns_sixo "Если захочешь — подходи."
    # DOCX 3.0: абзац 16075
    ns_sixo "Буду на скамейке под фонарём."
    # DOCX 3.0: абзац 16076
    ns_semyon "Ладно."
    # DOCX 3.0: абзац 16076
    ns_semyon "Мы с Девяткой тоже скоро выйдем."
    # DOCX 3.0: абзац 16077
    "6O кивнула, попрощалась со всеми и тихо вышла."
    hide ns_d1_sixo
    $ renpy.with_statement(Dissolve(.55), always=True)
    jump ns_ed_3_05147
label ns_ed_3_05139:
    pass
    if not (ns_edition_route == 4):
        jump ns_ed_3_05143
    if ns_edition_route == 2:
        show ns_ed_a2 automata_idle_neutral as ns_d1_a2 at ns_middle(0.16)
        $ renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 3:
        show ns_ed_sixo automata_idle_neutral as ns_d1_sixo at ns_middle(0.5)
        $ renpy.with_statement(Dissolve(.55), always=True)
    if ns_edition_route == 4:
        show ns_ed_twentyone automata_idle_neutral as ns_d1_twentyone at ns_middle(0.84)
        $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twentyone')
    # DOCX служебная ремарка, абзац 16078: END
    # DOCX служебная ремарка, абзац 16079: IF Семёна привела под арку 21O
    # DOCX 3.0: абзац 16081
    ns_twentyone "Заберу оставшиеся карточки под навесом у мастерской."
    # DOCX 3.0: абзац 16082
    ns_semyon "До завтра."
    # DOCX 3.0: абзац 16083
    ns_twentyone "До завтра, Семён."
    # DOCX 3.0: абзац 16084
    "Она попрощалась с остальными и вышла из домика."
    hide ns_d1_twentyone
    $ renpy.with_statement(Dissolve(.55), always=True)
    jump ns_ed_3_05147
label ns_ed_3_05143:
    pass
    if not (ns_edition_route == 6):
        jump ns_ed_3_05147
    hide ns_d1_a2
    hide ns_d1_sixo
    hide ns_d1_twentyone
    show ns_ed_devola automata_idle_neutral as ns_d1_devola at ns_middle(0.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX служебная ремарка, абзац 16085: END
    # DOCX служебная ремарка, абзац 16086: IF Семёна привела под арку Девола
    # DOCX 3.0: абзац 16087
    "Девола шагнула к порогу."
    # DOCX 3.0: абзац 16088
    ns_devola "Надо гитару из медпункта забрать, я её там после концерта оставила."
    # DOCX 3.0: абзац 16090
    ns_devola "Спокойной ночи, Семён."
    # DOCX 3.0: абзац 16091
    ns_semyon "Спокойной."
    # DOCX 3.0: абзац 16092
    "Она вышла, аккуратно прикрыв за собой дверь."
    hide ns_d1_devola
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
label ns_ed_3_05147:
    pass
    stop music fadeout 2
    hide ns_d1_a2
    hide ns_d1_sixo
    hide ns_d1_twentyone
    hide ns_d1_devola
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    # DOCX служебная ремарка, абзац 16093: END
    # DOCX 3.0: абзац 16094
    "Я поднялся со стула."
    # DOCX 3.0: абзац 16095
    "Ноги всё ещё были ватными, но оставаться здесь дальше не хотелось ни минуты."
    # DOCX 3.0: абзац 16096
    "Белая тоже встала."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.72)
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_d1_nines'):
        show ns_ed_white as ns_d1_white at ns_middle(.5)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16097
    ns_white "Если сейчас тебе некомфортно возвращаться в свой домик, можем поселить тебя отдельно."
    # DOCX 3.0: абзац 16098
    "Я глянул на Девятку — он не сказал ни слова."
    # DOCX 3.0: абзац 16100
    "Переезжать в другой домик?"
    # DOCX 3.0: абзац 16101
    "И что дальше — бегать по лагерю от того, с кем ещё вчера спокойно сидел за одним столом?"
    # DOCX 3.0: абзац 16102
    "Да и оставаться в пустой комнате в одиночку после такого вечера мне точно не хотелось."
    # DOCX 3.0: абзац 16103
    ns_semyon "Нет."
    # DOCX 3.0: абзац 16103
    ns_semyon "Останусь у себя."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16105
    ns_white "Хорошо."
    # DOCX 3.0: абзац 16106
    "Девятка поднялся со стула."
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.5)
    show ns_ed_nines automata_idle_neutral as ns_d1_nines at ns_middle(0.84)
    $ ns_space_edition_cast(); renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16107
    ns_nines "Пойдём вместе?"
    # DOCX 3.0: абзац 16108
    ns_semyon "Пойдём."
    # DOCX 3.0: абзац 16109
    "Он уже двинулся к двери, но я остановил его."
    # DOCX 3.0: абзац 16110
    ns_semyon "Девятка."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16112
    ns_nines "Что?"
    # DOCX 3.0: абзац 16114
    ns_semyon "Давай сегодня свет сразу гасить не будем."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 16116
    ns_nines "Хорошо."
    # DOCX 3.0: абзац 16116
    ns_nines "Оставим включённым."
    # DOCX 3.0: абзац 16117
    "Попола убрала аптечку обратно в шкаф."
    hide ns_d1_devola
    hide ns_d1_white
    hide ns_d1_nines
    show ns_ed_popola automata_idle_neutral as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 16118
    ns_popola "Если бинт испачкается или начнёт мешать — утром сразу заходи в медпункт."
    # DOCX 3.0: абзац 16120
    ns_semyon "Спасибо."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('automata_idle_gentle_smile',):
        show ns_ed_popola automata_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 16123
    ns_semyon "Тогда до утра."
    show ns_ed_popola automata_idle_gentle_smile as ns_d1_popola at ns_middle(0.28)
    show ns_ed_white automata_idle_neutral as ns_d1_white at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 16124
    ns_white "До утра, Семён."
    # DOCX 3.0: абзац 16126
    "Я шагнул в дверь, которую Девятка уже придержал, и вышел наружу."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_night', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX служебная ремарка, абзац 16127: Пауза
    # DOCX служебная ремарка, абзац 16128: Переход: dissolve / Фон: ext_house_of_mt_night — крыльцо домика Белой ночью / SFX: шелест листвы, вдалеке тихо хлопает дверь одного из домиков
    # DOCX 3.0: абзац 16130
    "Я опёрся правой ладонью о перила и глубоко втянул воздух."
    # DOCX 3.0: абзац 16131
    "Несколько минут я так и простоял."
    # DOCX 3.0: абзац 16131
    "На улице всё было как обычно."
    # DOCX 3.0: абзац 16131
    "Даже обидно стало."
    # DOCX 3.0: абзац 16134
    "Из-за спины, сквозь окно домика, ложился мягкий жёлтый свет настольной лампы."
    # DOCX 3.0: абзац 16135
    "Я опустил глаза на свою перевязанную руку."
    # DOCX 3.0: абзац 16136
    "Мне объяснили, кто они такие."
    # DOCX 3.0: абзац 16136
    "Что за херня происходит со мной — так и нет."
    if ns_edition_route == 0:
        jump ns_ed_3_05186
    elif ns_edition_route == 1:
        jump ns_ed_3_05256
    elif ns_edition_route == 2:
        jump ns_ed_3_05310
    elif ns_edition_route == 3:
        jump ns_ed_3_05371
    elif ns_edition_route == 4:
        jump ns_ed_3_05438
    elif ns_edition_route == 5:
        jump ns_ed_3_05508
    elif ns_edition_route == 6:
        jump ns_ed_3_05564
    elif ns_edition_route == 7:
        jump ns_ed_3_05630
    jump ns_ed_3_05185
