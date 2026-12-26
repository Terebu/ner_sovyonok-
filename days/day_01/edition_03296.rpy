# -*- coding: utf-8 -*-
label ns_ed_1_03296:
    pass
    $ save_name = "Сцена 4. Последняя песня"
    $ ns_d1_scene_name = "Сцена 4. Последняя песня"
    $ ns_v611_scene = "Сцена 4. Последняя песня"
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
    $ ns_background('ext_stage_normal_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.28)
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 4849
    "Сумерки тем временем окончательно сгустились."
    # DOCX 3.0: абзац 4850
    "От заката за крышами осталась только узкая полоска, и на лагерь легла настоящая летняя ночь."
    # DOCX 3.0: абзац 4851
    "Я не заметил, сколько именно прошло времени."
    # DOCX 3.0: абзац 4852
    "Девола сыграла ещё пару спокойных мелодий, потом переключилась на что-то поживее."
    # DOCX 3.0: абзац 4853
    "Попола то подпевала вполголоса, то останавливала сестру посреди такта, чтобы разобрать переход или поспорить о том, где именно нужно придержать паузу."
    # DOCX 3.0: абзац 4854
    "В одном месте Девола и правда разогналась, и Попола тут же вскинула руку:"
    # DOCX 3.0: абзац 4855
    ns_popola "Стоп."
    # DOCX 3.0: абзац 4855
    ns_popola "Опять торопишься."
    # DOCX 3.0: абзац 4856
    ns_devola "Да нормально же шло!"
    # DOCX 3.0: абзац 4857
    ns_popola "Вступление нормально, а дальше ты понеслась."
    # DOCX 3.0: абзац 4858
    "Девола вздохнула, глянула на струны и кивнула:"
    # DOCX 3.0: абзац 4859
    ns_devola "Ладно, давай заново."
    # DOCX 3.0: абзац 4860
    "Повторила медленнее."
    # DOCX 3.0: абзац 4861
    ns_popola "Вот."
    # DOCX 3.0: абзац 4861
    ns_popola "Совсем другое дело."
    # DOCX 3.0: абзац 4862
    ns_devola "Тебе угодить труднее, чем всему лагерю на концерте."
    # DOCX 3.0: абзац 4863
    ns_popola "Зато я тебя действительно слушаю."
    # DOCX 3.0: абзац 4864
    ns_semyon "Строгий у вас отдел контроля качества."
    # DOCX 3.0: абзац 4865
    ns_devola "Не то слово."
    # DOCX 3.0: абзац 4866
    ns_popola "Иначе она бы давно играла как попало."
    # DOCX 3.0: абзац 4867
    ns_devola "Спасибо за доверие!"
    # DOCX 3.0: абзац 4868
    "Обе улыбнулись."
    # DOCX 3.0: абзац 4869
    "Над головой уже совсем потемнело — проступили первые бледные звёзды, а очертания дальних скамеек и кустов почти расплылись в темноте, хотя сёстры, похоже, этого даже не замечали."
    # DOCX 3.0: абзац 4870
    "Наконец Попола покосилась на светящиеся окна жилых домиков."
    # DOCX 3.0: абзац 4871
    ns_popola "Девола, кажется, мы засиделись."
    # DOCX 3.0: абзац 4871
    ns_popola "Скоро отбой."
    # DOCX 3.0: абзац 4872
    "Девола остановила руку на струнах."
    # DOCX 3.0: абзац 4873
    "Мгновение она смотрела на гитару, решая, не сыграть ли ещё одну на дорожку, но потом вздохнула и улыбнулась."
    # DOCX 3.0: абзац 4874
    ns_devola "Ладно."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.55), always=True)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    play music "mods/Nier sovyonok/audio/ost/asnam_the_porch_at_twilight.ogg" noloop fadeout 1.0 fadein 1.5 volume .65
    $ ns_reveal_name('devola')
    stop music fadeout 2
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4874
    ns_devola "На сегодня антракт до завтра."
    show ns_ed_cg ed1_6 as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 4875
    "Она приглушила струны ладонью."
    # DOCX 3.0: абзац 4876
    "Я поднялся со скамейки."
    # DOCX 3.0: абзац 4877
    ns_semyon "Спасибо за вечер."
    # DOCX 3.0: абзац 4877
    ns_semyon "Мне правда понравилось."
    $ ns_reveal_name('popola')
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4878
    ns_devola "Правда?"
    # DOCX 3.0: абзац 4879
    ns_semyon "Конечно."
    # DOCX 3.0: абзац 4879
    ns_semyon "Не каждый день попадаешь на живой концерт, да ещё и бесплатно."
    # DOCX 3.0: абзац 4880
    ns_devola "А то мы обычно только вдвоём друг друга слушаем… Новая публика не помешает."
    # DOCX 3.0: абзац 4881
    "Попола медленно повернула голову к сестре."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4882
    ns_popola "Тебе уже надоело меня слушать?"
    # DOCX 3.0: абзац 4883
    "Девола на миг замерла — улыбка никуда не делась, но за ней мелькнула какая-то тихая, старая тень, которую она тут же привычно спрятала за шуткой."
    # DOCX 3.0: абзац 4884
    ns_devola "Я такого не говорила!"
    # DOCX 3.0: абзац 4885
    ns_popola "Но прозвучало подозрительно похоже."
    # DOCX 3.0: абзац 4886
    ns_devola "Ну всё, теперь тебе придётся спеть ещё что-нибудь, чтобы я доказала обратное."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_laughing',):
        show ns_ed_popola pioneer_idle_laughing as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4887
    "Попола мягко рассмеялась."
    # DOCX 3.0: абзац 4888
    ns_popola "Не сегодня."
    # DOCX 3.0: абзац 4889
    ns_devola "Жаль."
    # DOCX 3.0: абзац 4889
    ns_devola "Я уже настроилась."
    # DOCX 3.0: абзац 4890
    ns_semyon "Думаю, ещё успеете устроить второй вечер."
    # DOCX 3.0: абзац 4891
    ns_devola "Само собой."
    # DOCX 3.0: абзац 4891
    ns_devola "Мы только разогрелись."
    # DOCX 3.0: абзац 4892
    "Она бережно подхватила гитару, Попола встала рядом, и мы втроём пошли от эстрады в сторону домиков."
    $ ns_reveal_name('devola')
    # DOCX служебная ремарка, абзац 4893: Фон: ext_path_night — тёмная дорожка между деревьями к жилым домикам, свет фонарей вдалеке (стандартный фон БЛ)
    # DOCX служебная ремарка, абзац 4894: Звук: стрекот сверчков, приглушённые голоса из окон
    # DOCX 3.0: абзац 4895
    "Когда гитара стихла, ночной лагерь сразу зазвучал громче: трещали сверчки, где-то вдали перекликались пионеры."
    $ ns_reveal_name('devola')
    show expression 'ns_ed_popola pioneer_idle_gentle_smile' as ns_d1_popola at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4896
    "Я шёл рядом, засунув руки в карманы."
    hide ns_ed_frame
    $ ns_background('ext_houses_sunset', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_evening')
    # DOCX 3.0: абзац 4897
    "Некоторое время мы молчали, а потом Девола тихо напела пару тактов из последней песни — так, себе под нос."
    # DOCX 3.0: абзац 4898
    "Попола глянула на неё и сразу подхватила вторым голосом."
    # DOCX 3.0: абзац 4899
    "Без гитары их дуэт звучал ещё теплее и естественнее."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4900
    "Девола вела основную линию легко и без нажима, а Попола мягко подстраивалась вторым голосом, меняя интонацию ровно там, где песня просила паузы."
    # DOCX 3.0: абзац 4901
    "Я шёл рядом, стараясь не сбить их даже случайным хрустом ветки под кедом, и просто слушал."
    # DOCX 3.0: абзац 4902
    "Заметив, что я прислушиваюсь, Девола повернулась ко мне с улыбкой."
    show expression 'ns_ed_popola pioneer_idle_neutral' as ns_d1_popola at ns_middle(0.28)
    show expression 'ns_ed_devola pioneer_idle_neutral' as ns_d1_devola at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('devola')
    # DOCX 3.0: абзац 4903
    ns_devola "Захочешь послушать ещё — приходи."
    # DOCX 3.0: абзац 4903
    ns_devola "У нас песен на всю смену хватит."
    # DOCX 3.0: абзац 4904
    ns_semyon "Обязательно."
    # DOCX 3.0: абзац 4904
    ns_semyon "Теперь хотя бы знаю, где вас искать."
    if renpy.showing('ns_d1_popola') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_popola') != ('pioneer_idle_gentle_smile',):
        show ns_ed_popola pioneer_idle_gentle_smile as ns_d1_popola at renpy.get_at_list('ns_d1_popola')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 4905
    ns_popola "Только в следующий раз приходи пораньше."
    # DOCX 3.0: абзац 4906
    ns_semyon "Чтобы ничего не пропустить?"
    # DOCX 3.0: абзац 4907
    ns_popola "Именно."
    # DOCX 3.0: абзац 4908
    ns_semyon "Постараюсь."
    # DOCX 3.0: абзац 4909
    "Девола снова тихо подхватила мелодию, Попола вступила следом, и мы дошли до развилки у домиков."
    $ ns_reveal_name('popola')
    # DOCX 3.0: абзац 4910
    "Первый день подходил к концу."
    # DOCX 3.0: абзац 4911
    "Утром я ещё озирался по сторонам на площади, пытаясь понять, куда на этот раз закинуло, кто все эти люди и каких сюрпризов ждать от смены."
    # DOCX 3.0: абзац 4912
    "А к ночи успел повозиться с радио, цветами, бельём, поговорить с Белой без её вечных списков и просидеть полвечера под живую гитару."
    # DOCX 3.0: абзац 4913
    "И что самое непривычное — сегодня мне впервые за долгое время не хотелось срочно искать выход из лагеря."
    # DOCX 3.0: абзац 4914
    "По крайней мере, не прямо сейчас."
    # DOCX 3.0: абзац 4915
    "Вечер вышел по-настоящему хорошим — спокойным, живым и без единого фальшивого момента."
    # DOCX 3.0: абзац 4916
    "И, кажется, я наконец начинал привыкать к мысли, что здесь можно просто жить, не разбирая каждую минуту на винтики и не ища подвох за каждым поворотом."
    jump ns_ed_1_03342
