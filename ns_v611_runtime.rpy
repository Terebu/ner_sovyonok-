# -*- coding: utf-8 -*-
default ns_v611_last_underscore = None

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

    def ns_v611_bg(key, mode, keep_cast=False):
        ns_background(key, transition=_ns_transition(mode), keep_cast=keep_cast)

    def ns_v611_cg(cue, mode):
        # Compatibility with the older full-scene CG API, distinct from cutaways.
        transition = _ns_transition(mode)
        people, moods, positions = list(store.ns_d1_cast), dict(store.ns_revision_moods), dict(store.ns_revision_positions)
        if cue == "OFF":
            store.ns_v33_cg = None
            renpy.scene()
            if store.ns_v33_background:
                operations = [("bg", "v611_" + store.ns_v33_background, True)]
                operations += [("show", p, moods.get(p,"neutral"), positions.get(p,.5)) for p in people]
                ns_stage(operations, transition)
            return
        store.ns_v33_cg = cue
        renpy.scene()
        renpy.show("black")
        cg = ns_v611_cg_files.get(cue)
        if cg:
            renpy.show("ns611_cg", what=renpy.easy.displayable(cg))
        if transition is not None:
            renpy.with_statement(transition, always=True)

    ns_v611_reveal_opening = ns_reveal_opening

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
    scene black with Dissolve(0.8)
    call screen ns_v611_end_screen
    stop music fadeout 0.8
    jump nier_sovyonok_menu

label ns_v611_invalid_exit:
    $ renpy.error("Missing transition in v6.1.1 scene: " + ns_v611_scene)
