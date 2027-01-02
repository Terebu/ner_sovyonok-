# -*- coding: utf-8 -*-
label ns_lit_d5_popga:
    $ save_name = "D5-POPGA · Травы, чай и старый плед"
    $ ns_v611_scene = "D5-POPGA"
    $ ns_d1_scene_name = "Травы, чай и старый плед"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 34564: BG внутренний сад за медпунктом, день
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    $ ns_v33_background = 'ext_aidpost_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_aidpost_day')
    show ns_d1_bg v611_ext_aidpost_day zorder -10
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 34564: AMB шелест сосен, отдалённые голоса со стороны площади
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 34564: MUSIC get_to_know_me_better, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('get_to_know_me_better', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 34565
    "Мы обогнули медпункт."
    # DOCX 3.0: абзац 34565
    "За калиткой стояли старые сосны; шум площади сюда почти не долетал."
    # DOCX 3.0: абзац 34565
    "Попола шагнула к калитке, я притормозил."
    # DOCX 34566: SHOW Попола, лёгкая улыбка
    show ns_ed_popola pioneer_idle_neutral as ns_d1_popola at ns_middle(.5)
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
    # DOCX 3.0: абзац 34567
    ns_popola "Семён, не стой с таким видом, будто мы собрались воровать яблоки."
    # DOCX 3.0: абзац 34568
    ns_semyon "А я что, подозрительно выгляжу?"
    # DOCX 3.0: абзац 34569
    ns_popola "Немного."
    # DOCX 3.0: абзац 34569
    ns_popola "Особенно когда косишься обратно на медпункт."
    # DOCX 3.0: абзац 34571
    ns_semyon "Я просто не знал, что сюда вообще можно заходить."
    # DOCX 3.0: абзац 34572
    ns_popola "Конечно можно."
    # DOCX 3.0: абзац 34572
    ns_popola "Это внутренний сад, а не запретная зона."
    # DOCX 3.0: абзац 34573
    "Она подняла простую щеколду и толкнула калитку."
    # DOCX 34574: SFX скрип садовой калитки
    # DOCX 3.0: абзац 34575
    "Я прикрыл калитку за нами."
    # DOCX 3.0: абзац 34575
    "Утоптанная земля сменилась мягкой травой; у корней густо разросся мох."
    # DOCX 3.0: абзац 34575
    "Пахло смолой и нагретой древесиной."
    # DOCX 3.0: абзац 34575
    "Попола пошла вдоль ограды."
    # DOCX 3.0: абзац 34576
    ns_popola "Я иногда прихожу сюда, когда в медпункте становится слишком шумно."
    # DOCX 3.0: абзац 34577
    ns_semyon "И давно у тебя тут убежище?"
    # DOCX 3.0: абзац 34578
    ns_popola "Достаточно давно, чтобы точно знать, где лучше всего прятаться от полуденного солнца."
    # DOCX 3.0: абзац 34579
    "У раскидистой сосны она указала на сухой участок в тени."
    # DOCX 3.0: абзац 34580
    ns_popola "Вот здесь."
    # DOCX 3.0: абзац 34581
    "На внутренней перекладине ограды висел аккуратно сложенный старый плед."
    # DOCX 3.0: абзац 34581
    "Попола сняла его и встряхнула."
    # DOCX 3.0: абзац 34582
    ns_semyon "Тут даже плед заранее заготовлен?"
    # DOCX 3.0: абзац 34583
    ns_popola "А ты думал, я предложу тебе сидеть на голой земле?"
    # DOCX 3.0: абзац 34584
    ns_semyon "После сегодняшнего отказа от расписания я уже ничему не удивляюсь."
    # DOCX 3.0: абзац 34586
    ns_popola "Поможешь?"
    # DOCX 3.0: абзац 34586
    ns_popola "Возьми за тот край."
    # DOCX 3.0: абзац 34587
    "Я взял угол правой рукой, Попола противоположный."
    # DOCX 3.0: абзац 34587
    "Мы расстелили плед, она расправила подвёрнутый край."
    # DOCX 3.0: абзац 34588
    ns_popola "Вот теперь можно располагаться."
    # DOCX 3.0: абзац 34589
    "Мы устроились на пледе."
    # DOCX 3.0: абзац 34589
    "Попола достала термос, книгу и новый блокнот, сдвинув бумагу подальше от кипятка."
    # DOCX 3.0: абзац 34590
    ns_semyon "Смотрю, ты всё-таки прихватила с собой половину библиотеки."
    # DOCX 3.0: абзац 34591
    ns_popola "Всего одну книгу."
    # DOCX 3.0: абзац 34591
    ns_popola "И сегодня я совершенно не обязана её дочитывать."
    # DOCX 3.0: абзац 34592
    "Она отвинтила крышку термоса."
    # DOCX 34593: SFX тихий скрип отвинчиваемой крышки
    # DOCX 3.0: абзац 34594
    ns_popola "Хочешь чаю?"
    # DOCX 3.0: абзац 34595
    ns_semyon "Не откажусь."
    # DOCX 3.0: абзац 34595
    ns_semyon "А заварка?"
    # DOCX 3.0: абзац 34597
    "Она вытащила из бокового кармана свёрток с высушенными травами."
    # DOCX 3.0: абзац 34598
    ns_popola "А это я заготовила отдельно."
    # DOCX 3.0: абзац 34599
    "От трав шёл тёплый летний запах, знакомый, но названия я не вспомнил."
    # DOCX 3.0: абзац 34600
    ns_semyon "Значит, никакого волшебного термоса, который сам превращает воду в чай?"
    # DOCX 3.0: абзац 34601
    ns_popola "Боюсь, нет."
    # DOCX 3.0: абзац 34602
    "Попола насыпала щепотку трав в крышку-чашку и залила горячей водой."
    # DOCX 3.0: абзац 34602
    "Над чашкой поднялся пар; термос она закрыла."
    # DOCX 3.0: абзац 34603
    ns_popola "Надо немного подождать, пока заварится."
    # DOCX 3.0: абзац 34604
    "Она поставила чашку на ровное место рядом со своим краем пледа, чтобы не задеть ногой."
    # DOCX 3.0: абзац 34605
    ns_semyon "А я-то надеялся, у нас сегодня никаких ожиданий по расписанию."
    # DOCX 3.0: абзац 34606
    ns_popola "Чай пока не научился завариваться быстрее только потому, что у нас выходной."
    # DOCX 3.0: абзац 34607
    ns_semyon "Явная недоработка."
    # DOCX 3.0: абзац 34608
    "Попола убрала свёрток в сумку и посмотрела на меня."
    # DOCX 3.0: абзац 34608
    "Я сидел с идеально прямой спиной, руки на коленях."
    # DOCX 3.0: абзац 34609
    ns_popola "Семён…"
    # DOCX 3.0: абзац 34610
    ns_semyon "Что?"
    # DOCX 3.0: абзац 34611
    ns_popola "Ты почему сидишь так, будто тебя вызвали к директору?"
    # DOCX 3.0: абзац 34613
    ns_semyon "А как надо?"
    # DOCX 3.0: абзац 34614
    ns_popola "Хотя бы немного расслабиться."
    # DOCX 3.0: абзац 34615
    "Я прислонился к шершавому стволу."
    # DOCX 3.0: абзац 34616
    ns_popola "Теперь тебе только тонометра не хватает."
    # DOCX 3.0: абзац 34617
    ns_semyon "Вот чувствовал же, что поход к медпункту добром не кончится."
    # DOCX 3.0: абзац 34619
    ns_popola "Никакого осмотра."
    # DOCX 3.0: абзац 34619
    ns_popola "Обещаю."
    # DOCX 3.0: абзац 34620
    "Я вытянул ноги, Попола тоже откинулась назад."
    # DOCX 3.0: абзац 34620
    "По верхушкам сосен прошёл ветер."
    # DOCX 34621: AMB усиливающийся шелест сосновых крон
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 3.0: абзац 34622
    "Между тёмными иголками мелькнуло голубое небо, по пледу поплыли пятна солнца."
    # DOCX 3.0: абзац 34622
    "Попола запрокинула голову и перестала поглядывать на чай."
    # DOCX 3.0: абзац 34622
    "Плечи опустились."
    # DOCX 3.0: абзац 34622
    "Когда ветер стих, она заговорила мягче."
    # DOCX 3.0: абзац 34623
    ns_popola "Семён, а давай кое-что попробуем?"
    # DOCX 3.0: абзац 34625
    ns_semyon "Что именно?"
    # DOCX 3.0: абзац 34627
    ns_popola "Может, ляжешь на спину и просто посмотришь на сосны?"
    # DOCX 3.0: абзац 34627
    ns_popola "Отсюда их совсем иначе видно."
    jump ns_lit_d5_popgb
