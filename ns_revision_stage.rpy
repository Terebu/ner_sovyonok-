# -*- coding: utf-8 -*-
# Staging adapters for the author's revised manuscript. All full-body sprites
# retain middle framing; changes share the established dissolve timings.
default ns_revision_positions = {}
default ns_revision_moods = {}

transform ns_revision_slide(previous, target):
    xpos previous
    xanchor 0.5
    ypos 75
    yanchor 0.0
    zoom 0.92
    ease 0.55 xpos target

init python:
    renpy.image("ns_d1_bg path", "images/bg/ext_houses_day.jpg")
    renpy.image("ns_d1_bg cabin_out", "images/bg/ext_house_of_un_day.jpg")
    renpy.image("ns_d1_bg cabin_dark", "images/bg/int_house_of_un_night.jpg")

    def ns_revision_stage(operations, transition=Dissolve(0.55)):
        before = list(store.ns_d1_cast)
        old_positions = dict(store.ns_revision_positions)
        old_moods = dict(store.ns_revision_moods)
        positions = dict(old_positions)
        moods = dict(old_moods)
        cast = list(before)
        background_changed = False
        scene_cleared = False
        for operation in operations:
            kind, person = operation[:2]
            if kind == "bg":
                keep_cast = len(operation) > 2 and operation[2]
                if not keep_cast:
                    renpy.scene()
                    scene_cleared = True
                renpy.show("ns_d1_bg " + person, zorder=-10)
                background_changed = True
            elif kind == "hide":
                renpy.hide("ns_d1_" + person)
                if person in cast:
                    cast.remove(person)
            elif kind == "emotion":
                # Off-screen voices stay off screen.
                if person in cast:
                    moods[person] = operation[2]
            else:
                mood, position = operation[2:]
                if person not in cast:
                    cast.append(person)
                if position is not None:
                    positions[person] = position
                moods[person] = mood
        # Keep the director's left-to-right order, with safe slots at middle
        # scale. Adjacent cright/right markers must never stack two bodies.
        ordered = sorted(cast, key=lambda p: (positions.get(p, 0.5), cast.index(p)))
        slots = {0: [], 1: [0.5], 2: [0.28, 0.72], 3: [0.16, 0.5, 0.84]}.get(len(cast))
        if slots is None:
            raise Exception("Unsupported cast size: " + str(len(cast)))
        resolved = dict(zip(ordered, slots)) if cast else {}
        for person in cast:
            if (scene_cleared or person not in before or
                    old_positions.get(person) != resolved[person] or
                    old_moods.get(person) != moods.get(person, "neutral")):
                target = resolved[person]
                previous = old_positions.get(person)
                slide = (not scene_cleared and person in before and
                         previous is not None and previous != target and
                         transition is not None and
                         not config.skipping)
                placement = ns_revision_slide(previous, target) if slide else ns_middle(target)
                renpy.show("ns_d1_" + person + " " + moods.get(person, "neutral"),
                           at_list=[placement])
        changed = (background_changed or before != cast or
                   any(old_positions.get(p) != resolved[p] or
                       old_moods.get(p) != moods.get(p, "neutral") for p in cast))
        store.ns_d1_cast = cast
        store.ns_d1_distances = {person: "middle" for person in cast}
        store.ns_revision_positions = resolved
        store.ns_revision_moods = moods
        if changed and transition is not None:
            renpy.with_statement(transition, always=True)
