# -*- coding: utf-8 -*-
label ns_ed_3_02405:
    pass
    $ save_name = "D3-03F-1 — Завтра в это же время"
    $ ns_d1_scene_name = "D3-03F-1 — Завтра в это же время"
    $ ns_v611_scene = "D3-03F-1"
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
    $ ns_edition_flags['day3_white_tea'] = 0
    show ns_ed_cg ed3_d3cg_07_white_mug_plan as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 12601: CHOICE / OPTION «Завтра в это же время» / OPTION «Приятный перерыв» / END
    # DOCX служебная ремарка, абзац 12602: Вариант 1. Завтра в это же время
    # DOCX 3.0: абзац 12603
    "Я допил чай и поставил пустую кружку на стол."
    # DOCX 3.0: абзац 12604
    ns_semyon "Слушайте, а завтра примерно в это же время у вас найдётся свободная минутка?"
    # DOCX 3.0: абзац 12605
    "Белая повернулась ко мне."
    show expression 'ns_ed_white pioneer_idle_neutral' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12606
    ns_white "Возможно."
    # DOCX 3.0: абзац 12606
    ns_white "А что?"
    # DOCX 3.0: абзац 12607
    ns_semyon "Подумал, что было бы здорово повторить."
    # DOCX 3.0: абзац 12607
    ns_semyon "Просто так посидеть."
    # DOCX 3.0: абзац 12608
    "Она покосилась на отодвинутую схему эстрады."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12609
    ns_white "Снова будем передвигать лагерную мебель кружками?"
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 12610
    ns_semyon "Предлагаю завтра ограничиться исключительно чаем."
    if renpy.showing('ns_d1_white') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_white') != ('pioneer_idle_slight_smile',):
        show ns_ed_white pioneer_idle_slight_smile as ns_d1_white at renpy.get_at_list('ns_d1_white')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12611
    "Белая улыбнулась, подтянула лежавший рядом с папкой блокнот и открыла его."
    # DOCX 3.0: абзац 12612
    "Я молча подождал, пока она пробежит глазами расписание."
    # DOCX 3.0: абзац 12613
    "Судя по плотности записей, вырвать свободное окно в её графике было задачей со звёздочкой."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12614
    ns_white "Завтра около четырёх должна освободиться."
    # DOCX 3.0: абзац 12615
    "Она закрыла блокнот."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12616
    ns_white "Заходи."
    # DOCX 3.0: абзац 12616
    ns_white "Если не свалится ничего экстренного, посидим."
    # DOCX 3.0: абзац 12617
    ns_semyon "Отлично."
    # DOCX 3.0: абзац 12617
    ns_semyon "Значит, около четырёх."
    # DOCX 3.0: абзац 12618
    "Она улыбнулась и положила блокнот обратно к папке."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12619
    ns_white "Только не выдумывай заранее какой-нибудь официальный предлог."
    show expression 'ns_ed_white pioneer_idle_slight_smile' as ns_d1_white at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 12620
    ns_semyon "Эх, а я уже почти придумал новую проблему с расстановкой столов."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12621
    ns_white "Оставь столы в покое хотя бы до завтра."
    # DOCX 3.0: абзац 12622
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 12623
    "Я поднялся и взял свою кружку."
    # DOCX 3.0: абзац 12624
    ns_semyon "Куда её поставить?"
    # DOCX 3.0: абзац 12625
    "Белая кивнула на столик у чайника."
    # DOCX 3.0: абзац 12626
    "Я отнёс кружку, аккуратно задвинул стул и обернулся."
    # DOCX 3.0: абзац 12627
    ns_semyon "Спасибо за чай."
    # DOCX 3.0: абзац 12627
    ns_semyon "И за спокойный час."
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12628
    ns_white "И тебе спасибо."
    # DOCX 3.0: абзац 12628
    ns_white "Хорошо посидели."
    # DOCX 3.0: абзац 12629
    "Она так и осталась сидеть за столом, обхватив свою кружку ладонями."
    # DOCX 3.0: абзац 12630
    "Папка со схемой по-прежнему лежала на дальнем краю."
    # DOCX 3.0: абзац 12631
    ns_semyon "Тогда до завтра?"
    $ ns_reveal_name('white')
    # DOCX 3.0: абзац 12632
    ns_white "До завтра."
    # DOCX 3.0: абзац 12632
    ns_white "Впрочем, вечером на чтениях ещё увидимся."
    # DOCX 3.0: абзац 12633
    ns_semyon "Точно."
    # DOCX 3.0: абзац 12633
    ns_semyon "На эстраде."
    # DOCX 3.0: абзац 12634
    "Я подошёл к выходу, открыл дверь и шагнул на крыльцо."
    hide ns_ed_frame
    $ ns_background('ext_house_of_mt_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    # DOCX служебная ремарка, абзац 12635: Переход: домик Белой -> аллея — ext_house_of_sl_day
    # DOCX 3.0: абзац 12636
    "Прикрыв за собой дверь, я спустился по ступенькам."
    # DOCX 3.0: абзац 12637
    "Завтра около четырёх."
    # DOCX 3.0: абзац 12638
    "Без списков, без схем и без необходимости выдумывать повод."
    # DOCX 3.0: абзац 12639
    "Просто чай."
    # DOCX 3.0: абзац 12640
    "Удивительно, как часто достаточно просто взять и спросить."
    # DOCX 3.0: абзац 12641
    "Я улыбнулся и пошёл по аллее в сторону эстрады."
    jump ns_ed_3_03008
    jump ns_ed_3_02446
