# -*- coding: utf-8 -*-

define ns_semyon = Character(u"Семён", screen="say")
define ns_olga_previous = Character(u"Ольга Дмитриевна", screen="say")

# Local image names and grading leave the base game's images untouched.
image ns_bg bus_stop_evening = "mods/Nier sovyonok/backgrounds/evening/bus_evening.webp"
image ns_bg bus_inside_evening = "mods/Nier sovyonok/backgrounds/evening/bus_people_evening.webp"

image ns_olga previous = im.MatrixColor(im.Composite((900, 1080),
    (0, 0), "images/sprites/normal/mt/mt_2_body.png",
    (0, 0), "images/sprites/normal/mt/mt_2_pioneer.png",
    (0, 0), "images/sprites/normal/mt/mt_2_angry.png",
    (0, 0), "images/sprites/normal/mt/mt_2_panama.png"),
    im.matrix.tint(1.0, 0.83, 0.71) * im.matrix.brightness(-0.04))

transform ns_olga_at_gate:
    xalign 0.28
    yalign 1.0
    zoom 0.9

transform ns_credit_band_in:
    alpha 0.0
    xoffset 24
    easeout 0.35 alpha 1.0 xoffset 0
    pause 2.5
    easein 0.35 alpha 0.0 xoffset -12
    repeat

transform ns_bus_departure:
    xoffset 0
    linear 0.07 xoffset -2
    linear 0.10 xoffset 2
    linear 0.08 xoffset 0
    repeat

screen ns_cinema_bars():
    add Solid("#11130ff0") xsize config.screen_width ysize int(config.screen_height * 0.11)
    add Solid("#11130ff0") yalign 1.0 xsize config.screen_width ysize int(config.screen_height * 0.11)
    add Solid("#d8d2bf") ypos 0.11 xsize config.screen_width ysize 1
    add Solid("#d8d2bf") ypos 0.89 xsize config.screen_width ysize 1

screen ns_prologue_credits():
    # An input-transparent overlay: dialogue and controls remain available.
    modal False
    zorder 20
    default ns_credit_index = 0
    on "show" action Function(nier_reset_credit_reveal)
    $ ns_credit_rows = [("ПРОЛОГ", "Конечная остановка", None), ("ЗВУКИ ИНТЕРФЕЙСА · CC0", "Kenney · Interface Sounds", "https://kenney.nl/assets/interface-sounds"), ("ЗВУК НАЧАЛА · CC0", "Kenney · Sci-fi Sounds", "https://kenney.nl/assets/sci-fi-sounds"), ("МУЗЫКА · ОСТ БЛ", "Sergey Eybog", None), ("ШУМ ПИОНЕРОВ · CC0", "Selector · Freesound", "https://freesound.org/people/Selector/sounds/362865/"), ("ТЕМА МЕНЮ", "Gemini", None), ("ГРАФИКА", "ChatGPT", None), ("ТЕКСТ", "Lebedev Aleksey", None), ("КОД", "Codex", None)]
    $ ns_credit_role, ns_credit_person, ns_credit_url = ns_credit_rows[ns_credit_index]
    frame:
        xalign 0.96
        ypos 0.045
        xanchor 1.0
        yanchor 0.0
        xsize 520
        ysize 104
        padding (24, 16)
        background Frame("mods/Nier sovyonok/ui/panel_hover.webp", 10, 10)
        at ns_credit_band_in
        vbox:
            spacing 7
            yalign 0.5
            text ns_credit_role:
                style "nier_ui_text"
                color "#c0bba7"
                size 16
                kerning 4
                at nier_credit_text_reveal
            if ns_credit_url:
                textbutton ns_credit_person:
                    id "ns_credit_source"
                    style "nier_credit_source"
                    text_style "nier_credit_source_text"
                    action OpenURL(ns_credit_url)
                    at nier_credit_text_reveal
            else:
                text ns_credit_person:
                    style "nier_ui_text"
                    color "#eee7d3"
                    size 29
                    kerning 1
                    at nier_credit_text_reveal
    timer 3.2 repeat True action If(ns_credit_index < len(ns_credit_rows) - 1, [SetScreenVariable("ns_credit_index", ns_credit_index + 1), Function(nier_reset_credit_reveal)], Hide("ns_prologue_credits"))

screen ns_prologue_complete():
    modal True
    use ns_cinema_bars
    vbox:
        align (0.5, 0.5)
        spacing 32
        text "КОНЕЦ ПРОЛОГА" style "nier_ui_text" color "#eee7d3" size 40 kerning 5 xalign 0.5
        text "Продолжение следует" style "nier_ui_text" color "#d8d2bf" size 25 xalign 0.5
        textbutton "Вернуться в меню":
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            xalign 0.5
            action Return()
    key "game_menu" action Return()


image ns_olga surprised = im.MatrixColor(im.Composite((900, 1080),
    (0, 0), "images/sprites/normal/mt/mt_2_body.png",
    (0, 0), "images/sprites/normal/mt/mt_2_pioneer.png",
    (0, 0), "images/sprites/normal/mt/mt_2_shocked.png",
    (0, 0), "images/sprites/normal/mt/mt_2_panama.png"),
    im.matrix.tint(1.0, 0.83, 0.71) * im.matrix.brightness(-0.04))


label ns_prologue:
    $ nier_enter_interface()
    window hide
    play nier_intro ns_ui_start
    scene black
    $ renpy.with_statement(Dissolve(0.8), always=True)
    play music ns_music_memories fadein 2.0 volume ns_music_gain
    scene ns_bg bus_stop_evening
    $ renpy.with_statement(Dissolve(1.0), always=True)
    show screen ns_prologue_credits
    play ambience "sound/ambiences/ext_road_evening.ogg" fadein 1.5 volume ns_ambience_gain
    play nier_crowd ns_pioneer_chatter fadein 2.0 volume 0.16
    window show
    "Предыдущая смена."
    "День седьмой."
    "Вечер."
    "Солнце медленно опускалось за деревья и заливало асфальт оранжевым светом."
    "Перед воротами лагеря стоял старый добрый автобус — тот самый, с которого вся эта чертовщина когда-то началась."
    "Я стоял перед его открытыми дверями и смотрел на потрёпанную табличку с номером 410."
    "Семь дней."
    "Семь."
    "Грёбаных."
    "Дней."
    "Снова."
    "Казалось бы, обычная пионерская смена: зарядка, столовая, кружки, дискотеки и коллективное перевоспитание отдельно взятого Семёна Персунова."
    "Вот только я уже проходил через всё это."
    "И не один раз."
    "Интересно, сколько вообще смен я здесь пережил?"
    "Первый раз я считал дни."
    "Потом недели."
    "Потом циклы."
    "А потом обнаружил, что существуют вещи куда приятнее подсчётов."
    "Например, не считать."
    ns_olga_previous "Семён!"
    ns_olga_previous "Ты там уснул, что ли?"
    show ns_olga previous at ns_olga_at_gate
    $ renpy.with_statement(Dissolve(0.4), always=True)
    "Ольга Дмитриевна стояла у калитки, уперев руки в бока."
    ns_semyon "Да нет, просто любуюсь автобусом."
    ns_olga_previous "Ты его уже полчаса разглядываешь!"
    ns_semyon "Между прочим, историческая техника."
    ns_semyon "Ещё немного — и его можно будет сдавать в музей."
    ns_semyon "Вместе со мной."
    ns_olga_previous "Иди уже!"
    "Какая заботливая женщина."
    "Даже в последний день стремится куда-нибудь меня отправить."
    "Я поставил ногу на ступеньку."
    ns_semyon "Ольга Дмитриевна!"
    ns_olga_previous "Что ещё?!"
    ns_semyon "А если я опять вернусь?"
    show ns_olga surprised at ns_olga_at_gate
    $ renpy.with_statement(Dissolve(0.25), always=True)
    "Она посмотрела на меня так, словно услышала самый идиотский вопрос за всю педагогическую карьеру."
    show ns_olga previous at ns_olga_at_gate
    $ renpy.with_statement(Dissolve(0.25), always=True)
    ns_olga_previous "Тогда будешь дежурить по столовой!"
    ns_semyon "Убедили."
    ns_semyon "Больше не вернусь."
    hide ns_olga
    $ renpy.with_statement(Dissolve(0.3), always=True)
    play music ns_music_farewell fadeout 1.5 fadein 2.0 volume ns_music_gain
    scene ns_bg bus_inside_evening
    $ renpy.with_statement(Dissolve(0.8), always=True)
    stop ambience fadeout 0.8
    play nier_crowd ns_pioneer_chatter fadeout 0.5 fadein 0.8 volume 0.22
    "Автобус встретил меня привычным запахом старой обивки, нагретого пластика и бензина."
    "Я прошёл мимо чужих сумок, сел у окна, закинул руки за голову и посмотрел на ворота."
    "СОВЁНОК."
    "Ну всё."
    "Достаточно."
    "Я честно отработал смену."
    "Не умер."
    "Почти не умер."
    "Никого не убил, хотя на третий день очень хотелось."
    play sound "sound/sfx/bus_out.ogg" volume ns_bus_effect_gain
    show ns_bg bus_inside_evening at ns_bus_departure
    $ renpy.with_statement(Dissolve(.55), always=True)
    stop nier_crowd fadeout 3.0
    play ambience "sound/sfx/bus_loop.ogg" fadeout 1.0 fadein 1.5 volume ns_ambience_gain
    "Двигатель взревел."
    "Автобус дёрнулся и начал разворачиваться."
    "Ворота поплыли за стеклом."
    ns_semyon "Прощай, Совёнок."
    "За окном мелькнули деревья."
    "В этот раз точно домой."
    "Я прикрыл глаза, и сон пришёл быстро."
    window hide
    hide screen ns_prologue_credits
    stop sound fadeout 1.0
    stop nier_crowd fadeout 1.0
    stop music fadeout 3.0
    stop ambience fadeout 3.0
    scene black
    $ renpy.with_statement(Dissolve(2.5), always=True)
    jump ns_prologue_after

label ns_prologue_after:
    # Scene 1 can be added later under this label without changing the prologue.
    if renpy.has_label("ns_scene_1"):
        jump expression "ns_scene_1"
    call screen ns_prologue_complete
    jump nier_sovyonok_menu
