# -*- coding: utf-8 -*-

init python:
    # Title, author, license, source, category.
    ns_v33_credits = [
        ("Bus door closing and bus leaving 10 (первые 3 секунды)", "drrumi", "CC0 1.0", "https://freesound.org/people/drrumi/sounds/837921/", "Дверь автобуса"),
        ("bus_idle / bus_interior_moving / ikarus_open_doors", "Soviet Games / авторы звуков БЛ", "CC BY-NC-SA 4.0 (ресурсы БЛ)", "https://store.steampowered.com/app/331470/Everlasting_Summer/", "Автобус оригинального БЛ"),
        ("The Unremembered Hours", "ASNAM", "Предоставлено автором проекта", None, "Главная тема меню"),
        ("Page turned", "Beussa", "CC0 1.0", "https://freesound.org/people/Beussa/sounds/749880/", "Новый звук"),
        ("Shuffling Playing Cards.wav", "pwausc1", "CC0 1.0", "https://freesound.org/people/pwausc1/sounds/118265/", "Новый звук"),
        ("Interface Sounds", "Kenney", "CC0 1.0", "https://kenney.nl/assets/interface-sounds", "Звуки интерфейса"),
        ("Sci-fi Sounds", "Kenney", "CC0 1.0", "https://kenney.nl/assets/sci-fi-sounds", "Заставка"),
        ("A large crowd of people talking", "Selector", "CC0 1.0", "https://freesound.org/people/Selector/sounds/362865/", "Гул пионеров"),
        ("Бесконечное лето", "Soviet Games / авторы оригинальных фонов и звуков", "CC BY-NC-SA 4.0 (ресурсы БЛ)", "https://store.steampowered.com/app/331470/Everlasting_Summer/", "Оригинальные фоны и окружение"),
        ("DejaVu Sans", "DejaVu Fonts / Bitstream Vera", "Лицензии DejaVu и Bitstream Vera", "https://dejavu-fonts.github.io/", "Шрифт"),
        ("NieR:Automata", "PlatinumGames / Square Enix", "", "https://store.steampowered.com/app/524220/NieRAutomata/", "Персонажи и вселенная"),
        ("Анимированная пристань", "Материалы автора мода", "", None, "Графика и исходная анимация"),
        ("Park ambiences — Birds / River", "Thimras", "CC0 1.0", "https://opengameart.org/content/park-ambiences", "Окружение"),
        ("Берег, пристань и лес", "Soviet Games / авторы звуков БЛ", "CC BY-NC-SA 4.0 (ресурсы БЛ)", "https://store.steampowered.com/app/331470/Everlasting_Summer/", "Окружение оригинальной игры"),
        ("Радиоклуб, кран, радио, мебель и двери", "Soviet Games / авторы звуков БЛ", "CC BY-NC-SA 4.0 (ресурсы БЛ)", "https://store.steampowered.com/app/331470/Everlasting_Summer/", "Бытовые эффекты оригинальной игры"),
        ("Струна гитары, всплеск, ветки, остывающий мотор", "Soviet Games / авторы звуков БЛ", "CC BY-NC-SA 4.0 (ресурсы БЛ)", "https://store.steampowered.com/app/331470/Everlasting_Summer/", "Эффекты; тихие петли адаптированы для мода"),
    ]

screen ns_v33_credits_screen():
    modal True
    zorder 300
    add Solid("#d8d2bffa")
    text "CREDITS":
        style "nier_ui_text"
        xpos 0.075
        ypos 0.065
        size 44
        kerning 5
    textbutton "Музыка":
        id "credits_ost"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        xalign 0.92
        yalign 0.065
        action Show("ns611_ost_credits_screen")
    default credit_page = 0
    $ page_count = (len(ns_v33_credits) + 2) // 3
    vbox:
        xpos 0.075
        ypos 0.16
        xsize int(config.screen_width * 0.85)
        spacing 18
        text "Сценарий — Lebedev Aleksey\nКод и постановка сборки — Codex\nГрафика, спрайты и логотип — ChatGPT / материалы автора\nВидео меню — Gemini\nГлавная тема — The Unremembered Hours / ASNAM":
            style "nier_ui_text"
            size 22
        text "Источники и авторы":
            style "nier_ui_text"
            size 28
        for index, (title, author, license_name, source, kind) in enumerate(ns_v33_credits[credit_page * 3:(credit_page + 1) * 3], credit_page * 3):
            vbox:
                spacing 5
                text (kind + " · " + title):
                    style "nier_ui_text"
                    size 24
                text (author + (" · " + license_name if license_name else "")):
                    style "nier_ui_text"
                    size 20
                if source:
                    textbutton "Источник ↗":
                        id ("credits_source_%d" % index)
                        action (OpenURL(source) if source else NullAction())
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        text_size 20
                        padding (12, 6)
                if license_name == "CC0 1.0":
                    textbutton "Лицензия CC0 1.0 ↗":
                        id ("credits_license_%d" % index)
                        action OpenURL("https://creativecommons.org/publicdomain/zero/1.0/")
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        text_size 20
                        padding (12, 6)
                elif license_name.startswith("CC BY-NC-SA 4.0"):
                    textbutton "Лицензия CC BY-NC-SA 4.0 ↗":
                        id ("credits_license_%d" % index)
                        action OpenURL("https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ru")
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        text_size 20
                        padding (12, 6)
    hbox:
        xpos 0.075
        yalign 0.93
        spacing 24
        textbutton "‹":
            id "credits_previous"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action (SetScreenVariable("credit_page", credit_page - 1) if credit_page > 0 else None)
        text ("%d / %d" % (credit_page + 1, page_count)):
            style "nier_ui_text"
            yalign 0.5
        textbutton "›":
            id "credits_next"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action (SetScreenVariable("credit_page", credit_page + 1) if credit_page + 1 < page_count else None)
    textbutton "Назад":
        id "credits_close"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        xalign 0.92
        yalign 0.93
        action Hide("ns_v33_credits_screen")
    key "game_menu" action Hide("ns_v33_credits_screen")

screen ns611_ost_credits_screen():
    modal True
    zorder 310
    default ost_page = 0
    $ ost_page_count = (len(ns611_ost_credits) + 3) // 4
    add Solid("#d8d2bf")
    vbox:
        xpos 0.075
        ypos 0.065
        spacing 18
        text "МУЗЫКА":
            style "nier_ui_text"
            size 44
        text "Музыкальные источники и лицензии":
            style "nier_ui_text"
            size 22
        for title, artist, link, license_name, terms, _track_id in ns611_ost_credits[ost_page * 4:(ost_page + 1) * 4]:
            vbox:
                spacing 4
                text (title + " · " + artist):
                    style "nier_ui_text"
                    size 26
                hbox:
                    spacing 12
                    textbutton "Источник ↗":
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        action (OpenURL(link) if link else NullAction())
                    textbutton (license_name + " ↗"):
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        action (OpenURL(terms) if terms and terms.startswith("http") else NullAction())
    hbox:
        xpos 0.075
        yalign 0.93
        spacing 24
        textbutton "‹":
            id "ost_credits_previous"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action (SetScreenVariable("ost_page", ost_page - 1) if ost_page > 0 else None)
        text ("%d / %d" % (ost_page + 1, ost_page_count)):
            style "nier_ui_text"
            yalign 0.5
        textbutton "›":
            id "ost_credits_next"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action (SetScreenVariable("ost_page", ost_page + 1) if ost_page + 1 < ost_page_count else None)
    textbutton "Назад":
        id "ost_credits_close"
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        xalign 0.92
        yalign 0.93
        action Hide("ns611_ost_credits_screen")
    key "game_menu" action Hide("ns611_ost_credits_screen")
