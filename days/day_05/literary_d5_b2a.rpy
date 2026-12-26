# -*- coding: utf-8 -*-
label ns_lit_d5_b2a:
    $ save_name = "D5-B2A · Выходной без приказа"
    $ ns_v611_scene = "D5-B2A"
    $ ns_d1_scene_name = "Выходной без приказа"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    # DOCX 3.0: абзац 27681
    "Мы ещё не успели далеко уйти от площади, когда мой взгляд зацепился за холщовую сумку, висевшую у 2B на плече."
    # DOCX 27682: SFX негромкий звон эмалированных кружек в сумке
    # LIT3: physical entrance/return at source paragraph 27683
    if (not renpy.showing('ns_d1_twob')) and not renpy.showing('ns_ed_frame') and not renpy.showing('ns611_cg_cutaway') and not ns_v33_cg:
        if not renpy.showing('ns_d1_twob'):
            show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(.5)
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
    # DOCX 3.0: абзац 27683
    "На каждом шаге кружки внутри негромко позвякивали друг о друга."
    # DOCX 3.0: абзац 27684
    ns_semyon "Ты, случаем, не собралась в многодневный поход с ночёвкой?"
    # DOCX 3.0: абзац 27685
    "2B опустила взгляд на сумку."
    # DOCX 3.0: абзац 27686
    ns_twob "Нет."
    # DOCX 3.0: абзац 27686
    ns_twob "Взяла только вещи, которые могут пригодиться."
    # DOCX 3.0: абзац 27687
    ns_semyon "И какие же?"
    # DOCX 3.0: абзац 27688
    "Она остановилась у ближайшей скамейки и поставила сумку на доски."
    # DOCX 27689: SHOW 2B
    show ns_ed_twob pioneer_idle_neutral as ns_d1_twob at ns_middle(.5)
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
    # DOCX 3.0: абзац 27690
    "Расстегнув клапан, 2B показала мне два яблока, пару эмалированных кружек и потёртую колоду игральных карт."
    # DOCX 3.0: абзац 27691
    ns_semyon "Пока всё полностью совпадает с моим представлением о нормальном отдыхе."
    # DOCX 3.0: абзац 27692
    "Следом она выложила сверху запасной бинт, компактный компас и обломок белого мела."
    # DOCX 3.0: абзац 27692
    "Я выразительно покосился на этот набор."
    # DOCX 3.0: абзац 27693
    ns_semyon "А вот это уже начинает настораживать."
    # DOCX 3.0: абзац 27694
    "2B перевела взгляд на моё левое запястье."
    # DOCX 3.0: абзац 27695
    ns_twob "Пластырь держится нормально?"
    # DOCX 3.0: абзац 27696
    "Я приподнял край рукава."
    # DOCX 3.0: абзац 27697
    ns_semyon "Как влитой."
    # DOCX 3.0: абзац 27698
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 27698
    ns_twob "Бинт я взяла исключительно на всякий случай."
    # DOCX 3.0: абзац 27699
    "Она аккуратно сложила всё обратно."
    # DOCX 3.0: абзац 27700
    ns_semyon "Слушай, давай устроим сегодня самый настоящий выходной."
    # DOCX 3.0: абзац 27701
    ns_twob "То есть?"
    # DOCX 3.0: абзац 27702
    ns_semyon "Без приказов, обходов и боевых задач."
    # DOCX 3.0: абзац 27702
    ns_semyon "Просто выберем место, куда нам обоим хочется сходить."
    # DOCX 3.0: абзац 27703
    "Она застегнула сумку."
    # DOCX 3.0: абзац 27704
    ns_twob "У тебя есть идеи?"
    # DOCX 3.0: абзац 27705
    ns_semyon "Можем пройтись до старой вышки."
    # DOCX 3.0: абзац 27705
    ns_semyon "Туда ведёт обычная лесная тропа, и к нашему повороту она не имеет никакого отношения."
    # DOCX 3.0: абзац 27706
    "2B на миг задумалась."
    # DOCX 3.0: абзац 27707
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 27707
    ns_twob "Я там давно не бывала."
    # DOCX 3.0: абзац 27708
    "Она подхватила сумку со скамейки, закинула ремень на плечо, и мы свернули на знакомую тропинку."
    # DOCX 27709: BG ext_path_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_path_day', 'ext_path_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_path_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_path_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 27709: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 27709: MUSIC so_good_to_be_careless, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('so_good_to_be_careless', loop=True, restart=False, fadein=2.0)
    # DOCX 3.0: абзац 27710
    "Между соснами тянул лёгкий тёплый ветер."
    # DOCX 3.0: абзац 27710
    "Солнце уже успело прогреть дорожку, и от сухой хвои под ногами шёл густой смолистый запах."
    # DOCX 3.0: абзац 27710
    "2B шла ровно, плечом к плечу со мной."
    # DOCX 27711: SFX резкий хруст ветки
    # DOCX 3.0: абзац 27712
    "Она развернулась на звук мгновенно; правая ладонь по старой привычке метнулась к бедру."
    # DOCX 3.0: абзац 27712
    "Клинка там, само собой, не было."
    # DOCX 27713: SFX падение шишки на землю
    # DOCX 3.0: абзац 27714
    "На тропинку прямо перед нами шлёпнулась сосновая шишка."
    # DOCX 3.0: абзац 27714
    "Я задрал голову и заметил рыжую белку, которая деловито перебежала на обратную сторону ствола."
    # DOCX 3.0: абзац 27715
    ns_semyon "Противник обнаружен."
    # DOCX 3.0: абзац 27715
    ns_semyon "Рыжий камуфляж, отличные навыки маскировки."
    # DOCX 3.0: абзац 27716
    "2B проследила за моим взглядом."
    # DOCX 3.0: абзац 27716
    "Белка нагло высунула мордочку из-за коры, пару раз дёрнула пушистым хвостом и исчезла в ветвях."
    # DOCX 3.0: абзац 27716
    "2B опустила руку."
    # DOCX 3.0: абзац 27717
    ns_twob "Рефлекс."
    # DOCX 3.0: абзац 27718
    ns_semyon "Понимаю."
    # DOCX 3.0: абзац 27718
    ns_semyon "Хотя против такого бойца я бы и сам не знал, какую тактику выбирать."
    # DOCX 3.0: абзац 27719
    "Она опустила глаза на шишку у моих ботинок."
    # DOCX 3.0: абзац 27720
    ns_twob "Судя по всему, весь боезапас он уже израсходовал."
    # DOCX 3.0: абзац 27721
    "Я рассмеялся."
    # DOCX 3.0: абзац 27721
    "2B коротко улыбнулась и пошла дальше."
    if ns_edition_flags.get('v6_closeness', 0) >= 1:
        # DOCX 3.0: абзац 27723
        "Через десяток шагов она притормозила и снова расстегнула сумку."
        # DOCX 3.0: абзац 27724
        ns_twob "Семён, подержишь кое-что?"
        # DOCX 3.0: абзац 27725
        "Она вытащила компас и кусок белого мела."
        # DOCX 3.0: абзац 27725
        "Я подставил правую ладонь, и она положила оба предмета мне в руку."
        # DOCX 3.0: абзац 27726
        ns_semyon "Решила переложить на меня всю навигацию?"
        # DOCX 3.0: абзац 27727
        ns_twob "Скорее хочу попробовать хотя бы час обойтись без неё."
        # DOCX 3.0: абзац 27728
        "Я сунул компас и мел в нагрудный карман рубашки."
        # DOCX 3.0: абзац 27729
        ns_semyon "Договорились."
        # DOCX 3.0: абзац 27729
        ns_semyon "Верну, когда соберёмся обратно."
        # DOCX 3.0: абзац 27730
        ns_twob "Хорошо."
        # DOCX 3.0: абзац 27731
        "Она застегнула сумку и снова поравнялась со мной."
    # DOCX 3.0: абзац 27733
    "Несколько минут мы шли молча."
    # DOCX 3.0: абзац 27733
    "Я заметил, что у каждого мелкого ответвления тропинки 2B на долю мгновения притормаживает взглядом на кустах и стволах."
    # DOCX 3.0: абзац 27734
    ns_semyon "Слушай, ты же сейчас опять сканируешь сектор?"
    # DOCX 3.0: абзац 27735
    "Она повернула ко мне голову."
    # DOCX 3.0: абзац 27736
    ns_twob "Да."
    # DOCX 3.0: абзац 27736
    ns_twob "А что?"
    # DOCX 3.0: абзац 27737
    ns_semyon "Предлагаю простое упражнение."
    # DOCX 3.0: абзац 27737
    ns_semyon "Три минуты — ни единого тактического осмотра местности."
    # DOCX 3.0: абзац 27738
    ns_twob "Зачем?"
    # DOCX 3.0: абзац 27739
    ns_semyon "Проверим, умеешь ли ты просто гулять."
    # DOCX 3.0: абзац 27740
    "Она посмотрела на меня с лёгким сомнением."
    # DOCX 3.0: абзац 27741
    ns_twob "Разумеется, умею."
    # DOCX 3.0: абзац 27742
    ns_semyon "Тогда давай на спор."
    # DOCX 3.0: абзац 27743
    ns_twob "На что?"
    # DOCX 3.0: абзац 27744
    "Я кивнул на её сумку."
    # DOCX 3.0: абзац 27745
    ns_semyon "На яблоко."
    # DOCX 3.0: абзац 27746
    "Она остановилась посреди тропинки."
    # DOCX 3.0: абзац 27747
    ns_twob "Семён, там лежат два совершенно одинаковых яблока."
    # DOCX 3.0: абзац 27748
    ns_semyon "Зато при любом раскладе никто не уйдёт обиженным."
    # DOCX 3.0: абзац 27749
    "Она несколько секунд серьёзно смотрела на меня."
    # DOCX 3.0: абзац 27750
    ns_twob "Странные условия пари."
    # DOCX 3.0: абзац 27751
    ns_semyon "Но абсолютно безопасные."
    # DOCX 3.0: абзац 27752
    ns_twob "Хорошо."
    # DOCX 3.0: абзац 27752
    ns_twob "Три минуты."
    # DOCX 3.0: абзац 27753
    "Мы пошли дальше."
    # DOCX 3.0: абзац 27753
    "Первые несколько десятков шагов всё держалось отлично."
    # DOCX 3.0: абзац 27753
    "Я разглядывал полевые цветы вдоль тропы, а 2B внимательно слушала историю о том, как я когда-то пытался вырастить на подоконнике укроп."
    # DOCX 3.0: абзац 27754
    ns_semyon "В итоге из целой пачки семян вылезли три несчастных стебелька."
    # DOCX 3.0: абзац 27755
    ns_twob "Возможно, им просто не хватило солнечного света."
    # DOCX 3.0: абзац 27756
    ns_semyon "Возможно."
    # DOCX 3.0: абзац 27756
    ns_semyon "Но, честно говоря, подозреваю, что им не повезло с садоводом."
    # DOCX 3.0: абзац 27757
    "Впереди тропинка огибала плотную стену кустов."
    # DOCX 3.0: абзац 27757
    "2B машинально сбавила шаг и начала поворачивать голову в их сторону, но тут же поймала себя и остановилась."
    # DOCX 3.0: абзац 27758
    ns_twob "Так."
    # DOCX 3.0: абзац 27758
    ns_twob "Опять."
    # DOCX 3.0: абзац 27759
    ns_semyon "Что?"
    # DOCX 3.0: абзац 27760
    ns_twob "Хотела проверить просвет за кустами."
    # DOCX 3.0: абзац 27761
    "Я бросил взгляд на ветки."
    # DOCX 3.0: абзац 27762
    ns_semyon "Если правда услышала что-то подозрительное — проверь, мы не договаривались ходить с закрытыми глазами."
    # DOCX 3.0: абзац 27763
    ns_twob "Нет."
    # DOCX 3.0: абзац 27763
    ns_twob "Там ничего не было."
    # DOCX 3.0: абзац 27764
    ns_semyon "Тогда просто идём мимо."
    # DOCX 3.0: абзац 27765
    "Она кивнула, и мы спокойно обогнули кусты."
    # DOCX 27766: Пауза
    # DOCX 3.0: абзац 27767
    "Вскоре между стволами блеснуло озеро."
    # DOCX 3.0: абзац 27767
    "По воде бежали яркие солнечные блики, а над камышами у дальнего берега лениво кружили птицы."
    # DOCX 3.0: абзац 27767
    "Я остановился на открытом пятачке тропы."
    # DOCX 3.0: абзац 27768
    ns_semyon "Красиво, правда?"
    # DOCX 3.0: абзац 27769
    "2B перевела взгляд на воду."
    # DOCX 3.0: абзац 27770
    ns_twob "Да."
    # DOCX 3.0: абзац 27771
    "Её глаза скользнули вдоль противоположного берега."
    # DOCX 3.0: абзац 27772
    ns_twob "Отсюда хорошо простреливается… то есть просматривается довольно широкий сектор…"
    # DOCX 3.0: абзац 27773
    "Она сама осеклась."
    # DOCX 3.0: абзац 27773
    "Я повернулся к ней."
    # DOCX 3.0: абзац 27774
    ns_semyon "Ты что-то хотела добавить?"
    # DOCX 3.0: абзац 27775
    ns_twob "По привычке начала оценивать обзор."
    # DOCX 3.0: абзац 27776
    ns_semyon "А можешь просто посмотреть на озеро?"
    # DOCX 3.0: абзац 27777
    "Она снова перевела взгляд на воду."
    # DOCX 3.0: абзац 27777
    "В этот раз мы оба молчали."
    # DOCX 3.0: абзац 27777
    "Лёгкий ветер гнал по поверхности мелкую рябь, и солнечные зайчики на волнах ни на миг не замирали на месте."
    # DOCX 3.0: абзац 27778
    ns_twob "Мне нравится, как ложится свет на воду."
    # DOCX 3.0: абзац 27779
    ns_semyon "Вот."
    # DOCX 3.0: абзац 27779
    ns_semyon "Совсем другой разговор."
    # DOCX 3.0: абзац 27780
    "Она улыбнулась."
    # DOCX 3.0: абзац 27781
    ns_twob "Пожалуй."
    # DOCX 3.0: абзац 27782
    ns_semyon "Ну что, сколько минут прошло?"
    # DOCX 3.0: абзац 27783
    "2B посмотрела на меня."
    # DOCX 3.0: абзац 27784
    ns_twob "Я не засекала."
    # DOCX 3.0: абзац 27785
    ns_semyon "И я не засекал."
    # DOCX 3.0: абзац 27786
    ns_twob "Тогда как определять победителя?"
    # DOCX 3.0: абзац 27787
    ns_semyon "Каждому по яблоку."
    # DOCX 3.0: абзац 27788
    "Она покачала головой."
    # DOCX 3.0: абзац 27789
    ns_twob "Начинаю догадываться, что ты с самого начала рассчитывал именно на такой исход."
    # DOCX 3.0: абзац 27790
    ns_semyon "Не исключено."
    # DOCX 3.0: абзац 27791
    "Мы ещё пару мгновений постояли на светлом пятачке, потом оставили блестящее озеро за соснами и неторопливо пошли по тропе дальше."
    # DOCX 27792: BG ext_forest_clearing_day
    $ ns_d1_time = "ДЕНЬ"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('ext_polyana_day', 'ext_polyana_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'ext_polyana_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('ext_polyana_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 27792: AMB ambience_forest_day
    $ ns_play_ambience('ambience_forest_day')
    # DOCX 3.0: абзац 27793
    "Вскоре справа от тропинки выросла старая деревянная вышка."
    # DOCX 3.0: абзац 27793
    "Её нижний помост поднимался немного выше человеческого роста, а верхняя площадка возвышалась над ближайшими кустами и молодым сосняком."
    # DOCX 3.0: абзац 27794
    ns_semyon "Вот мы и на месте."
    # DOCX 3.0: абзац 27795
    "2B подошла к лестнице."
    # DOCX 3.0: абзац 27795
    "Сперва она внимательно осмотрела нижние перекладины, затем взялась за перила и осторожно качнула их на прочность."
    # DOCX 3.0: абзац 27795
    "Один из столбиков сухо скрипнул, но устоял."
    # DOCX 3.0: абзац 27795
    "Она поставила ботинок на первую ступеньку и плавно перенесла вес."
    # DOCX 27796: SFX негромкий скрип деревянной ступени
    # DOCX 3.0: абзац 27797
    "Я остался ждать внизу."
    # DOCX 3.0: абзац 27798
    ns_semyon "Это уже считается нарушением нашего пари?"
    # DOCX 3.0: абзац 27799
    "2B обернулась ко мне."
    # DOCX 3.0: абзац 27800
    ns_twob "Проверять ветхую лестницу перед подъёмом — здравый смысл, а не боевое задание."
    # DOCX 3.0: абзац 27801
    ns_semyon "Принято."
    # DOCX 3.0: абзац 27801
    ns_semyon "Тут не поспоришь."
    # DOCX 3.0: абзац 27802
    "Она поднялась ещё на несколько ступеней и осмотрела нижний помост, а потом задрала голову вверх."
    # DOCX 3.0: абзац 27802
    "На лестнице к верхней площадке доски заметно потемнели от сырости, а одна секция перил опасно покосилась."
    # DOCX 3.0: абзац 27803
    ns_twob "Выше лезть не стоит."
    # DOCX 3.0: абзац 27804
    ns_semyon "Нам нижнего помоста хватит?"
    # DOCX 3.0: абзац 27805
    "Она глянула в сторону озера."
    # DOCX 3.0: абзац 27806
    ns_twob "Вполне."
    # DOCX 3.0: абзац 27806
    ns_twob "Отсюда отличный вид."
    # DOCX 3.0: абзац 27807
    "Она вышла на нижнюю площадку, проверила ногой пару досок и поставила сумку у внутреннего края ограждения."
    # DOCX 3.0: абзац 27807
    "Потом повернулась ко мне."
    # DOCX 3.0: абзац 27808
    ns_twob "Поднимайся спокойно."
    # DOCX 3.0: абзац 27808
    ns_twob "За перила держись правой рукой."
    # DOCX 3.0: абзац 27809
    "Я шагнул к лестнице."
    # DOCX 3.0: абзац 27809
    "Левое запястье почти не ныло, но проверять его на прочность желания не было никакого."
    # DOCX 3.0: абзац 27809
    "Придерживаясь здоровой рукой за гладкое дерево перил, я поднялся по ступеням."
    # DOCX 3.0: абзац 27809
    "2B отступила от края, освобождая место."
    # DOCX 3.0: абзац 27809
    "Когда я вышел на помост, передо мной широко открылось озеро."
    # DOCX 3.0: абзац 27809
    "Между верхушками кустов и сосен сверкала широкая синяя полоса воды, а дальше в лёгкой дымке проступал противоположный берег."
    # DOCX 3.0: абзац 27810
    ns_semyon "А здесь и правда здорово."
    # DOCX 3.0: абзац 27811
    "2B подошла к ограждению, не опираясь на него."
    # DOCX 3.0: абзац 27812
    ns_twob "Да."
    # DOCX 3.0: абзац 27812
    ns_twob "И удивительно тихо."
    # DOCX 3.0: абзац 27813
    "Я окинул взглядом свободный угол помоста: в тени деревянной стойки спокойно хватало места для двоих."
    # DOCX 3.0: абзац 27814
    ns_semyon "По-моему, лучше места для нашего выходного не придумать."
    # DOCX 3.0: абзац 27815
    "2B перевела взгляд туда же и потянулась за холщовой сумкой."
    jump ns_lit_d5_b2b
