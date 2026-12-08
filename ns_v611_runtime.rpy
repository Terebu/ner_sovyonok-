# -*- coding: utf-8 -*-
default ns_v611_last_underscore = ns_state_copy.deepcopy(ns_story_defaults['ns_v611_last_underscore'])

define ns_v611_machine = Character(u"Машина", screen="say")
define ns_v611_voice = Character(u"Голос", screen="say")
define ns_v611_door_voice = Character(u"Голос за дверью", screen="say")

init python:
    def ns_background(key, transition=Dissolve(.75), keep_cast=False):
        """Show a registered background with a native transition/None; optionally retain cast. Returns None."""
        location = ns_v611_backgrounds.get(key, key)
        if not renpy.has_image("ns_d1_bg v611_" + location, exact=True):
            raise ValueError("Unknown background: " + str(key))
        keep_cast = keep_cast and not store.ns_v33_cg
        ns_room_ambience(location)
        store.ns_v33_background = location
        store.ns_v33_cg = None
        transition = None if store.ns_v611_first_bg else _ns_transition(transition)
        ns_stage([("bg", "v611_" + location, keep_cast)], transition, auto_layout=not keep_cast)

    def ns_reveal_opening():
        if store.ns_v611_first_bg:
            renpy.with_statement(Dissolve(.76), always=True)
            store.ns_v611_first_bg = False

screen ns_v611_end_screen():
    modal True
    add Solid("#1b1e19")
    vbox:
        align (.5, .48)
        spacing 24
        text "Лето продолжалось.":
            style "nier_ui_text"
            color "#eee7d3"
            size 48
            xalign .5
        textbutton "В меню":
            style "nier_ui_button"
            text_style "nier_ui_button_text"
            action Return()
            xalign .5

label ns_v611_end:
    $ ns_v33_finished = True
    window hide
    hide screen ns_v33_clock
    stop ambience fadeout 0.9
    stop sound fadeout 0.5
    stop nier_crowd fadeout 0.5
    scene black
    $ renpy.with_statement(Dissolve(0.8), always=True)
    call screen ns_v611_end_screen
    stop music fadeout 0.8
    jump nier_sovyonok_menu

label ns_v611_invalid_exit:
    $ renpy.error("Missing transition in v6.1.1 scene: " + ns_v611_scene)
