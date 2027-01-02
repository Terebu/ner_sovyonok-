# -*- coding: utf-8 -*-

default nier_ui_active = False
default nier_previous_game_menu = None
default nier_previous_mouse = "default"

init 990 python:
    # Register assets once; select the mod cursor through the saved store state.
    if config.mouse is None:
        config.mouse = {}
    config.mouse["nier_pointer"] = [("mods/Nier sovyonok/ui/cursor.webp", 8, 8)]
    config.mouse["nier_link"] = [("mods/Nier sovyonok/ui/cursor_hover.webp", 8, 8)]

    def nier_sync_interface():
        active = getattr(store, "nier_ui_active", False) and not getattr(store, "main_menu", False)
        if not active:
            store.ns_studio_intro_seen = False
        nier_sync_audio(active)
        variants = [v for v in config.variants if v != "nier_sovyonok"]
        if active:
            variants.insert(0, "nier_sovyonok")
            store.default_mouse = "nier_pointer"
        elif getattr(store, "default_mouse", None) == "nier_pointer":
            store.default_mouse = store.nier_previous_mouse
        config.variants = variants

    def nier_enter_interface():
        if not store.nier_ui_active:
            store.nier_previous_game_menu = store._game_menu_screen
            store.nier_previous_mouse = getattr(store, "default_mouse", "default")
        store.nier_ui_active = True
        store._game_menu_screen = "nier_pause"
        nier_sync_interface()

    def nier_leave_interface():
        store.nier_ui_active = False
        store._game_menu_screen = store.nier_previous_game_menu
        nier_sync_interface()

    def nier_prepare_say():
        current = renpy.display.screen.current_screen()
        # Never mutate the dictionaries owned by the original Character.
        current.widget_properties = dict(current.widget_properties)
        for widget_id in ("window", "who", "what"):
            current.widget_properties[widget_id] = {}

    def nier_after_load_interface():
        if getattr(store, "nier_ui_active", False) and not getattr(store, "main_menu", False):
            if not NierAudioScope.previous:
                NierAudioScope.previous.update(NierAudioScope.outside_mixers)
            if not NierAudioScope.previous_volumes:
                NierAudioScope.previous_volumes.update(NierAudioScope.outside_volumes)
        nier_sync_interface()
        if getattr(store, "nier_ui_active", False) and not getattr(store, "main_menu", False):
            ns_restore_audio()

    # Re-select after loading, rollback, or returning to the base game's menu.
    config.interact_callbacks.append(nier_sync_interface)
    config.after_load_callbacks.append(nier_after_load_interface)

style nier_ui_text is default:
    font "DejaVuSans.ttf"
    size 28
    color "#45483f"
    outlines []
    kerning 1

style nier_ui_button is button:
    hover_sound ns_ui_hover
    activate_sound ns_ui_click
    background Frame("mods/Nier sovyonok/ui/panel.webp", 10, 10)
    hover_background Frame("mods/Nier sovyonok/ui/panel_hover.webp", 10, 10)
    selected_background Frame("mods/Nier sovyonok/ui/panel_hover.webp", 10, 10)
    insensitive_background Frame("mods/Nier sovyonok/ui/panel.webp", 10, 10)
    padding (24, 14)
    mouse "nier_link"

style nier_ui_button_text is nier_ui_text:
    hover_color "#eee7d3"
    selected_color "#eee7d3"
    insensitive_color "#898b7e"
    xalign 0.5
    yalign 0.5

style nier_quick_button is nier_ui_button:
    padding (16, 9)

style nier_quick_button_text is nier_ui_button_text:
    size 20

style nier_dialogue is nier_ui_text:
    size 30
    line_spacing 8
    slow_cps True

style nier_credit_source is button:
    background None
    hover_background None
    padding (0, 0)
    mouse "nier_link"
    hover_sound ns_ui_hover
    activate_sound ns_ui_click

style nier_credit_source_text is nier_ui_text:
    color "#eee7d3"
    hover_color "#ffc65c"
    underline True
    size 27
    kerning 1

transform nier_continue_pulse:
    alpha 0.35
    linear 0.8 alpha 1.0
    linear 0.8 alpha 0.35
    repeat

screen nier_quick_menu():
    hbox:
        xalign 0.925
        yalign 1.0
        yoffset -8
        spacing 8
        style_prefix ("nier_quick_touch" if renpy.variant("touch") else "nier_quick")
        textbutton "Назад" action Rollback()
        textbutton "Пропуск" action Skip() alternate Skip(fast=True, confirm=True)
        textbutton "Авто" action Preference("auto-forward", "toggle")
        textbutton "Сохранить" action ShowMenu("nier_slots", mode="save")
        textbutton "Загрузить" action ShowMenu("nier_slots", mode="load")
        textbutton "Меню" action ShowMenu("nier_pause")

screen say(who, what, side_image=None, two_window=False):
    variant "nier_sovyonok"
    # Characters may carry the base game's absolute positions and text colors.
    # Keep Ren'Py's required widget IDs while letting this screen own its layout.
    $ nier_prepare_say()
    # Query the actual screen instead of a saved flag: rollback/load and
    # every present or future menu share the same visibility rule.
    if not renpy.get_screen("choice"):
        window:
            id "window"
            background Transform(Frame("mods/Nier sovyonok/ui/panel.webp", 10, 10), alpha=.80)
            xpos 0.075
            ypos 0.765
            xanchor 0.0
            yanchor 0.0
            xsize int(config.screen_width * 0.85)
            ysize int(config.screen_height * 0.18)
            padding (42, 29)
            text what:
                id "what"
                style "nier_dialogue"
                size (25 if len(what) > 270 else 30)
                color "#252820"
                outlines [(1, "#e9e3cd90", 0, 0)]
                slow_cps (_preferences.text_cps or 42)
                xpos 0
                ypos 0
                xanchor 0.0
                yanchor 0.0
                at nier_typed_text_reveal

        if who:
            frame:
                background Frame("mods/Nier sovyonok/ui/panel_hover.webp", 10, 10)
                xpos 0.075
                xanchor 0.0
                yanchor 1.0
                ypos 0.757
                xminimum 260
                padding (30, 12)
                if who == ns_unknown_name:
                    # Keep the engine's required who widget without exposing a name.
                    fixed:
                        xysize (200, 34)
                        text "" id "who" size 27
                        add DynamicDisplayable(ns_unknown_name_frame)
                else:
                    text who:
                        id "who"
                        style "nier_ui_text"
                        color "#eee7d3"
                        size 27
                        at nier_speech_text_reveal

        add Solid("#45483f"):
            xpos 0.902
            ypos 0.916
            xysize (9, 9)
            rotate 45
            at nier_continue_pulse
        use nier_quick_menu

screen choice(items):
    variant "nier_sovyonok"
    modal True
    vbox:
        align (0.5, 0.48)
        spacing 24
        # Ren'Py represents menu questions as non-actionable items. They are
        # headings, never disabled answer buttons.
        for item in items:
            if item.action is None:
                frame:
                    background Solid("#30342ded")
                    xsize int(config.screen_width * 0.60)
                    padding (32, 22)
                    xalign 0.5
                    vbox:
                        xfill True
                        spacing 10
                        text item.caption:
                            style "nier_ui_text"
                            color "#eee7d3"
                            size 34
                            text_align 0.5
                            xalign 0.5
                            xmaximum int(config.screen_width * 0.56)
                        add Solid("#c7c1ac"):
                            xsize 90
                            ysize 2
                            xalign 0.5
        vbox:
            xalign 0.5
            spacing 14
            for item in items:
                if item.action is not None:
                    textbutton item.caption:
                        action item.action
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        xsize int(config.screen_width * 0.52)
                        yminimum 72
    use nier_quick_menu

# Native game-menu contexts retain save/load and keyboard/controller behavior.
screen nier_menu_shell(title):
    add Solid("#d8d2bff5")
    # Fine grid, quiet enough to preserve legibility.
    for x in range(0, config.screen_width, 64):
        add Solid("#45483f0a") xpos x xsize 1 ysize config.screen_height
    for y in range(0, config.screen_height, 64):
        add Solid("#45483f0a") ypos y ysize 1 xsize config.screen_width
    text title:
        style "nier_ui_text"
        size 44
        kerning 5
        xpos 0.075
        ypos 0.08
    add Solid("#45483f") xpos 0.075 ypos 0.16 xsize int(config.screen_width * 0.85) ysize 2
    text "◆  NieR: Совёнок / SYSTEM":
        style "nier_ui_text"
        size 17
        xpos 0.075
        ypos 0.94
    textbutton "Вернуться":
        style "nier_ui_button"
        text_style "nier_ui_button_text"
        xalign 0.925
        yalign 0.95
        action Return()

screen nier_pause():
    tag menu
    use nier_menu_shell("СИСТЕМА")
    vbox:
        align (0.5, 0.51)
        spacing 16
        style_prefix "nier_ui"
        textbutton "Продолжить" action Return() xsize 600
        textbutton "Сохранить" action ShowMenu("nier_slots", mode="save") xsize 600
        textbutton "Загрузить" action ShowMenu("nier_slots", mode="load") xsize 600
        textbutton "Настройки" action ShowMenu("nier_settings") xsize 600
        textbutton "Графика" id "nier_pause_graphics" action Show("nier_graphics") xsize 600
        textbutton "Главное меню" action MainMenu() xsize 600
    key "game_menu" action Return()

screen nier_slots(mode="save"):
    # Same native slots; reserve three title lines rather than stretching thumbnails.
    tag menu
    use nier_menu_shell("СОХРАНЕНИЕ" if mode == "save" else "ЗАГРУЗКА")
    grid 3 2:
        align (0.5, 0.50)
        spacing 22
        for slot in range(1, 7):
            button:
                style "nier_ui_button"
                xsize int(config.screen_width * 0.26)
                ysize int(config.screen_height * 0.32)
                action (FileSave(slot) if mode == "save" else FileLoad(slot))
                padding (12, 8)
                vbox:
                    xalign 0.5
                    spacing 6
                    add FileScreenshot(slot):
                        xysize (int(config.screen_width * 0.21), int(config.screen_width * 0.21 * 9.0 / 16.0))
                        fit "contain"
                        xalign 0.5
                    text FileTime(slot, format="%d.%m.%Y  %H:%M", empty="Нет данных") style "nier_ui_button_text" size 20
                    text FileSaveName(slot):
                        id ("ns_slot_name_%d" % slot)
                        style "nier_ui_button_text"
                        size (14 if len(FileSaveName(slot)) > 80 else 16)
                        xsize int(config.screen_width * 0.24)
                        layout "subtitle"
                key "save_delete" action FileDelete(slot)
    hbox:
        align (0.5, 0.88)
        spacing 10
        style_prefix "nier_ui"
        textbutton "‹" action FilePagePrevious()
        for page in range(1, 10):
            textbutton str(page) action FilePage(page)
        textbutton "›" action FilePageNext()
    key "game_menu" action Return()

style nier_slider is slider:
    xsize 610
    ysize 18
    left_bar Solid("#45483f")
    right_bar Solid("#a9a797")
    thumb Solid("#eee7d3")
    thumb_shadow None
    thumb_offset 5

screen nier_settings():
    tag menu
    on "hide" action Function(renpy.save_persistent)
    use nier_menu_shell("НАСТРОЙКИ")
    vbox:
        align (0.5, 0.49)
        spacing (8 if renpy.variant("touch") else 17)
        text "Музыка" style "nier_ui_text"
        bar value MixerValue("nier_music") style ("nier_touch_slider" if renpy.variant("touch") else "nier_slider")
        text "Звуки" style "nier_ui_text"
        bar value MixerValue("nier_sfx") style ("nier_touch_slider" if renpy.variant("touch") else "nier_slider")
        text "Природа и автобус" style "nier_ui_text"
        bar value MixerValue("nier_ambience") style ("nier_touch_slider" if renpy.variant("touch") else "nier_slider")
        text "Скорость текста" style "nier_ui_text"
        bar value Preference("text speed") style ("nier_touch_slider" if renpy.variant("touch") else "nier_slider")
        text "Пауза при авточтении" style "nier_ui_text"
        bar value Preference("auto-forward time") style ("nier_touch_slider" if renpy.variant("touch") else "nier_slider")
        textbutton "Графика и анимация":
            id "nier_settings_graphics"
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action Show("nier_graphics")
        hbox:
            spacing 16
            style_prefix "nier_ui"
            textbutton "Оконный" action Preference("display", "window")
            textbutton "Полный экран" action Preference("display", "fullscreen")
    key "game_menu" action Return()


# Modal shared by main menu, pause and ordinary settings. Closing it must not Return
# from the caller's call screen or native game-menu context.
screen nier_graphics():
    modal True
    zorder 220
    on "hide" action Function(renpy.save_persistent)
    key "game_menu" action Hide("nier_graphics")
    add Solid("#080b13c9")
    frame:
        xalign .5
        yalign .5
        xsize int(config.screen_width * .76)
        padding (36, 28)
        background Solid("#d8d2bffb")
        vbox:
            spacing int(config.screen_height * .018)
            text "ГРАФИКА / ANIMATION":
                style "nier_ui_text"
                size int(config.screen_height * .038)
                kerning 3
            add Solid("#45483f") xsize int(config.screen_width * .70) ysize 2
            text "Анимация иллюстраций (CG)" style "nier_ui_text"
            hbox:
                spacing 12
                for profile, title in (("high", "Полная"), ("low", "Упрощённая"), ("static", "Статичная")):
                    textbutton title:
                        id ("nier_cg_" + profile)
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        text_size int(config.screen_height * .024)
                        selected persistent.ns_cg_quality == profile
                        action [SetField(persistent, "ns_cg_quality", profile), Function(renpy.save_persistent)]
            if ns_graphics_sprite_animation_available:
                textbutton ("Анимация спрайтов: выкл." if persistent.ns_sprite_reduce_fx else "Анимация спрайтов: вкл."):
                    id "nier_graphics_sprites"
                    style "nier_ui_button"
                    text_style "nier_ui_button_text"
                    action [ToggleField(persistent, "ns_sprite_reduce_fx"), Function(renpy.save_persistent)]
                if ns_graphics_video_transitions_available:
                    textbutton ("Видеопереходы: вкл." if ns_video_transitions_enabled() else "Видеопереходы: выкл."):
                        id "nier_graphics_video_transitions"
                        style "nier_ui_button"
                        text_style "nier_ui_button_text"
                        sensitive not persistent.ns_sprite_reduce_fx
                        action [SetField(persistent, "ns_sprite_video_transitions", not ns_video_transitions_enabled()), Function(renpy.save_persistent)]
                else:
                    text "Видеопереходы: дополнительный пакет не установлен.":
                        id "nier_graphics_no_video_transitions"
                        style "nier_ui_text"
                        size int(config.screen_height * .023)
                        xmaximum int(config.screen_width * .70)
            else:
                text "Спрайты: статичные. Пакет анимации не установлен.":
                    id "nier_graphics_static_sprites"
                    style "nier_ui_text"
                    size int(config.screen_height * .024)
                    xmaximum int(config.screen_width * .70)
            textbutton ("Живое главное меню: вкл." if persistent.ns_menu_motion else "Живое главное меню: выкл."):
                id "nier_graphics_motion"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                action Function(ns_set_menu_motion, not persistent.ns_menu_motion)
            text "Выключайте движение и эффекты для экономии ресурсов на слабом устройстве.":
                style "nier_ui_text"
                size int(config.screen_height * .023)
                xmaximum int(config.screen_width * .70)
            textbutton "Готово":
                id "nier_graphics_close"
                style "nier_ui_button"
                text_style "nier_ui_button_text"
                xalign 1.0
                action Hide("nier_graphics")

# Touch targets reuse the approved panel art and colors; no hover is required.
style nier_quick_touch_button is nier_quick_button:
    yminimum 64
    padding (18, 14)
style nier_quick_touch_button_text is nier_quick_button_text:
    size 24
style nier_touch_slider is nier_slider:
    ysize 40
style nier_ui_button:
    variant "touch"
    yminimum 64
