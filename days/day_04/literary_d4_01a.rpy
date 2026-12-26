# -*- coding: utf-8 -*-
label ns_lit_d4_01a:
    $ save_name = "D4-01A · Лето продолжалось: подъём в домике"
    $ ns_v611_scene = "D4-01A"
    $ ns_d1_scene_name = "Лето продолжалось: подъём в домике"
    if renpy.showing("ns_lit_caption"):
        hide ns_lit_caption
        $ renpy.with_statement(Dissolve(.35), always=True)
    call ns_day_intro(4)
    window auto
    show screen ns_day1_clock
    # DOCX 16816: Фон: int_house_of_semyon_day — интерьер домика Семёна и 9S, утро (стандартный фон БЛ)
    $ ns_d1_time = "УТРО"
    hide ns_lit_caption
    hide ns_ed_frame
    hide black
    show expression ('ns_d1_bg v611_' + ns_v611_backgrounds.get('int_ns_d3_bg05_cabin_day', 'int_ns_d3_bg05_cabin_day')) as ns_d1_bg zorder -10
    $ ns_v33_background = 'int_ns_d3_bg05_cabin_day'
    $ ns_v33_cg = None
    $ ns_room_ambience('int_ns_d3_bg05_cabin_day')
    $ renpy.with_statement(Dissolve(.75), always=True)
    # DOCX 16817: Амбиент: пение птиц за окном, негромкие голоса на лагерной дорожке
    $ ns_play_ambience('ns_amb_park_birds')
    # DOCX 16818: Музыка: my_daily_life, плавный вход 2 с.; если трек уже звучит, продолжить
    $ ns_play_music('my_daily_life', loop=True, restart=False, fadein=2.0)
    # DOCX 16819: Звук: торопливый стук в дверь
    play sound "sound/sfx/knock_door7_polite.ogg" noloop volume 0.65
    # DOCX 3.0: абзац 16820
    "Первые несколько секунд после пробуждения я вообще не соображал, где нахожусь."
    # DOCX 3.0: абзац 16821
    "Надо мной висел знакомый деревянный потолок, сбоку колыхалась светлая занавеска, а под щекой лежала мягкая лагерная подушка."
    # DOCX 3.0: абзац 16822
    "Стоило стуку повториться, как меня дёрнуло в сторону двери."
    # DOCX 3.0: абзац 16823
    "В голове ещё держались пустые глазницы бетонных окон, битый асфальт и голос, который вчера догнал меня в разрушенном городе."
    # DOCX 3.0: абзац 16824
    "Я машинально попытался приподняться на кровати, оперевшись на левую руку."
    # DOCX 3.0: абзац 16825
    "Запястье тут же стрельнуло резкой, противной болью."
    # DOCX 3.0: абзац 16826
    ns_semyon "Чёрт…"
    # DOCX 3.0: абзац 16827
    "Пришлось плюхнуться обратно на подушку и выдохнуть сквозь зубы."
    # DOCX 3.0: абзац 16828
    ns_pioneer "Семён!"
    # DOCX 3.0: абзац 16828
    ns_pioneer "Вы там с Девяткой не проспали?"
    # DOCX 3.0: абзац 16829
    "Я не успел даже открыть рот, как снаружи вклинился второй голос."
    # DOCX 3.0: абзац 16830
    "Другой пионер" "Да подожди ты!"
    # DOCX 3.0: абзац 16830
    "Другой пионер" "Куда сорвался?"
    # DOCX 3.0: абзац 16830
    "Другой пионер" "У меня шнурок развязался!"
    # DOCX 3.0: абзац 16831
    ns_pioneer "Так завязывай быстрее, чего стоишь!"
    # DOCX 3.0: абзац 16832
    "За дверью коротко засмеялись."
    # DOCX 3.0: абзац 16833
    "Я перевёл дыхание и крикнул в ответ:"
    # DOCX 3.0: абзац 16834
    ns_semyon "Не проспали!"
    # DOCX 3.0: абзац 16834
    ns_semyon "Сейчас выйдем!"
    # DOCX 3.0: абзац 16835
    ns_pioneer "Давайте шевелитесь, скоро на завтрак!"
    # DOCX 16836: Звук: удаляющиеся быстрые шаги по дорожке
    # DOCX 3.0: абзац 16837
    "Ну конечно."
    # DOCX 3.0: абзац 16838
    "Куда ещё в этом лагере можно так нестись с самого утра, роняя тапки и шнурки?"
    # DOCX 3.0: абзац 16839
    "Я повернул голову вправо."
    # DOCX 16840: Новый спрайт (нет в оригинальном БЛ): 9S у письменного стола, стандартная пионерская форма «Совёнка» — белая рубашка с коротким рукавом, красный галстук, тёмные шорты, без повязки на глазах, спокойное сосредоточенное выражение
    show ns_ed_nines pioneer_idle_neutral as ns_d1_nines at ns_middle(.5)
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
    # DOCX 3.0: абзац 16841
    "Кровать Девятки была уже аккуратно заправлена, а сам он стоял у стола и перебирал бумаги."
    # DOCX 3.0: абзац 16842
    ns_nines "Доброе утро."
    # DOCX 3.0: абзац 16843
    ns_semyon "Давно встал?"
    # DOCX 3.0: абзац 16844
    ns_nines "Недавно."
    # DOCX 3.0: абзац 16844
    ns_nines "Решил тебя пока не будить — пусть поспишь, раз есть возможность."
    # DOCX 3.0: абзац 16845
    "Он отодвинул стопку листков в сторону и заглянул под них."
    # DOCX 3.0: абзац 16846
    ns_semyon "Что потерял?"
    # DOCX 3.0: абзац 16847
    ns_nines "Блокнот."
    # DOCX 3.0: абзац 16847
    ns_nines "Вчера точно здесь оставлял, а теперь как сквозь землю провалился."
    # DOCX 3.0: абзац 16848
    "Я приподнял голову от подушки и присмотрелся к столу."
    # DOCX 3.0: абзац 16849
    "Из-под черновика, лежавшего рядом с настольной лампой, выглядывал уголок знакомой обложки."
    # DOCX 3.0: абзац 16850
    ns_semyon "А под той бумажкой у лампы смотрел?"
    # DOCX 3.0: абзац 16851
    "Девятка проследил за моим взглядом и приподнял лист."
    # DOCX 3.0: абзац 16852
    ns_nines "А, вот он!"
    # DOCX 3.0: абзац 16853
    "Рядом нашёлся и карандаш, которым он вчера делал свои пометки."
    # DOCX 3.0: абзац 16854
    "Девятка сунул блокнот в нагрудный карман рубашки."
    # DOCX 3.0: абзац 16855
    "Карандаш покатился к самому краю столешницы, и он успел перехватить его ладонью прежде, чем тот грохнулся на пол."
    # DOCX 3.0: абзац 16856
    ns_semyon "Только не раскрывай блокнот над тарелкой, ладно?"
    # DOCX 3.0: абзац 16857
    "Девятка убрал карандаш в выдвижной ящик вместе с черновиком."
    # DOCX 3.0: абзац 16858
    ns_nines "Не буду."
    # DOCX 3.0: абзац 16858
    ns_nines "Сначала нормально поедим, потом уже пойдём к Белой."
    # DOCX 3.0: абзац 16859
    ns_semyon "Приятно слышать."
    # DOCX 3.0: абзац 16859
    ns_semyon "А то я уже морально готовился к тому, что вместо каши мне сегодня подадут порцию свежих теорий."
    # DOCX 3.0: абзац 16860
    "Девятка улыбнулся."
    # DOCX 3.0: абзац 16861
    "Задвигая ящик, он задержал пальцы у выключателя настольной лампы."
    # DOCX 3.0: абзац 16862
    "При ярком утреннем свете её тёплый круг на столе был едва виден."
    # DOCX 3.0: абзац 16863
    ns_nines "Лампу можно выключить?"
    # DOCX 3.0: абзац 16864
    "Я покосился на окно."
    # DOCX 3.0: абзац 16865
    "Сквозь тонкую занавеску в комнату уже пробивалось солнце, прочертив на дощатом полу ровную светлую полосу."
    # DOCX 3.0: абзац 16866
    ns_semyon "Да, теперь можно."
    # DOCX 16867: Звук: щелчок выключателя настольной лампы
    # DOCX 3.0: абзац 16868
    "Вчера вечером я сам попросил Девятку погасить верхний свет, но оставить эту лампу гореть."
    # DOCX 3.0: абзац 16869
    "Ночью, когда я просыпался, её жёлтое пятно на стене было единственным ориентиром."
    # DOCX 3.0: абзац 16870
    "Сейчас оно исчезло, но комната осталась на месте: и дверь, и обе кровати, и обычный летний свет за окном."
    # DOCX 3.0: абзац 16871
    "Я переложил книгу с тумбочки на край письменного стола и потянулся к створке окна."
    # DOCX 3.0: абзац 16872
    "С улицы потянуло утренней прохладой."
    # DOCX 3.0: абзац 16873
    "Край занавески задел обложку, и страницы с сухим шелестом перелистнулись."
    # DOCX 3.0: абзац 16874
    "Между ними мелькнул потёртый край старого автобусного билета."
    # DOCX 3.0: абзац 16875
    ns_semyon "Девятка, придержи книгу, пожалуйста!"
    # DOCX 3.0: абзац 16876
    "Он обернулся и успел прижать ладонью раскрывшийся разворот, прежде чем ветер унёс бумажку."
    # DOCX 3.0: абзац 16877
    ns_nines "Эту?"
    # DOCX 3.0: абзац 16878
    ns_semyon "Ага."
    # DOCX 3.0: абзац 16878
    ns_semyon "У меня там билет вместо закладки."
    # DOCX 3.0: абзац 16878
    ns_semyon "Очень не хочется потом ползать под крыльцом и вылавливать его из травы."
    # DOCX 3.0: абзац 16879
    "Девятка аккуратно захлопнул книгу и протянул мне."
    # DOCX 3.0: абзац 16880
    "Я принял её правой рукой, заправил выступавший уголок билета поглубже и положил том обратно на прикроватную тумбочку, подальше от сквозняка."
    # DOCX 3.0: абзац 16881
    ns_nines "Ты его всё ещё хранишь?"
    # DOCX 3.0: абзац 16882
    ns_semyon "Как видишь."
    # DOCX 3.0: абзац 16882
    ns_semyon "Удобная закладка вышла, жалко выбрасывать."
    # DOCX 3.0: абзац 16883
    "Он кивнул и вернулся к столу."
    # DOCX 3.0: абзац 16884
    "Я откинул одеяло и спустил ноги на прохладный пол."
    # DOCX 3.0: абзац 16885
    "Левое запястье по-прежнему было туго перебинтовано."
    # DOCX 3.0: абзац 16886
    "За ночь повязка примялась по краям, но держалась крепко и не сползла."
    # DOCX 3.0: абзац 16887
    "Девятка заметил, как я осторожно пошевелил пальцами."
    # DOCX 3.0: абзац 16888
    ns_nines "Рука сильно болит?"
    # DOCX 3.0: абзац 16889
    ns_semyon "Если не пытаться на неё опираться, то терпимо."
    # DOCX 3.0: абзац 16889
    ns_semyon "Почти не ноет."
    # DOCX 3.0: абзац 16890
    ns_nines "Тогда и не пытайся."
    # DOCX 3.0: абзац 16891
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 16891
    ns_semyon "Сам бы я до такой сложной мысли ни за что не дошёл."
    # DOCX 3.0: абзац 16892
    "Он уже набрал воздуха, чтобы ответить, но увидел мою усмешку и просто покачал головой."
    # DOCX 3.0: абзац 16893
    "Рубашка висела на спинке стула, шорты лежали там же."
    # DOCX 3.0: абзац 16894
    "Левый рукав я натянул первым, чтобы ненароком не зацепить бинт."
    # DOCX 3.0: абзац 16895
    "На третьей пуговице всё равно случилась заминка: стоило потянуться к петле, как ткань послушно уезжала вслед за правой рукой."
    # DOCX 3.0: абзац 16896
    "Девятка шагнул от стола ко мне."
    # DOCX 3.0: абзац 16897
    ns_nines "Подержать край?"
    # DOCX 3.0: абзац 16898
    ns_semyon "Погоди."
    # DOCX 3.0: абзац 16898
    ns_semyon "Если я сейчас сдамся, то придётся звать тебя на помощь каждое утро."
    # DOCX 3.0: абзац 16899
    "Он остался стоять у стола."
    # DOCX 3.0: абзац 16900
    "Я прижал край рубашки двумя пальцами левой руки, стараясь вообще не сгибать запястье."
    # DOCX 3.0: абзац 16901
    "Кое-как пуговица наконец пролезла в петлю."
    # DOCX 3.0: абзац 16902
    "Оставалось обуться."
    # DOCX 3.0: абзац 16903
    "Один кед спокойно стоял у кровати, а второй куда-то пропал."
    # DOCX 3.0: абзац 16904
    "Я потряс край одеяла, заглянул за тумбочку, потом наклонился и посмотрел под кровать."
    # DOCX 3.0: абзац 16905
    ns_semyon "Да как ты вообще туда закатился?"
    # DOCX 3.0: абзац 16906
    "Второй кед притаился почти у самой стены, в тёмном углу."
    # DOCX 3.0: абзац 16907
    "Девятка заглянул через моё плечо."
    # DOCX 3.0: абзац 16908
    ns_nines "Достать?"
    # DOCX 3.0: абзац 16909
    ns_semyon "Сейчас сам вытащу."
    # DOCX 3.0: абзац 16909
    ns_semyon "Вроде не так далеко."
    # DOCX 3.0: абзац 16910
    "Я присел на корточки возле кровати, осторожно отвёл забинтованную руку в сторону и потянулся под деревянную раму правой."
    # DOCX 3.0: абзац 16911
    "До обуви удалось дотянуться только самыми кончиками пальцев."
    # DOCX 3.0: абзац 16912
    "Пришлось податься вперёд ещё сильнее, почти прижавшись к полу."
    # DOCX 3.0: абзац 16913
    "Наконец я подцепил кед за задник и выволок его на свет."
    # DOCX 3.0: абзац 16914
    ns_semyon "Есть!"
    # DOCX 3.0: абзац 16915
    "Обрадовавшись трофею, я начал выпрямляться раньше, чем отполз от кровати."
    # DOCX 16916: Звук: глухой удар о деревянную раму
    # DOCX 3.0: абзац 16917
    ns_semyon "Ай!"
    # DOCX 3.0: абзац 16918
    "Плечо с размаху приложилось о выступавший угол рамы."
    # DOCX 3.0: абзац 16919
    "Девятка мгновенно оказался рядом."
    # DOCX 3.0: абзац 16920
    ns_nines "Семён!"
    # DOCX 3.0: абзац 16920
    ns_nines "Сильно приложился?"
    # DOCX 3.0: абзац 16921
    "Я потёр ушибленное плечо правой ладонью и осторожно покрутил рукой."
    # DOCX 3.0: абзац 16922
    "Боль быстро отпустила."
    # DOCX 3.0: абзац 16923
    ns_semyon "Нет, жить буду."
    # DOCX 3.0: абзац 16923
    ns_semyon "Просто полез как слон в посудной лавке."
    # DOCX 3.0: абзац 16924
    "Я собрался встать, но в последний момент вспомнил, что опираться на левую ладонь — плохая идея."
    # DOCX 3.0: абзац 16925
    "Девятка сразу понял, в чём заминка, подтащил стул от письменного стола и поставил рядом со мной."
    # DOCX 3.0: абзац 16926
    ns_nines "Опирайся на сиденье."
    # DOCX 3.0: абзац 16926
    ns_nines "Я придержу, чтобы не уехал."
    # DOCX 3.0: абзац 16927
    "Он крепко ухватился за спинку обеими руками."
    # DOCX 3.0: абзац 16928
    "Убедившись, что стул стоит намертво, я опёрся на него правой ладонью и поднялся на ноги."
    # DOCX 3.0: абзац 16929
    ns_semyon "Спасибо."
    # DOCX 3.0: абзац 16930
    ns_semyon "Ну что ж."
    # DOCX 3.0: абзац 16930
    ns_semyon "С советской мебелью устанавливаем дипломатические отношения."
    # DOCX 3.0: абзац 16931
    "Девятка рассмеялся."
    # DOCX 3.0: абзац 16932
    ns_nines "Может, в следующий раз всё-таки позволишь мне достать твой кед?"
    # DOCX 3.0: абзац 16933
    ns_semyon "Посмотрим, насколько примерно он будет себя вести."
    # DOCX 3.0: абзац 16934
    "Я плюхнулся на стул и принялся обуваться."
    # DOCX 3.0: абзац 16935
    "Со шнурками пришлось повозиться."
    # DOCX 3.0: абзац 16936
    "Левой рукой я только придерживал свободные концы, не сгибая запястья, а правой затягивал узлы и петли."
    # DOCX 3.0: абзац 16937
    "К тому времени за окном стало ощутимо шумнее."
    # DOCX 3.0: абзац 16938
    "По дорожке пробежала стайка пионеров, кто-то на бегу окликнул приятеля, а у соседнего домика звонко хлопнула дверь."
    # DOCX 3.0: абзац 16939
    "Девятка подошёл к окну и выглянул наружу."
    # DOCX 3.0: абзац 16940
    ns_nines "Похоже, весь лагерь уже тянется к столовой."
    # DOCX 3.0: абзац 16941
    ns_semyon "Значит, и нам пора."
    # DOCX 3.0: абзац 16941
    ns_semyon "Не хочется прийти туда к шапочному разбору, когда на раздаче останется одна манная каша."
    # DOCX 3.0: абзац 16942
    ns_nines "А чем тебе манная каша не угодила?"
    # DOCX 3.0: абзац 16943
    ns_semyon "Девятка, такие тяжёлые темы лучше поднимать на сытый желудок."
    # DOCX 3.0: абзац 16944
    "Он улыбнулся и прикрыл створку окна, оставив узкую щель для свежего воздуха."
    # DOCX 3.0: абзац 16945
    "Я подхватил с тумбочки ключ от домика."
    # DOCX 3.0: абзац 16946
    "Книга с автобусным билетом осталась лежать на тумбочке, черновик и карандаш — в ящике стола."
    # DOCX 3.0: абзац 16947
    "Девятка направился к выходу."
    if (('b2', 'n9', 'a2', 'o6', 'o21', 'white', 'dev', 'pop')[ns_edition_route]) == "n9":
        if (('romance' if ns_edition_flags.get('day3_nines_reading', -1) == 0 else 'friendship')) == "romance":
            # DOCX 3.0: абзац 16950
            "У самой двери он остановился и обернулся ко мне."
            # DOCX 3.0: абзац 16951
            ns_nines "Знаешь, хорошо, что сегодня мы проснулись именно здесь."
            # DOCX 3.0: абзац 16952
            ns_semyon "Да."
            # DOCX 3.0: абзац 16952
            ns_semyon "Даже несмотря на коварное нападение кровати."
            # DOCX 3.0: абзац 16953
            "Девятка тихо рассмеялся."
            # DOCX 3.0: абзац 16954
            "Я протянул ему правую руку."
            # DOCX 3.0: абзац 16955
            "Он взял её, и несколько секунд мы просто постояли рядом, никуда не спеша."
            # DOCX 3.0: абзац 16956
            ns_nines "Пойдём?"
            # DOCX 3.0: абзац 16957
            ns_semyon "Пойдём."
            # DOCX 3.0: абзац 16958
            "Я коротко сжал его ладонь и отпустил."
        else:
            # DOCX 3.0: абзац 16960
            "Девятка уже протянул руку к дверной ручке, когда по крыльцу снаружи кто-то торопливо простучал ногами."
            # DOCX 3.0: абзац 16961
            ns_nines "Успеем без очереди, если выйдем прямо сейчас."
            # DOCX 3.0: абзац 16962
            ns_semyon "Идём."
            # DOCX 3.0: абзац 16962
            ns_semyon "Ключ у меня в кармане."
    # DOCX 16965: Общая ветка
    # DOCX 16966: Звук: щелчок дверной ручки
    # DOCX 3.0: абзац 16967
    "Девятка толкнул дверь и вышел на крыльцо."
    jump ns_lit_d4_01b
