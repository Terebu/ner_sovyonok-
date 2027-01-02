# -*- coding: utf-8 -*-

init 40 python:
    def ns_gallery_bg_title(key):
        places = {
            "aidpost": "Медпункт", "beach": "Пляж", "boathouse": "Пристань",
            "camp_entrance": "Ворота лагеря", "clubs_male": "Кружок кибернетики",
            "clubs": "Клубы", "dining_hall_near": "У столовой",
            "dining_hall_people": "Столовая", "dining_hall": "Столовая",
            "house_of_mt": "Домик вожатой", "house_of_un": "Жилой домик",
            "houses": "Жилые домики", "library": "Библиотека",
            "musclub": "Музыкальный клуб", "playground": "Спортплощадка",
            "square": "Площадь", "stage_normal": "Сцена", "bus_people": "Салон автобуса",
            "bus": "Автобус", "path": "Лесная тропа", "forest": "Лес",
        }
        title = key
        for place in sorted(places, key=len, reverse=True):
            if place in key:
                title = places[place]
                break
        when = ("вечер" if "sunset" in key else "ночь" if "night" in key
                else "день" if "day" in key else "")
        return title + (" · " + when if when else "")

    ns_gallery_static_keys = sorted(set(ns_v33_assets["backgrounds_original"]) |
                                    set(ns_d1_bg_files.values()) |
                                    set(ns_v611_backgrounds.values()))
    ns_gallery_static_keys = [key for key in ns_gallery_static_keys if renpy.loadable("images/bg/" + key + ".jpg")]
    ns_background_gallery_items = {
        "static": [(ns_gallery_bg_title(key), "images/bg/" + key + ".jpg")
                   for key in ns_gallery_static_keys if renpy.loadable("images/bg/" + key + ".jpg")],
    }
    ns_evening_titles = {
        "ext_bus_sunset": u"Автобус · вечер",
        "int_bus_people_sunset": u"Салон с пионерами · вечер",
        "int_bus_window_sunset": u"У окна автобуса · вечер",
        "int_cabin_sunset": u"Жилой домик · вечер",
        "int_aidpost_sunset": u"Медпункт внутри · вечер",
        "int_library_sunset": u"Библиотека внутри · вечер",
        "ext_fountain_sunset": u"Питьевой фонтанчик · вечер",
        "ext_washstand_sunset": u"Умывальники · вечер",
        "ext_forest_dense_sunset": u"Густой лес · вечер",
        "ext_path_sunset": u"Лесная дорожка · вечер",
        "ext_forest_clearing_sunset": u"Лесная поляна · вечер",
        "ext_boathouse_sunset": u"Пристань · вечер",
    }
    ns_background_gallery_items["static"].extend(
        (ns_evening_titles[key], path) for key, path in sorted(ns_evening_background_files.items()))

screen ns_background_gallery():
    modal True
    zorder 350
    default category = "static"
    default picture = 0
    default music_preview = None
    default fullscreen = False
    default sprite_character = 0
    default sprite_outfit = 0
    default sprite_pose = 0
    default sprite_emotion = 0
    default sprite_calm = False
    default sprite_close = False
    $ menu_audio = Function(renpy.music.play, nier_menu_music, channel="music", loop=True, fadeout=.35, fadein=.45, relative_volume=ns_edition_menu_gain, if_changed=True)
    $ end_preview = [menu_audio, SetScreenVariable("music_preview", None)] if music_preview else []
    $ entries = ns_cg_gallery_items if category == "scenes" else ns_background_gallery_items["static"]
    $ current = entries[picture]
    $ page_start = (picture // 6) * 6
    $ previous_page = page_start - 6
    $ next_page = page_start + 6

    if fullscreen:
        if category == "scenes":
            use ns_cg_preview(current[1], (config.screen_width, config.screen_height))
        else:
            add current[1]:
                pos (0, 0)
                anchor (0, 0)
                xysize (config.screen_width, config.screen_height)
        hbox:
            align (0.5, 0.97)
            spacing 14
            textbutton "‹":
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                sensitive len(entries) > 1
                action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture - 1) % len(entries))]
            textbutton "Вернуться в галерею":
                id "gallery_restore"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("fullscreen", False)]
            textbutton "›":
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                sensitive len(entries) > 1
                action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture + 1) % len(entries))]
        key "game_menu" action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("fullscreen", False)]
    else:
        add Solid("#d8d2bfff")
        add "mods/Nier sovyonok/ui/signal_grid.webp":
            xysize (config.screen_width, config.screen_height)
            alpha 0.15
        text ("АРХИВ / СПРАЙТЫ" if category == "sprites" else "АРХИВ / СЦЕНЫ" if category == "scenes" else "АРХИВ / МУЗЫКА" if category == "music" else "АРХИВ / ФОНЫ"):
            style "nier_ui_text"
            xpos 0.045
            ypos 0.045
            size 40
            kerning 4
        hbox:
            xpos 0.045
            ypos 0.115
            spacing 14
            textbutton "Обычные":
                id "gallery_static"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                selected category == "static"
                action [Function(renpy.transition, Dissolve(.35), always=True), end_preview + [SetScreenVariable("category", "static"), SetScreenVariable("picture", 0)]]
            textbutton "Спрайты":
                id "gallery_sprites"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                selected category == "sprites"
                action [Function(renpy.transition, Dissolve(.35), always=True), end_preview + [SetScreenVariable("category", "sprites"), SetScreenVariable("picture", 0)]]
            textbutton "CG / Сцены":
                id "gallery_scenes"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                selected category == "scenes"
                action [Function(renpy.transition, Dissolve(.35), always=True), end_preview + [SetScreenVariable("category", "scenes"), SetScreenVariable("picture", 0)]]
            textbutton "Музыка":
                id "gallery_music"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                selected category == "music"
                action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("category", "music")]
        if category == "music":
            viewport:
                xpos .045
                ypos .22
                xsize int(config.screen_width * .91)
                ysize int(config.screen_height * .65)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    for title, artist, source, license_name, terms, track_id in ns611_ost_credits:
                        hbox:
                            spacing 12
                            textbutton title:
                                id ("gallery_track_" + track_id)
                                style "nier_ui_button"
                                text_style "nier_ui_button_text"
                                text_xalign 0.0
                                xsize 640
                                selected music_preview == track_id
                                action [Function(renpy.music.play, ns611_ost_path + track_id + ".ogg", channel="music", loop=True, fadeout=.35, fadein=.35, relative_volume=ns_v611_music_gains.get(track_id, .60), if_changed=True), SetScreenVariable("music_preview", track_id)]
                            textbutton ("Источник ↗" if source else "Материал автора"):
                                id ("gallery_source_" + track_id)
                                style "nier_ui_button"
                                text_style "nier_ui_button_text"
                                action (OpenURL(source) if source else NullAction())
            textbutton "Вернуть музыку меню":
                id "gallery_music_stop"
                xpos .045
                yalign .965
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                sensitive music_preview is not None
                action end_preview
        elif category == "sprites":
            use ns_sprite_preview(sprite_character, sprite_pose, sprite_emotion, sprite_calm, sprite_close, sprite_outfit)
        else:
            vbox:
                xpos .045
                ypos .215
                xsize int(config.screen_width * .245)
                spacing 10
                for index, entry in enumerate(entries[page_start:next_page], page_start):
                    textbutton entry[0]:
                        id ("gallery_entry_%d" % index)
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        text_size 21
                        text_xalign 0.0
                        xsize int(config.screen_width * .235)
                        padding (18, 13)
                        selected picture == index
                        action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", index)]
            hbox:
                xpos .045
                ypos .865
                spacing 12
                textbutton "‹ Список":
                    id "gallery_prev_page"
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    text_size 21
                    action ([Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", previous_page)] if previous_page >= 0 else None)
                textbutton "Список ›":
                    id "gallery_next_page"
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    text_size 21
                    action ([Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", next_page)] if next_page < len(entries) else None)
            add Solid("#45483f"):
                xpos .318
                ypos .211
                xysize (int(config.screen_width * .639), int(config.screen_height * .639))
            fixed:
                xpos .32
                ypos .215
                xysize (int(config.screen_width * .635), int(config.screen_height * .635))
                if category == "scenes":
                    use ns_cg_preview(current[1], (int(config.screen_width * .635), int(config.screen_height * .635)))
                else:
                    add current[1]:
                        xysize (int(config.screen_width * .635), int(config.screen_height * .635))
            text current[0]:
                style "nier_ui_text"
                xpos .32
                ypos .865
                size 24
            text (("Сцены · " if category == "scenes" else "") + "%d / %d" % (picture + 1, len(entries))):
                style "nier_ui_text"
                xpos .045
                ypos .81
                size 23
            hbox:
                xpos .32
                yalign .965
                spacing 12
                textbutton "‹":
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    sensitive len(entries) > 1
                    action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture - 1) % len(entries))]
                textbutton "На весь экран":
                    id "gallery_fullscreen"
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("fullscreen", True)]
                textbutton "›":
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    sensitive len(entries) > 1
                    action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture + 1) % len(entries))]
        textbutton "В меню":
            id "gallery_close"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            xalign .955
            yalign .965
            action end_preview + [Hide("ns_background_gallery")]
        key "game_menu" action end_preview + [Hide("ns_background_gallery")]

    if category in ("static", "scenes"):
        key "K_LEFT" action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture - 1) % len(entries))]
        key "K_RIGHT" action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("picture", (picture + 1) % len(entries))]
