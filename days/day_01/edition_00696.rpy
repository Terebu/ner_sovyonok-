# -*- coding: utf-8 -*-
label ns_ed_1_00696:
    pass
    $ save_name = "Сцена 1. Знакомство с 9S"
    $ ns_d1_scene_name = "Сцена 1. Знакомство с 9S"
    $ ns_v611_scene = "Сцена 1. Знакомство с 9S"
    # Музыкальный акцент: Тёплое знакомство с соседом вместо наследуемой темы встречи у ворот.
    play music "mods/Nier sovyonok/audio/ost/green_tea.ogg" loop fadeout 1.5 fadein 2.0 volume (ns_v611_music_gains["green_tea"])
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
    $ ns_background('ext_house_of_un_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_camp_center_day')
    show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    # DOCX 3.0: абзац 1195
    "Замок щёлкнул, дверь открылась, и на пороге появился невысокий парень в пионерской форме: короткие белые волосы, голубые глаза, довольно миловидное лицо."
    # DOCX 3.0: абзац 1196
    "Если бы не шорты вместо юбки, я бы с ходу принял его за девчонку."
    # DOCX 3.0: абзац 1197
    "У них тут что, все белобрысые — от командующей до последнего техника?"
    # DOCX служебная ремарка, абзац 1198: Звук: щелчок замка, скрип открывающейся двери
    # DOCX служебная ремарка, абзац 1199: Новый спрайт (нет в оригинальном БЛ): 9S — невысокий парень с короткими белыми волосами, голубыми глазами и живым открытым лицом; одет в стандартную пионерскую форму «Совёнка» (белая рубашка, красный галстук, тёмные шорты), без повязки на глазах; широко улыбается
    # DOCX 3.0: абзац 1200
    "Он глянул на меня, потом на сумку у ног и широко улыбнулся."
    # DOCX 3.0: абзац 1201
    ns_nines "Привет!"
    # DOCX 3.0: абзац 1201
    ns_nines "Ты, наверное, новенький?"
    # DOCX 3.0: абзац 1202
    ns_semyon "Да."
    # DOCX 3.0: абзац 1202
    ns_semyon "Командующая сказала, что я теперь здесь живу."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_surprised',):
        show ns_ed_nines pioneer_idle_surprised as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1203
    "Он удивлённо поднял брови и оглянулся в комнату — проверил, не завалил ли случайно свободную половину своими вещами."
    # DOCX 3.0: абзац 1204
    ns_nines "О!"
    # DOCX 3.0: абзац 1204
    ns_nines "Так мне всё-таки решили кого-то подселить?"
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1204
    ns_nines "Ну тогда заходи, чего на пороге стоять!"
    # DOCX 3.0: абзац 1205
    "Он отошёл от двери, пропуская меня."
    hide ns_ed_frame
    $ ns_background('int_ns_d3_bg05_cabin_day', transition=Dissolve(.75))
    window auto
    $ ns_play_ambience('ambience_int_cabin_day')
    # DOCX служебная ремарка, абзац 1206: Переход: dissolve
    # DOCX служебная ремарка, абзац 1207: Новая сцена / фон (нет в оригинальном БЛ): интерьер пионерского домика Семёна и 9S, солнечное утро — светлая вагонка на стенах, две заправленные кровати у противоположных стен, пара тумбочек, узкий шкаф у входа; под окном широкий письменный стол, заваленный отвёртками, мотками проводов, винтиками в крышке от спичечного коробка и разобранным советским радиоприёмником со снятой задней крышкой; на тумбочке соседа стопка исписанных тетрадей, изолента и настольная лампа
    # DOCX служебная ремарка, абзац 1208: Спрайт: 9S в комнате (дружелюбный, открытый)
    # DOCX 3.0: абзац 1209
    "Внутри оказалось вполне уютно: две заправленные кровати у противоположных стен, широкий письменный стол под окном, пара тумбочек и узкий шкаф у входа — обычный лагерный набор."
    # DOCX 3.0: абзац 1210
    "Вагонка уже прогрелась, внутри пахло сухим деревом."
    # DOCX 3.0: абзац 1211
    "На половине соседа был свой порядок: стопка исписанных тетрадей на тумбочке, моток изоленты и настольная лампа, повёрнутая к окну."
    play sound "sound/sfx/close_door_campus_1.ogg" noloop volume .25
    # DOCX 3.0: абзац 1212
    "Парень закрыл дверь и протянул руку."
    # LIT3: physical entrance/return at source paragraph 1213
    if (not renpy.showing('ns_d1_nines')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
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
    # DOCX 3.0: абзац 1213
    ns_nines "Кстати, я 9S."
    show expression 'ns_ed_nines pioneer_idle_neutral' as ns_d1_nines at ns_middle(0.5)
    $ renpy.with_statement(Dissolve(.55), always=True)
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1213
    ns_nines "Будем знакомы!"
    # DOCX 3.0: абзац 1214
    "Я пожал руку."
    # DOCX 3.0: абзац 1215
    ns_semyon "Семён Персунов."
    # DOCX 3.0: абзац 1215
    ns_semyon "Взаимно."
    # DOCX 3.0: абзац 1216
    "В отличие от 2B, этот парень явно был рад компании: никаких докладов, никаких рубленых фраз — нормальный, живой, общительный."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1217
    ns_nines "А ты откуда приехал?"
    # DOCX 3.0: абзац 1218
    ns_semyon "Из города."
    # DOCX 3.0: абзац 1219
    "Он подождал немного и, не услышав подробностей, уточнил с явным интересом:"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1220
    ns_nines "Из какого?"
    # DOCX 3.0: абзац 1221
    "Вот ведь любопытный."
    # DOCX 3.0: абзац 1222
    ns_semyon "Да из самого обычного."
    # DOCX 3.0: абзац 1222
    ns_semyon "Ничего интересного."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1223
    ns_nines "Понятно."
    # DOCX 3.0: абзац 1223
    ns_nines "А долго добирался?"
    # DOCX 3.0: абзац 1224
    ns_semyon "Всю ночь в автобусе проспал."
    # DOCX 3.0: абзац 1225
    "Он спохватился, увидев, что я всё ещё стою посреди комнаты с сумкой."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1226
    ns_nines "Ой, точно!"
    # DOCX 3.0: абзац 1226
    ns_nines "Ты же с дороги, а я тут сразу с расспросами полез."
    # DOCX 3.0: абзац 1226
    ns_nines "Давай сначала разместишься, а потом спокойно поговорим."
    # DOCX 3.0: абзац 1227
    "Он подошёл к свободной кровати у стены и показал на неё."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1228
    ns_nines "Эта твоя."
    # DOCX 3.0: абзац 1228
    ns_nines "Тумбочка рядом тоже пустая, я туда ничего не складывал — специально оставил на всякий случай."
    # DOCX 3.0: абзац 1229
    "Я бросил сумку на матрас и сел рядом."
    play sound "sound/sfx/bed_squeak1.ogg" noloop volume 0.70000000
    # DOCX 3.0: абзац 1230
    "Кровать скрипнула."
    # DOCX 3.0: абзац 1231
    "Расстегнул молнию и заглянул внутрь: сменная одежда, полотенце, всякая мелочь — ровно то же самое, что я собирал ещё вчера вечером."
    # DOCX 3.0: абзац 1232
    "Надо же."
    # DOCX 3.0: абзац 1232
    "Даже содержимое сумки не поменялось."
    # DOCX 3.0: абзац 1233
    "Я вытащил полотенце, кинул на покрывало, открыл тумбочку и начал перекладывать туда рубашки."
    # DOCX 3.0: абзац 1234
    "9S тем временем вернулся к письменному столу — и только тут я нормально разглядел, что там творится."
    # DOCX 3.0: абзац 1235
    "Весь стол был завален отвёртками, мотками проводов, винтиками в крышке от спичечного коробка и разобранным радиоприёмником со снятой задней крышкой."
    # DOCX 3.0: абзац 1236
    "Похоже, Белая не шутила насчёт технического клуба."
    # DOCX служебная ремарка, абзац 1237: Звук: звон упавшей на деревянный пол отвёртки
    # DOCX 3.0: абзац 1238
    "За спиной звякнул металл."
    # DOCX 3.0: абзац 1239
    "Я обернулся: 9S как раз поднимал с пола упавшую отвёртку."
    # DOCX 3.0: абзац 1240
    ns_semyon "Ремонтируешь?"
    # DOCX 3.0: абзац 1241
    "Он глянул на приёмник и с досадой покрутил ручку настройки."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1242
    ns_nines "Пытаюсь."
    # DOCX 3.0: абзац 1242
    ns_nines "Вчера забрал его из клуба."
    # DOCX 3.0: абзац 1242
    ns_nines "Он работает, но периодически пропадает звук."
    # DOCX 3.0: абзац 1243
    ns_semyon "Совсем?"
    # DOCX 3.0: абзац 1244
    ns_nines "Не совсем."
    # DOCX 3.0: абзац 1244
    ns_nines "В этом-то и проблема."
    # DOCX 3.0: абзац 1245
    "Он щёлкнул выключателем."
    play sound "sound/sfx/radio_tune.ogg" noloop volume 0.45000000
    # DOCX 3.0: абзац 1246
    "Из динамика пошла негромкая музыка с лёгким шипением."
    # DOCX 3.0: абзац 1247
    "Звук шёл нормально — пока 9S не повернул регулятор громкости."
    play sound "sound/sfx/radio_squelch_1.ogg" noloop volume 0.06015511
    # DOCX 3.0: абзац 1248
    "Музыка сразу оборвалась, остался только тихий треск."
    $ ns_reveal_name('nines')
    # DOCX служебная ремарка, абзац 1249: Звук: щелчок тумблера, тихая музыка из радиоприёмника с лёгким шипением, затем резкий обрыв и сухой треск
    # DOCX 3.0: абзац 1250
    ns_nines "Вот, видишь?"
    # DOCX 3.0: абзац 1251
    "Он вернул регулятор обратно — музыка снова заиграла."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1252
    ns_nines "Самое обидное, что вчера он почти час работал идеально."
    # DOCX 3.0: абзац 1252
    ns_nines "А потом опять началось — я уже полночи на него убил, пока искал, где обрыв."
    # DOCX 3.0: абзац 1253
    ns_nines "Терпеть не могу, когда вещь вроде простая, а ведёт себя так, будто издевается."
    # DOCX 3.0: абзац 1254
    "Я отложил полотенце и посмотрел на разобранную плату."
    # DOCX 3.0: абзац 1255
    "Похоже, сосед не просто шарит в технике, а ещё и из тех, кто спать не ляжет, пока не разберётся, почему какая-нибудь железка барахлит."
    # DOCX 3.0: абзац 1256
    "Причём видно было, что его это не бесит, а реально заводит — как хорошая задачка."
    # DOCX 3.0: абзац 1257
    "Не знаю, как мы сживёмся за эту неделю, но первое впечатление вполне нормальное — во всяком случае, с ним явно проще, чем с 2B, у которой каждое слово приходится вытягивать клещами."
    # DOCX 3.0: абзац 1258
    "Главное, чтобы он не решил посреди ночи тестировать на этом столе какой-нибудь трансформатор."
label ns_ed_1_00752:
    pass
    menu:
        "Поинтересоваться ремонтом радиоприёмника":
            jump ns_ed_1_00755
        "Продолжить разбирать вещи":
            jump ns_ed_1_00790
label ns_ed_1_00755:
    pass
    $ ns_edition_flags['day1_radio_help'] = 0
    # DOCX служебная ремарка, абзац 1259: CHOICE
    # DOCX служебная ремарка, абзац 1260: OPTION «Поинтересоваться ремонтом радиоприёмника»
    # DOCX служебная ремарка, абзац 1261: OPTION «Продолжить разбирать вещи»
    # DOCX служебная ремарка, абзац 1262: END
    # DOCX служебная ремарка, абзац 1263: Вариант 1. Поинтересоваться ремонтом
    # DOCX 3.0: абзац 1264
    "Я оставил сумку и подошёл к столу."
    # DOCX 3.0: абзац 1265
    "9S сразу поднял голову."
    # DOCX 3.0: абзац 1266
    ns_semyon "А сам регулятор громкости проверял?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1267
    ns_nines "Сопротивление меняется плавно, по прибору всё чисто."
    # DOCX 3.0: абзац 1267
    ns_nines "Правда, контакты под нагрузкой я ещё не прозванивал."
    # Музыкальный акцент: Приёмник выключен, начинается сосредоточенный разговор о поломке.
    stop music fadeout 2.0
    # DOCX 3.0: абзац 1268
    "Он выключил приёмник и развернул его платой ко мне."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1269
    ns_nines "Ты тоже разбираешься в электронике?"
    # DOCX 3.0: абзац 1270
    ns_semyon "Немного."
    # DOCX 3.0: абзац 1270
    ns_semyon "Просто у меня дома колонки примерно так же себя вели."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1271
    ns_nines "И в чём оказалась проблема?"
    # DOCX 3.0: абзац 1272
    ns_semyon "Контакт отходил."
    # DOCX 3.0: абзац 1272
    ns_semyon "Пришлось перепаять."
    # DOCX 3.0: абзац 1273
    "9S оживился и взял отвёртку."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1274
    ns_nines "Хм."
    # DOCX 3.0: абзац 1274
    ns_nines "Это легко проверить."
    # DOCX 3.0: абзац 1275
    "Он открутил крепления и осторожно приподнял плату."
    # DOCX 3.0: абзац 1276
    "Я наклонился над столом, стараясь не загораживать свет: на зелёной плате тянулись дорожки, мелкие детали и точки припоя."
    # DOCX 3.0: абзац 1277
    "9S пару раз повернул плату к окну, вглядываясь в участок у регулятора, и вдруг замер."
    $ ns_reveal_name('nines')
    # Нет подходящей CG: [Новая сцена / вставка (нет в оригинальном БЛ): крупный план зелёной печатной платы советского радиоприёмника на деревянном столе в утреннем свете из окна; кончик отвёртки в руке 9S указывает на тонкую тёмную трещину в припое вокруг ножки регулятора громкости]
    show expression Solid("#000000") as ns_ed_frame zorder 100
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 1278: Новая сцена / вставка (нет в оригинальном БЛ): крупный план зелёной печатной платы советского радиоприёмника на деревянном столе в утреннем свете из окна; кончик отвёртки в руке 9S указывает на тонкую тёмную трещину в припое вокруг ножки регулятора громкости
    # DOCX 3.0: абзац 1279
    ns_nines "Ага… Посмотри сюда."
    # DOCX 3.0: абзац 1280
    "Кончиком отвёртки он ткнул в один из выводов."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1281
    ns_nines "Видишь трещину вокруг ножки?"
    # DOCX 3.0: абзац 1282
    "Я присмотрелся: по самому краю припоя реально шла тонкая тёмная полоска, с обычного угла её вообще не заметишь."
    # DOCX 3.0: абзац 1283
    ns_semyon "Похоже, нашли."
    hide ns_ed_frame
    $ renpy.with_statement(Dissolve(.65), always=True)
    # DOCX служебная ремарка, абзац 1284: Фон: интерьер пионерского домика Семёна и 9S, утро
    # DOCX служебная ремарка, абзац 1285: Спрайт: 9S — довольный, оживлённый
    # DOCX 3.0: абзац 1286
    "9S отложил отвёртку и выпрямился с такой довольной рожей, будто только что взломал сейф."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1287
    ns_nines "Отлично!"
    # DOCX 3.0: абзац 1287
    ns_nines "А я вчера весь вечер схему по цепочке гонял!"
    # DOCX 3.0: абзац 1287
    ns_nines "Получается, проблема вообще не в самом регуляторе."
    # DOCX 3.0: абзац 1288
    ns_semyon "Скорее всего, когда ручку крутишь, ножка сдвигается, и контакт рвётся."
    # DOCX 3.0: абзац 1288
    ns_semyon "Поэтому звук и пропадает."
    # DOCX 3.0: абзац 1289
    ns_nines "Да, точно."
    # DOCX 3.0: абзац 1289
    ns_nines "Странно, что я сразу мимо прошёл."
    # DOCX 3.0: абзац 1290
    ns_semyon "Бывает."
    # DOCX 3.0: абзац 1290
    ns_semyon "Когда слишком долго пялишься в одно место, перестаёшь видеть очевидное."
    # DOCX 3.0: абзац 1291
    ns_nines "Это точно."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1291
    ns_nines "Паяльник остался в клубе — после завтрака отнесу туда приёмник и перепаяю контакт."
    # DOCX 3.0: абзац 1292
    ns_semyon "Значит, пока ремонт откладывается?"
    # DOCX 3.0: абзац 1293
    ns_nines "Только до завтрака."
    # DOCX 3.0: абзац 1294
    "Сказал он это так уверенно, что приёмник уже можно было считать рабочим."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1295
    ns_nines "Слушай, а ты не хочешь как-нибудь зайти ко мне в клуб?"
    # DOCX 3.0: абзац 1295
    ns_nines "У нас там много интересного."
    # DOCX 3.0: абзац 1296
    "Я глянул на провода, инструменты и разобранный корпус."
    # DOCX 3.0: абзац 1297
    "Почему бы и нет — заодно посмотрю, что у них там за железо стоит."
    # DOCX 3.0: абзац 1298
    ns_semyon "Можно будет заглянуть."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1299
    ns_nines "Здорово!"
    # DOCX 3.0: абзац 1299
    ns_nines "Покажу тебе, над чем сейчас работаю."
    # DOCX 3.0: абзац 1300
    "Голос у него сразу стал ещё бодрее — похоже, поговорить о технике на одном языке ему здесь особо не с кем, а держать всё это в себе ему явно тяжело."
    # DOCX 3.0: абзац 1301
    "Пока он укладывал плату обратно в корпус и собирал отвёртки, я вернулся к своей кровати."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1302
    ns_nines "Спасибо, Семён."
    # DOCX 3.0: абзац 1302
    ns_nines "Сам бы ещё неизвестно сколько с ним возился."
    # DOCX 3.0: абзац 1303
    ns_semyon "Да не за что."
    # DOCX 3.0: абзац 1303
    ns_semyon "Ты бы и сам нашёл."
    # DOCX 3.0: абзац 1304
    ns_nines "Нашёл бы, наверное."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1304
    ns_nines "Но вдвоём получилось гораздо быстрее."
    # DOCX 3.0: абзац 1305
    "Я снова взялся за вещи, докладывая оставшиеся футболки в тумбочку."
    # DOCX 3.0: абзац 1306
    "Что ж, сосед попался нормальный — без закидонов, без армейского тона и с нормальным чувством юмора."
    # DOCX 3.0: абзац 1307
    "Похоже, с ним хотя бы можно нормально разговаривать, не взвешивая каждое слово."
    jump ns_ed_1_00814
label ns_ed_1_00790:
    pass
    $ ns_edition_flags['day1_radio_help'] = 1
    # DOCX служебная ремарка, абзац 1308: Вариант 2. Продолжить разбирать вещи
    # DOCX 3.0: абзац 1309
    ns_semyon "Понятно."
    # DOCX 3.0: абзац 1309
    ns_semyon "Ну, не буду отвлекать тебя от работы."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1310
    ns_nines "Да ничего страшного."
    # DOCX 3.0: абзац 1310
    ns_nines "Я всё равно скоро заканчиваю."
    # DOCX служебная ремарка, абзац 1311: Звук: щелчок выключателя, короткий обрывок музыки, хрип и тишина
    # DOCX 3.0: абзац 1312
    "Я вернулся к сумке, достал оставшуюся одежду, сложил и убрал в тумбочку, а полотенце оставил на кровати."
    # DOCX 3.0: абзац 1313
    "За спиной щёлкнул выключатель: радиоприёмник коротко заиграл, хрипнул и снова заткнулся."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1314
    ns_nines "Ладно."
    # DOCX 3.0: абзац 1314
    ns_nines "В клубе разберусь."
    # DOCX 3.0: абзац 1315
    "Послышался стук убираемых инструментов."
    # DOCX 3.0: абзац 1316
    "Когда я сунул в тумбочку последнюю рубашку и обернулся, 9S уже закрывал крышку приёмника и складывал отвёртки в картонную коробку."
    # DOCX 3.0: абзац 1317
    ns_semyon "Не получилось?"
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1318
    ns_nines "Пока нет."
    # DOCX 3.0: абзац 1318
    ns_nines "Здесь неудобно работать, да и не все инструменты под рукой."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1319
    ns_nines "Вообще я обычно в техническом клубе ковыряюсь — просто вчера приспичило закончить до утра, никак не отпускало."
    # DOCX 3.0: абзац 1320
    ns_semyon "А часто ты сюда всякую технику таскаешь?"
    # DOCX 3.0: абзац 1321
    "9S посмотрел на стол, потом на меня."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1322
    ns_nines "Иногда."
    # DOCX 3.0: абзац 1322
    ns_nines "А что, мешает?"
    # DOCX 3.0: абзац 1323
    "Я пожал плечами."
    # DOCX 3.0: абзац 1324
    ns_semyon "Нет."
    # DOCX 3.0: абзац 1324
    ns_semyon "Просто не хотелось бы однажды проснуться рядом с работающим двигателем."
    if renpy.showing('ns_d1_nines') and not renpy.showing('ns_ed_frame') and not ns_v33_cg and renpy.get_attributes('ns_d1_nines') != ('pioneer_idle_gentle_smile',):
        show ns_ed_nines pioneer_idle_gentle_smile as ns_d1_nines at renpy.get_at_list('ns_d1_nines')[0]
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 1325
    "9S на миг замер, переваривая шутку, а потом рассмеялся."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1326
    ns_nines "Не переживай."
    # DOCX 3.0: абзац 1326
    ns_nines "Двигатели я оставляю в клубе."
    $ ns_reveal_name('nines')
    # DOCX 3.0: абзац 1326
    ns_nines "А если затею что-нибудь шумное — предупрежу заранее."
    # DOCX 3.0: абзац 1326
    ns_nines "Всё-таки теперь мы здесь вдвоём."
    # DOCX 3.0: абзац 1327
    ns_semyon "Договорились."
    # DOCX 3.0: абзац 1328
    "Он сдвинул коробку с инструментами и приёмник к краю стола, освобождая мне половину места, чтобы было куда положить свои вещи."
    # DOCX 3.0: абзац 1329
    "Я застегнул пустую сумку и задвинул её под кровать, чтобы не путалась под ногами."
    # DOCX 3.0: абзац 1330
    "В комнате сразу стало свободнее и как-то обжитее."
    # DOCX 3.0: абзац 1331
    "Я оглядел свою половину: пустая тумбочка уже заполнена, кровать заправлена, сумка убрана с глаз долой."
    # DOCX 3.0: абзац 1332
    "На столе у соседа порядок тоже вернулся — инструменты в коробке, радиоприёмник сдвинут к краю, провода скручены и не свисают на пол."
    # DOCX 3.0: абзац 1333
    "Никаких плакатов, никаких списков дежурств на стене, никакой лишней суеты."
    # DOCX 3.0: абзац 1334
    "Обычный жилой домик на двоих, в котором можно спокойно перевести дух и не дёргаться от каждого скрипа двери."
    # DOCX 3.0: абзац 1335
    "Для первого утра в совершенно незнакомом составе — результат более чем приличный."
    # DOCX 3.0: абзац 1336
    "Осталось только дойти до столовой и посмотреть, кто ещё сегодня будет сидеть за соседними столами."
    # DOCX 3.0: абзац 1337
    "Вроде ничего особенного не случилось: познакомились, поделили полки, перекинулись парой слов про технику."
    # DOCX 3.0: абзац 1338
    "Но после ледяной серьёзности 2B и спокойной строгости Белой разговаривать с этим парнем оказалось неожиданно просто."
    # DOCX 3.0: абзац 1339
    "Никаких докладов, команд, строгих взглядов и обязательных формальностей — просто двое обычных соседей, которым теперь жить неделю в одном домике, делить один стол и вместе ходить в столовую."
    # DOCX 3.0: абзац 1340
    "Уже за одно это можно сказать командующей спасибо."
    # DOCX 3.0: абзац 1341
    "И, надеюсь, без внезапных запусков двигателей посреди ночи и без очередных сюрпризов до того, как я успею хотя бы нормально позавтракать."
    jump ns_ed_1_00814
    jump ns_ed_1_00814
