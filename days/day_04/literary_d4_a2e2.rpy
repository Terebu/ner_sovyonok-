# -*- coding: utf-8 -*-
label ns_lit_d4_a2e2:
    $ save_name = "D4-A2E2 · Слишком близко для часового"
    $ ns_v611_scene = "D4-A2E2"
    $ ns_d1_scene_name = "Слишком близко для часового"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    if (('distance' if ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) == 0 else ('romance' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendship'))) == "distance":
        # DOCX 3.0: абзац 22634
        "A2 вытянула ноги и откинулась спиной на скамейку, оставаясь на своём краю."
        if ns_edition_flags.get('v6_closeness', 0) >= 1:
            # DOCX 3.0: абзац 22636
            ns_a2 "Слушай, Семён."
            # DOCX 3.0: абзац 22637
            "Я повернул голову."
            # DOCX 3.0: абзац 22638
            ns_a2 "Спасибо, что днём не полез ко мне со своим сочувствием."
            # DOCX 3.0: абзац 22639
            ns_semyon "А ты его ждала?"
            # DOCX 3.0: абзац 22640
            ns_a2 "Скорее опасалась."
            # DOCX 3.0: абзац 22640
            ns_a2 "Терпеть не могу, когда со мной начинают обращаться как с кем-то, кого срочно надо утешать."
            # DOCX 3.0: абзац 22641
            "Она смахнула с доски сухую веточку."
            # DOCX 3.0: абзац 22642
            ns_a2 "А ты просто сел играть."
            # DOCX 3.0: абзац 22643
            ns_semyon "Правда, итог вышел немного хуже, чем я рассчитывал."
            # DOCX 3.0: абзац 22644
            ns_a2 "Это уже твои проблемы."
            # DOCX 3.0: абзац 22645
            "Я рассмеялся."
            # DOCX 3.0: абзац 22646
            "Она так и осталась на своём краю скамейки, но теперь хотя бы перестала без конца коситься на дорожку."
        else:
            # DOCX 3.0: абзац 22648
            "A2 посмотрела на темнеющие сосны."
            # DOCX 3.0: абзац 22649
            ns_a2 "Только давай без глупостей."
            # DOCX 3.0: абзац 22649
            ns_a2 "Не люблю, когда вечер и темнота становятся поводом лезть к человеку ближе, чем он пускает."
            # DOCX 3.0: абзац 22650
            "Я убрал правую ладонь с середины доски и положил её на колено."
            # DOCX 3.0: абзац 22651
            ns_semyon "Понял."
            # DOCX 3.0: абзац 22651
            ns_semyon "Если прозвучало так, будто я на что-то рассчитываю — извини."
            # DOCX 3.0: абзац 22652
            ns_a2 "Вот и хорошо."
            # DOCX 3.0: абзац 22653
            ns_semyon "Можем просто посидеть."
            # DOCX 3.0: абзац 22654
            "Она коротко кивнула и снова отвернулась к деревьям."
            # DOCX 3.0: абзац 22655
            "Я остался на своём краю скамейки."
        # DOCX 3.0: абзац 22657
        "Через пару минут A2 наклонилась и сорвала тонкую травинку, пробившуюся между корнями."
        # DOCX 3.0: абзац 22658
        ns_a2 "Завтра после общих дел схожу в старый яблоневый сад."
        # DOCX 3.0: абзац 22659
        ns_semyon "Опять яблоки?"
        # DOCX 3.0: абзац 22660
        ns_a2 "Ага."
        # DOCX 3.0: абзац 22660
        ns_a2 "Можешь тоже заглянуть, если будет время."
        # DOCX 3.0: абзац 22661
        ns_semyon "Приду."
        # DOCX 3.0: абзац 22662
        ns_a2 "Только выбирай яблоки сам."
        # DOCX 3.0: абзац 22662
        ns_a2 "Не собираюсь потом слушать жалобы, что кислые подсунула."
        # DOCX 3.0: абзац 22663
        ns_semyon "Справедливо."
        # DOCX 3.0: абзац 22664
        "Она отбросила травинку под скамейку."
        # DOCX 3.0: абзац 22665
        "Мы ещё немного посидели рядом, каждый на своём месте."
    else:
        if (('personal' if ((ns_edition_route == 0 and ns_edition_flags.get('day3_two_b_walk', -1) == 0) or (ns_edition_route == 1 and ns_edition_flags.get('day3_nines_reading', -1) == 0) or (ns_edition_route == 2 and ns_edition_flags.get('day3_a2_response', -1) in (1, 2)) or (ns_edition_route == 3 and ns_edition_flags.get('day3_sixo_rest', -1) == 0) or (ns_edition_route == 4 and ns_edition_flags.get('day3_twentyone_excerpt', -1) == 0) or (ns_edition_route == 5 and ns_edition_flags.get('day3_white_tea', -1) == 0) or (ns_edition_route == 6 and ns_edition_flags.get('day3_devola_listen', -1) == 0) or (ns_edition_route == 7 and ns_edition_flags.get('day3_popola_team', -1) == 0)) else 'friendly')) == "personal":
            # DOCX 3.0: абзац 22668
            "На белых волосах A2 возле самого плеча я заметил длинную сосновую иголку."
            # DOCX 3.0: абзац 22669
            "Я повернулся к ней."
            if ns_edition_flags.get('v6_closeness', 0) >= 1:
                # DOCX 3.0: абзац 22671
                ns_semyon "Погоди, у тебя тут кое-что зацепилось."
                # DOCX 3.0: абзац 22672
                "Я поднял правую руку, но остановился, не касаясь волос."
                # DOCX 3.0: абзац 22673
                "A2 покосилась на мою ладонь."
                # DOCX 3.0: абзац 22674
                ns_a2 "Что там?"
                # DOCX 3.0: абзац 22675
                ns_semyon "Иголка."
                # DOCX 3.0: абзац 22676
                "Она немного наклонила голову в мою сторону."
                # DOCX 3.0: абзац 22677
                ns_a2 "Убери."
                # DOCX 3.0: абзац 22678
                "Я осторожно снял сосновую иголку и показал ей."
                # DOCX 3.0: абзац 22679
                ns_semyon "Вот."
                # DOCX 3.0: абзац 22679
                ns_semyon "Скромный подарок от местной растительности."
                # DOCX 3.0: абзац 22680
                "A2 усмехнулась."
                # DOCX 3.0: абзац 22681
                "Я бросил иголку под скамейку и уже собирался вернуться на свой край, когда она сама придвинулась ближе."
                # DOCX 22682: SFX доска тихонько скрипнула под A2
                # DOCX 3.0: абзац 22683
                ns_a2 "Ты правда никуда не торопишься?"
                # DOCX 3.0: абзац 22684
                ns_semyon "Нет."
                # DOCX 3.0: абзац 22685
                "Она посмотрела мне прямо в глаза."
                # DOCX 3.0: абзац 22686
                ns_a2 "И тебе правда хочется остаться со мной?"
                # DOCX 3.0: абзац 22687
                ns_semyon "Да."
                # DOCX 3.0: абзац 22687
                ns_semyon "Именно с тобой."
                # DOCX 3.0: абзац 22688
                "A2 задержала взгляд на моём лице, потом наклонилась ближе."
                # DOCX 3.0: абзац 22689
                ns_a2 "Тогда не отодвигайся."
                # DOCX 3.0: абзац 22690
                "Я улыбнулся."
                # DOCX 3.0: абзац 22691
                ns_semyon "Не собираюсь."
                # DOCX 3.0: абзац 22692
                "Она подвинулась ещё ближе."
                # DOCX 3.0: абзац 22692
                "Я подался навстречу, оставив забинтованное левое предплечье на колене."
                # DOCX 22693: HIDE A2
                hide ns_d1_a2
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
                # DOCX 22693: CG cg_v6_a2_bench_trust
                show expression Solid("#000000") as ns_ed_frame zorder 100
                $ renpy.with_statement(Dissolve(.65), always=True)
                # DOCX 22693: Новый CG (нет в оригинальном БЛ): старая деревянная скамейка у лесной опушки в вечерних сумерках; Семён и A2 в пионерской форме без повязки целуются на краю скамьи
                # DOCX 22693: SET v6_closeness = v6_closeness + 1
                $ ns_edition_flags['v6_closeness'] = ns_edition_flags.get('v6_closeness', 0) + 1
                # DOCX 3.0: абзац 22694
                "Мы поцеловались."
                # DOCX 3.0: абзац 22694
                "Её длинные волосы на мгновение коснулись моей щеки."
                # DOCX 3.0: абзац 22694
                "Когда я осторожно отстранился, она так и осталась сидеть совсем рядом."
                # DOCX 22695: CG OFF
                hide ns_lit_caption
                hide ns_ed_frame
                hide black
                $ renpy.with_statement(Dissolve(.65), always=True)
                # DOCX 22695: BG дорожка возле лесной опушки, вечер
                $ ns_d1_time = "ВЕЧЕР"
                hide ns_lit_caption
                hide ns_ed_frame
                hide black
                show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path2_sunset', 'ext_path2_sunset')) as ns_d1_bg zorder -10
                $ ns_v33_background = 'ext_path2_sunset'
                $ ns_v33_cg = None
                $ ns_room_ambience('ext_path2_sunset')
                $ renpy.with_statement(Dissolve(.75), always=True)
                # DOCX 22695: AMB шелест сосновых крон, стрекот вечерних насекомых
                $ ns_play_ambience('ambience_forest_day')
                # DOCX 22695: SHOW A2
                show ns_ed_a2 pioneer_idle_neutral as ns_d1_a2 at ns_middle(.5)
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
                # DOCX 3.0: абзац 22696
                "A2 глянула на узкий просвет, оставшийся между нами."
                # DOCX 3.0: абзац 22697
                ns_a2 "Слишком близко для часового."
                # DOCX 3.0: абзац 22698
                ns_semyon "А мы сейчас на посту?"
                # DOCX 3.0: абзац 22699
                "Она тихо рассмеялась."
                # DOCX 3.0: абзац 22700
                ns_a2 "Нет."
                # DOCX 3.0: абзац 22701
                ns_semyon "Тогда, полагаю, нарушений устава нет."
                # DOCX 3.0: абзац 22702
                "Я хотел немного сдвинуться, чтобы удобнее устроить левую руку, но она мягко прижалась плечом к моему правому плечу."
                # DOCX 3.0: абзац 22703
                ns_a2 "Не уходи пока."
                # DOCX 3.0: абзац 22704
                ns_semyon "Хорошо."
                # DOCX 3.0: абзац 22705
                "Я поправил предплечье на колене и остался рядом."
                # DOCX 22706: Пауза
                # DOCX 3.0: абзац 22707
                "A2 перевела взгляд на дорожку, ведущую в сторону лагерного сада."
                # DOCX 3.0: абзац 22708
                ns_a2 "Завтра после общих дел пойдём за яблоками?"
                # DOCX 3.0: абзац 22709
                ns_semyon "В старый сад?"
                # DOCX 3.0: абзац 22710
                ns_a2 "Ага."
                # DOCX 3.0: абзац 22710
                ns_a2 "Заодно проверим, способен ли ты хоть в чём-то меня обойти."
                # DOCX 3.0: абзац 22711
                ns_semyon "Например, в поедании яблок?"
                # DOCX 3.0: абзац 22712
                ns_a2 "Хотя бы."
                # DOCX 3.0: абзац 22713
                "Я рассмеялся."
                # DOCX 3.0: абзац 22714
                "Она тоже улыбнулась и снова прислонилась плечом к моему."
            else:
                # DOCX 3.0: абзац 22716
                "Я приподнял правую руку, собираясь снять иголку с её волос."
                # DOCX 3.0: абзац 22717
                "A2 выставила ладонь между нами."
                # DOCX 3.0: абзац 22718
                ns_a2 "Семён."
                # DOCX 3.0: абзац 22718
                ns_a2 "Не торопи события."
                # DOCX 3.0: абзац 22719
                "Я тут же опустил руку."
                # DOCX 3.0: абзац 22720
                ns_semyon "Извини."
                # DOCX 3.0: абзац 22721
                "Она сама провела пальцами по волосам и нащупала иголку."
                # DOCX 3.0: абзац 22722
                ns_a2 "Вот это ты хотел убрать?"
                # DOCX 3.0: абзац 22723
                ns_semyon "Да."
                # DOCX 3.0: абзац 22723
                ns_semyon "Но стоило сначала спросить."
                # DOCX 3.0: абзац 22724
                "Она бросила иголку на хвою."
                # DOCX 3.0: абзац 22725
                ns_a2 "Стоило."
                # DOCX 3.0: абзац 22726
                "Я вернулся на свой край и положил правую руку на колено."
                # DOCX 3.0: абзац 22727
                "Некоторое время мы молча смотрели на тёмные сосны."
                # DOCX 3.0: абзац 22728
                ns_a2 "Завтра, кстати, собираюсь в старый яблоневый сад."
                # DOCX 3.0: абзац 22728
                ns_a2 "После общих дел."
                # DOCX 3.0: абзац 22729
                ns_semyon "Можно с тобой?"
                # DOCX 3.0: абзац 22730
                ns_a2 "Можно."
                # DOCX 3.0: абзац 22731
                ns_semyon "Тогда договорились."
                # DOCX 3.0: абзац 22732
                "Она коротко кивнула."
                # DOCX 3.0: абзац 22733
                "Я оставил ладонь на колене."
                # DOCX 3.0: абзац 22733
                "Так и просидели, пока между соснами окончательно не стемнело."
        else:
            # DOCX 3.0: абзац 22736
            "A2 поправила волосы, откинув их с плеча."
            # DOCX 3.0: абзац 22737
            ns_a2 "Знаешь, что мне в тебе нравится?"
            # DOCX 3.0: абзац 22738
            ns_semyon "Мои выдающиеся таланты в карточных играх?"
            # DOCX 3.0: абзац 22739
            ns_a2 "Даже не начинай."
            # DOCX 3.0: абзац 22740
            "Я улыбнулся."
            # DOCX 3.0: абзац 22741
            ns_a2 "Ты не пытаешься от меня сбежать."
            # DOCX 3.0: абзац 22741
            ns_a2 "Но и переделывать меня под себя тоже не лезешь."
            if ns_edition_flags.get('v6_closeness', 0) >= 1:
                # DOCX 3.0: абзац 22743
                "Она вытащила из кармана потёртую коробку с картами."
                # DOCX 3.0: абзац 22744
                ns_a2 "Вот сегодня, например."
                # DOCX 3.0: абзац 22744
                ns_a2 "Дважды продул, а всё равно остался сидеть."
                # DOCX 3.0: абзац 22745
                ns_semyon "Между прочим, во второй партии я почти выиграл."
                # DOCX 3.0: абзац 22746
                ns_a2 "Почти не считается."
                # DOCX 3.0: абзац 22747
                ns_semyon "Суровые у тебя правила."
                # DOCX 3.0: абзац 22748
                "Она покрутила картонную коробку в пальцах и сунула обратно в карман."
            else:
                # DOCX 3.0: абзац 22750
                ns_a2 "С тобой хотя бы можно спокойно посидеть."
                # DOCX 3.0: абзац 22751
                ns_semyon "Вполне приличная характеристика."
                # DOCX 3.0: абзац 22752
                "Она усмехнулась."
            # DOCX 3.0: абзац 22754
            "A2 немного подвинулась и легонько толкнула меня плечом."
            # DOCX 3.0: абзац 22755
            ns_a2 "Так что не надейся, будто завтра я вдруг стану мягче и перестану над тобой издеваться."
            # DOCX 3.0: абзац 22756
            ns_semyon "Даже не рассчитывал."
            # DOCX 3.0: абзац 22757
            ns_a2 "Вот и правильно."
            # DOCX 3.0: абзац 22758
            "Я ответил таким же лёгким толчком правого плеча."
            # DOCX 3.0: абзац 22759
            ns_semyon "Только тогда готовься к реваншу."
            # DOCX 3.0: абзац 22760
            ns_a2 "Опять?"
            # DOCX 3.0: абзац 22761
            ns_semyon "Разумеется."
            # DOCX 3.0: абзац 22761
            ns_semyon "Не могу же я оставить за тобой две победы подряд."
            # DOCX 3.0: абзац 22762
            "Она рассмеялась."
            # DOCX 3.0: абзац 22763
            ns_a2 "Ладно."
            # DOCX 3.0: абзац 22763
            ns_a2 "Завтра после общих дел зайдём в старый яблоневый сад."
            # DOCX 3.0: абзац 22763
            ns_a2 "Раздобудем яблок, а потом сыграем."
            # DOCX 3.0: абзац 22764
            ns_semyon "Только в этот раз без попыток читать мои карты по выражению лица."
            # DOCX 3.0: абзац 22765
            ns_a2 "А вот этого не обещаю."
            # DOCX 3.0: абзац 22766
            ns_semyon "Так и знал."
            # DOCX 3.0: абзац 22767
            "Она улыбнулась и вытянула ноги."
            # DOCX 3.0: абзац 22768
            "Мы остались на скамейке, наблюдая, как между соснами постепенно сгущаются летние сумерки."
    # DOCX 22771: Общая ветка
    # DOCX 22772: Пауза
    # DOCX 3.0: абзац 22773
    "От земли потянуло ночным холодом."
    # DOCX 3.0: абзац 22774
    "Я глянул на корни возле ножек скамейки."
    # DOCX 3.0: абзац 22774
    "В сумерках они уже почти слились с рассыпанной по земле хвоей."
    # DOCX 3.0: абзац 22775
    "A2 поднялась первой."
    # DOCX 3.0: абзац 22776
    ns_a2 "Пора."
    # DOCX 3.0: абзац 22776
    ns_a2 "Скоро тут под ногами вообще ничего не разглядишь."
    # DOCX 3.0: абзац 22777
    ns_semyon "Согласен."
    # DOCX 3.0: абзац 22777
    ns_semyon "Новых знакомств с корнями на сегодня мне точно не надо."
    # DOCX 3.0: абзац 22778
    "Я упёрся правой ладонью в доску и встал, стараясь не нагружать левое запястье."
    # DOCX 3.0: абзац 22779
    "A2 дождалась, пока я перешагну через ближайший корень, и пошла к дорожке."
    # DOCX 3.0: абзац 22780
    "Мы вышли на размеченную тропу и направились обратно, не срезая напрямик через деревья."
    # DOCX 22781: BG дорожка между жилыми домиками, вечер
    $ ns_d1_time = "ВЕЧЕР"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_sunset', 'ext_path_sunset')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_sunset'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_sunset')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 22781: AMB стрекот сверчков, шелест листвы, отдалённые голоса пионеров
    $ ns_play_ambience('ambience_camp_center_night')
    # DOCX 3.0: абзац 22782
    "Между домиками уже зажглись жёлтые фонари."
    # DOCX 3.0: абзац 22783
    "A2 пригладила растрепавшиеся от ветра волосы и посмотрела на меня."
    # DOCX 3.0: абзац 22784
    ns_a2 "Ну что, завтра посмотрим, чего ты стоишь."
    # DOCX 3.0: абзац 22785
    ns_semyon "Как игрок или как специалист по яблокам?"
    # DOCX 3.0: абзац 22786
    ns_a2 "И то и другое."
    # DOCX 3.0: абзац 22787
    ns_semyon "Придётся серьёзно подготовиться."
    # DOCX 3.0: абзац 22788
    "Она усмехнулась."
    # DOCX 3.0: абзац 22789
    "Дальше мы зашагали в сторону освещённой аллеи."
    # DOCX 22790: JUMP V6D4_A2_WATCH
    jump ns_lit_d4_a2w
