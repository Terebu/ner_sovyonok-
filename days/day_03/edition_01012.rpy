# -*- coding: utf-8 -*-
label ns_ed_3_01012:
    pass
    $ save_name = "D3-03A-2 — Реванш"
    $ ns_d1_scene_name = "D3-03A-2 — Реванш"
    $ ns_v611_scene = "D3-03A-2"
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
    $ ns_edition_flags['day3_two_b_walk'] = 1
    # DOCX служебная ремарка, абзац 10931: Вариант 2. Реванш
    # DOCX 3.0: абзац 10932
    ns_semyon "Ну что, предлагаю закончить на высокой ноте, пока я остаюсь непобеждённым."
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX служебная ремарка, абзац 10933: Спрайт: 2B — приподнимает бровь
    # DOCX 3.0: абзац 10934
    ns_twob "Боишься проиграть следующую партию?"
    # DOCX 3.0: абзац 10935
    ns_semyon "Предпочитаю беречь безупречную статистику."
    show ns_ed_cg ed3_d3cg_02_2b_cards as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX 3.0: абзац 10936
    "Она усмехнулась и принялась пересчитывать карты."
    # DOCX 3.0: абзац 10937
    "Я подтолкнул к ней пару карт, откатившихся к краю скамейки, чтобы ни одна не провалилась в щель между досками."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 10938
    "Досчитав до конца, она проверила последние две."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10939
    ns_twob "Все на месте."
    # DOCX 3.0: абзац 10940
    ns_semyon "Тогда пойдём вернём?"
    # DOCX 3.0: абзац 10940
    ns_semyon "А то A2 решит, что мы её имущество присвоили."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10941
    ns_twob "Пойдём."
    # DOCX 3.0: абзац 10942
    "Она убрала колоду в карман, и мы поднялись со скамейки."
    # DOCX служебная ремарка, абзац 10943: Переход: площадь -> спортивная площадка — ext_playground_day
    # DOCX 3.0: абзац 10944
    "До спортивной площадки дошли по основной аллее."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    hide ns_ed_frame
    $ ns_background('ext_path_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 3.0: абзац 10945
    "A2 обнаружилась возле ограды — она сидела на скамейке и туго перевязывала шнурок на кеде."
    # DOCX 3.0: абзац 10946
    "Заметив нас, девушка затянула узел и выпрямилась."
    # DOCX служебная ремарка, абзац 10947: Спрайт: A2 — привычная насмешливая уверенность
    # LIT3: physical entrance/return at source paragraph 10948
    if (not renpy.showing('ns_d1_a2')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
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
    # DOCX 3.0: абзац 10948
    ns_a2 "О."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10948
    ns_a2 "Уже наигралась?"
    # DOCX 3.0: абзац 10949
    "2B достала колоду и протянула ей."
    show expression 'ns_ed_a2 pioneer_idle_neutral' as ns_d1_a2 at ns_middle(0.28)
    show expression 'ns_ed_twob pioneer_idle_neutral' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10950
    ns_twob "Да."
    # DOCX 3.0: абзац 10950
    ns_twob "Держи."
    play sound "mods/Nier sovyonok/audio/stock/cards.ogg" noloop volume 0.60000000
    # DOCX 3.0: абзац 10951
    "A2 приняла карты, первым делом осмотрела края и быстро пролистнула колоду большим пальцем."
    # DOCX 3.0: абзац 10952
    ns_a2 "Все целы?"
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10952
    ns_a2 "Ничего не потеряла?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10953
    ns_twob "Все на месте."
    # DOCX 3.0: абзац 10953
    ns_twob "Я пересчитала."
    # DOCX 3.0: абзац 10954
    "A2 сунула колоду в карман и перевела взгляд на меня."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10955
    ns_a2 "А ты чего за ней хвостом ходишь?"
    # DOCX 3.0: абзац 10956
    "Я демонстративно расправил плечи."
    # DOCX 3.0: абзац 10957
    ns_semyon "Я сегодня выступал в роли достойного соперника."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10958
    ns_a2 "И кто кого?"
    # DOCX 3.0: абзац 10959
    ns_semyon "Я выиграл."
    # DOCX 3.0: абзац 10960
    "Девушка мгновенно перевела взгляд на 2B."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10961
    ns_a2 "Серьёзно?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10962
    ns_twob "Да."
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_a2') != ('pioneer_relaxed_gentle_smile',):
        show ns_ed_a2 pioneer_relaxed_gentle_smile as ns_d1_a2 at renpy.get_at_list('ns_d1_a2')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    # DOCX служебная ремарка, абзац 10963: Спрайт: A2 — искренне смеётся
    # DOCX 3.0: абзац 10964
    ns_a2 "Ну надо же!"
    # DOCX 3.0: абзац 10965
    ns_semyon "Почему вас обеих настолько поражает факт моей победы?"
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10966
    ns_a2 "Да мне просто интересно, сколько дней ты теперь будешь этим хвастаться."
    # DOCX 3.0: абзац 10967
    "Она снова вытащила колоду и легонько хлопнула ею по ладони."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10968
    ns_a2 "В следующий раз садимся втроём."
    # DOCX 3.0: абзац 10968
    ns_a2 "Посмотрим, какой ты на деле достойный соперник."
    # DOCX 3.0: абзац 10969
    "Я покосился на 2B."
    # DOCX 3.0: абзац 10970
    ns_semyon "Что скажешь?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10971
    ns_twob "Я за."
    # DOCX 3.0: абзац 10971
    ns_twob "Мне всё равно нужен реванш."
    # DOCX 3.0: абзац 10972
    ns_semyon "Кажется, я зря согласился идти возвращать карты."
    if renpy.showing('ns_d1_a2') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_a2') != ('pioneer_relaxed_gentle_smile',):
        show ns_ed_a2 pioneer_relaxed_gentle_smile as ns_d1_a2 at renpy.get_at_list('ns_d1_a2')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 10973
    "A2 расхохоталась и спрятала колоду обратно."
    show expression 'ns_ed_a2 pioneer_idle_gentle_smile' as ns_d1_a2 at ns_middle(0.28)
    $ renpy.with_statement(Dissolve(.35), always=True)
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10974
    ns_a2 "Поздно."
    # DOCX 3.0: абзац 10974
    ns_a2 "Слово не воробей, договорились."
    # DOCX 3.0: абзац 10975
    "В принципе, ничего страшного."
    # DOCX 3.0: абзац 10976
    "Вот только если 2B хотя бы держала все эмоции при себе, то A2, судя по её хищной ухмылке, получит просто безграничное удовольствие от одного вида моего проигрыша."
    # DOCX 3.0: абзац 10977
    "2B глянула на часы."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10978
    ns_twob "Ладно."
    # DOCX 3.0: абзац 10978
    ns_twob "Мне скоро пора к эстраде."
    # DOCX 3.0: абзац 10979
    "A2 поднялась со скамейки."
    $ ns_reveal_name('a2')
    # DOCX 3.0: абзац 10980
    ns_a2 "А я ещё кружок пробегусь."
    # DOCX 3.0: абзац 10980
    ns_a2 "Вечером увидимся."
    # DOCX 3.0: абзац 10981
    ns_semyon "Давай."
    # DOCX 3.0: абзац 10982
    "Она развернулась и ушла на спортивную площадку, оставив нас вдвоём у ограды."
    # DOCX служебная ремарка, абзац 10983: Спрайт: A2 уходит
    # DOCX 3.0: абзац 10984
    "2B повернулась ко мне."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10985
    ns_twob "Спасибо за партию."
    # DOCX 3.0: абзац 10986
    ns_semyon "И тебе."
    # DOCX 3.0: абзац 10986
    ns_semyon "В следующий раз попробую смотреть в свои карты, а не гипнотизировать твоё лицо."
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10987
    ns_twob "Разумная стратегия."
    # DOCX 3.0: абзац 10988
    "Она улыбнулась и пошла к основной аллее."
    show expression 'ns_ed_twob pioneer_idle_soft_smile' as ns_d1_twob at ns_middle(0.72)
    $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 10989
    "Я зашагал рядом."
    # DOCX 3.0: абзац 10990
    ns_semyon "Ты сейчас прямо к эстраде?"
    $ ns_reveal_name('twob')
    # DOCX 3.0: абзац 10991
    ns_twob "Да."
    # DOCX 3.0: абзац 10991
    ns_twob "Хочу проверить, закончил ли 9S с оборудованием."
    # DOCX 3.0: абзац 10992
    ns_semyon "Тогда нам по пути."
    # DOCX 3.0: абзац 10992
    ns_semyon "Вечером всё равно там собираться."
    # DOCX служебная ремарка, абзац 10993: Переход: спортивная площадка -> аллея к площади — ext_path_day
    # DOCX 3.0: абзац 10994
    "Мы свернули на дорожку к площади."
    # DOCX 3.0: абзац 10995
    "Интересно, каково это — отбиваться в дурака сразу против них двоих?"
    # DOCX 3.0: абзац 10996
    "Следующая партия явно обещала быть намного веселее сегодняшней."
    # DOCX 3.0: абзац 10997
    "Правда, не факт, что весело будет именно мне."
    # DOCX служебная ремарка, абзац 10998: Пауза
    # DOCX 3.0: абзац 10999
    "До вечерних чтений ещё оставался запас времени."
    # DOCX 3.0: абзац 11000
    "Можно было спокойно дойти до эстрады и глянуть, как идут последние приготовления."
    # DOCX 3.0: абзац 11001
    "Впрочем, после сегодняшней победы даже перспектива снова увидеть пару десятков деревянных стульев уже не портила настроение."
    jump ns_ed_3_03008
    jump ns_ed_3_01075
