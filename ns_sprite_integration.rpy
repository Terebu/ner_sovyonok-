# -*- coding: utf-8 -*-

init 20 python:
    ns_sprite_characters = (
        ("2b", "2B"), ("9s", "9S"), ("a2", "A2"), ("6o", "6O"),
        ("21o", "21O"), ("commander_white", "Белая"),
        ("devola", "Девола"), ("popola", "Попола"),
    )
    ns_sprite_story_cast = {
        "b2": "2b", "n9": "9s", "a2": "a2", "o6": "6o",
        "o21": "21o", "white": "commander_white", "dev": "devola", "pop": "popola",
    }
    ns_sprite_story_emotion_aliases = {("popola", "smile"): "gentle_smile"}

    def ns_sprite_tag(who, pose, emotion, calm=False):
        return "ns_%s %s %s%s" % (who, pose, emotion, " calm" if calm else "")

    def ns_sprite_story_tags(person, mood):
        who = ns_sprite_story_cast.get(person)
        if who is None:
            return None
        poses = dict(ns_sprite_catalog.get(who, ()))
        pose, emotion = "idle", mood
        for candidate in sorted(poses, key=len, reverse=True):
            if mood.startswith(candidate + "_"):
                pose, emotion = candidate, mood[len(candidate) + 1:]
                break
        emotion = ns_sprite_story_emotion_aliases.get((who, emotion), emotion)
        if emotion in poses.get(pose, ()):
            return ns_sprite_tag(who, pose, emotion), ns_sprite_tag(who, pose, emotion, True)
        return None

    # Keep the same image tags for saves, staging, and dissolves. The static
    # registration from ns_v33_runtime remains available for unmatched art.
    for ns_anim_key in ns_v33_assets["sprites"]:
        ns_anim_person, ns_anim_mood = ns_anim_key.split(" ", 1)
        ns_anim_tags = ns_sprite_story_tags(ns_anim_person, ns_anim_mood)
        if ns_anim_tags:
            ns_anim_wind, ns_anim_calm = ns_anim_tags
            renpy.image("ns_d1_" + ns_v33_cast_map[ns_anim_person] + " v33_" + ns_anim_mood,
                ConditionSwitch(
                    "ns_v33_background and ns_v33_background.startswith('ext_')", ns_anim_wind,
                    "True", ns_anim_calm, predict_all=False))

    # Expose all supplied animated poses to the public stage API without
    # replacing any existing, artist-approved story registration.
    for ns_catalog_short, ns_catalog_who in ns_sprite_story_cast.items():
        for ns_catalog_pose, ns_catalog_emotions in ns_sprite_catalog.get(ns_catalog_who, ()):
            for ns_catalog_emotion in ns_catalog_emotions:
                ns_catalog_image = "ns_d1_" + ns_v33_cast_map[ns_catalog_short] + " v33_" + ns_catalog_pose + "_" + ns_catalog_emotion
                if not renpy.has_image(ns_catalog_image, exact=True):
                    renpy.image(ns_catalog_image, ConditionSwitch(
                        "ns_v33_background and ns_v33_background.startswith('ext_')", ns_sprite_tag(ns_catalog_who,ns_catalog_pose,ns_catalog_emotion),
                        "True", ns_sprite_tag(ns_catalog_who,ns_catalog_pose,ns_catalog_emotion,True), predict_all=False))

screen ns_sprite_preview(character_index, pose_index, emotion_index, calm, close, outfit_index=0):
    $ who, character_name = ns_sprite_characters[character_index]
    $ original = who.startswith("original_")
    if original:
        $ original_images = ns_gallery_original_images[who]
        $ poses = (("Пионерская форма", tuple(entry[0] for entry in original_images)),)
        $ pose, emotions = poses[pose_index]
        $ emotion = emotions[emotion_index]
        $ sprite = original_images[emotion_index][1]
    else:
        $ costume_key = ns_gallery_costume_keys[who]
        $ outfit = ("pioneer", "automata", "legacy")[outfit_index]
        $ poses = ns_sprite_catalog[who] if outfit == "legacy" else ns_gallery_costume_catalog[(costume_key, outfit)]
        $ pose, emotions = poses[pose_index]
        $ emotion = emotions[emotion_index]
        $ sprite = ns_sprite_tag(who, pose, emotion, calm) if outfit == "legacy" else ns_edition_costumes[(costume_key, outfit, pose, emotion)]
    $ sprite_h = 1080.0 if original else 1680.0
    $ close_h = 600 if original else 770
    $ close_w = 900 if original else 945
    $ preview_w = int(config.screen_width * .635)
    $ preview_h = int(config.screen_height * .635)

    fixed:
        xpos .32
        ypos .215
        xysize (preview_w, preview_h)
        add Solid("#b6b1a1")
        add "mods/Nier sovyonok/ui/signal_grid.webp":
            xysize (preview_w, preview_h)
            alpha .22
        if close:
            add Transform(sprite, crop=(0, 0, close_w, close_h), zoom=(preview_h - 12) / float(close_h)):
                xalign .5
                yalign 1.0
        else:
            add sprite:
                zoom (preview_h - 24) / sprite_h
                xalign .5
                yalign .97

    vbox:
        xpos .045
        ypos .215
        spacing 12
        use ns_sprite_preview_selector("Персонаж", character_name, "sprite_character",
            character_index, len(ns_sprite_characters),
            [SetScreenVariable("sprite_outfit", 0), SetScreenVariable("sprite_pose", 0), SetScreenVariable("sprite_emotion", 0)])
        if not original:
            use ns_sprite_preview_selector("Костюм", ("Пионерская форма", "Оригинальный костюм", "Прежний набор")[outfit_index], "sprite_outfit", outfit_index, 3,
                [SetScreenVariable("sprite_pose", 0), SetScreenVariable("sprite_emotion", 0)])
        use ns_sprite_preview_selector("Поза", pose, "sprite_pose",
            pose_index, len(poses), [SetScreenVariable("sprite_emotion", 0)])
        use ns_sprite_preview_selector("Эмоция", emotion, "sprite_emotion",
            emotion_index, len(emotions), [])

        if ns_graphics_sprite_animation_available and not original and outfit_index == 2:
            textbutton ("Ветер: выкл." if calm else "Ветер: вкл."):
                id "sprite_wind"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("sprite_calm", not calm)]
        if ns_graphics_sprite_animation_available:
            textbutton ("Анимация: выкл." if persistent.ns_sprite_reduce_fx else "Анимация: вкл."):
                id "sprite_animation"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                text_size 23
                action [Function(renpy.transition, Dissolve(.35), always=True), ToggleField(persistent, "ns_sprite_reduce_fx"), Function(renpy.save_persistent)]
        else:
            text "Статичные спрайты":
                style "nier_ui_text"
                size 23
        textbutton ("Полный рост" if close else "Крупный план"):
            id "sprite_zoom"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            text_size 23
            action [Function(renpy.transition, Dissolve(.35), always=True), SetScreenVariable("sprite_close", not close)]

screen ns_sprite_preview_selector(label, value, field, index, count, reset):
    vbox:
        spacing 4
        text label:
            style "nier_ui_text"
            size 20
        hbox:
            spacing 10
            textbutton "‹":
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                padding (14, 8)
                action [Function(renpy.transition, Dissolve(.35), always=True), [SetScreenVariable(field, (index - 1) % count)] + reset]
            text value:
                style "nier_ui_text"
                xminimum 225
                xalign .5
                yalign .5
                size 23
            textbutton "›":
                id (field + "_next")
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                padding (14, 8)
                action [Function(renpy.transition, Dissolve(.35), always=True), [SetScreenVariable(field, (index + 1) % count)] + reset]
