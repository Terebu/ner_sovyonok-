# -*- coding: utf-8 -*-
default ns_revision_positions = ns_state_copy.deepcopy(ns_story_defaults['ns_revision_positions'])
default ns_revision_moods = ns_state_copy.deepcopy(ns_story_defaults['ns_revision_moods'])
# Authored manual placement intent, including deferred legacy CG scenes.
default ns_stage_manual = ns_state_copy.deepcopy(ns_story_defaults['ns_stage_manual'])

transform ns_revision_slide(previous, target):
    xpos previous
    xanchor 0.5
    ypos ns_scale(75)
    yanchor 0.0
    zoom ns_scale(.92)
    ease 0.55 xpos target

init python:
    renpy.image("ns_d1_bg path", "images/bg/ext_houses_day.jpg")
    renpy.image("ns_d1_bg cabin_out", "images/bg/ext_house_of_un_day.jpg")
    renpy.image("ns_d1_bg cabin_dark", "images/bg/int_house_of_un_night.jpg")
    ns_character_aliases = {"2b":"twob", "9s":"nines", "6o":"sixo", "21o":"twentyone"}

    def _ns_transition(value):
        if isinstance(value, str) or isinstance(value, unicode):
            if value == "cut":
                return None
            if value == "dissolve":
                return Dissolve(.75)
            if value == "fade":
                return Fade(.5, 0, .5)
            raise ValueError("Unknown legacy transition: " + value)
        return value

    def ns_stage(operations, transition=Dissolve(.55), auto_layout=True):
        """Apply a batch using native show/hide; optional layout preserves pinned ATL. Returns None."""
        import __builtin__ as builtin
        transition = _ns_transition(transition)
        before = list(store.ns_d1_cast)
        if not store.ns_v33_cg:
            visible = [tag[6:] for tag in renpy.get_showing_tags() if tag.startswith("ns_d1_") and tag != "ns_d1_bg"]
            before = [person for person in before if person in visible] + [person for person in visible if person not in before]
        cast = list(before)
        old_positions = dict(store.ns_revision_positions)
        positions = dict(old_positions)
        moods = dict(store.ns_revision_moods)
        if not store.ns_v33_cg:
            for person in before:
                attributes = renpy.get_attributes("ns_d1_" + person)
                if attributes:
                    moods[person] = " ".join(attributes)
        old_moods = dict(moods)
        manual = dict(store.ns_stage_manual)
        changed = False
        cleared = False
        for operation in operations:
            kind, person = operation[:2]
            if kind == "bg":
                keep = len(operation) > 2 and operation[2]
                if not keep:
                    renpy.scene()
                    cast, manual = [], {}
                    cleared = True
                renpy.show("ns_d1_bg " + person, zorder=-10)
                changed = True
            elif kind == "hide":
                renpy.hide("ns_d1_" + person)
                cast = [p for p in cast if p != person]
                manual.pop(person, None)
                changed = True
            elif kind == "emotion":
                if person in cast:
                    moods[person] = operation[2]
            elif kind == "show":
                mood, position = operation[2:]
                if person not in cast:
                    cast.append(person)
                if position is not None:
                    positions[person] = position
                moods[person] = mood
            else:
                raise ValueError("Unknown stage operation: " + str(kind))
        ordered = sorted(cast, key=lambda p: (positions.get(p, .5), cast.index(p)))
        slots = {0:[], 1:[.5], 2:[.28,.72], 3:[.16,.5,.84]}.get(len(cast))
        if slots is None:
            slots = [(i + .5) / len(cast) for i in range(len(cast))]
        resolved = dict(zip(ordered, slots)) if auto_layout else positions
        for person in cast:
            tag = "ns_d1_" + person
            mood = moods.get(person, "neutral")
            target = resolved.get(person, positions.get(person, .5))
            authored = manual.get(person, {})
            manual_changed = ((authored.get("at") is not None and renpy.get_at_list(tag) != authored["at"]) or (authored.get("zorder") is not None and dict(renpy.get_zorder_list("master")).get(tag) != authored["zorder"]))
            needs_show = (manual_changed or cleared or person not in before or len(before) != len(cast)
                          or old_positions.get(person) != target or old_moods.get(person) != mood)
            if not needs_show:
                continue
            if person in manual and manual[person].get("at") is not None:
                at_list = manual[person]["at"]
                order = manual[person]["zorder"]
            elif not auto_layout and person in before and not cleared:
                at_list, order = renpy.get_at_list(tag) or [], None
            elif len(cast) > 3:
                scale = builtin.min(ns_scale(.92), config.screen_width * .95 / (len(cast) * 945.0))
                at_list = [Transform(xpos=target, xanchor=.5, ypos=ns_scale(75), yanchor=0.0, zoom=scale)]
                order = None
            else:
                previous = old_positions.get(person)
                slide = not cleared and person in before and previous is not None and previous != target and transition is not None and not config.skipping
                at_list = [ns_revision_slide(previous, target) if slide else ns_middle(target)]
                order = None
            if authored.get("zorder") is not None:
                order = authored["zorder"]
            renpy.show(tag + " " + mood, at_list=at_list, zorder=order)
            changed = True
        store.ns_d1_cast = cast
        store.ns_d1_distances = {p:"middle" for p in cast}
        store.ns_revision_positions = {p:resolved.get(p, positions.get(p,.5)) for p in cast}
        store.ns_revision_moods = {p:moods.get(p,"neutral") for p in cast}
        store.ns_stage_manual = {p:manual[p] for p in cast if p in manual}
        if changed and transition is not None:
            renpy.with_statement(transition, always=True)

    def ns_show(person, emotion="neutral", position=.5, at=None, zorder=None,
                transition=Dissolve(.55), auto_layout=True):
        """Show/change a sprite. at accepts native ATL/Transform(s); manual placement is pinned. Returns None."""
        person = ns_v33_cast_map.get(person, ns_character_aliases.get(person, person))
        if person not in ns_d1_sprite_sets:
            raise ValueError("Unknown character: " + str(person))
        position = {"left":.25, "center":.5, "right":.75}.get(position, position)
        image = "ns_d1_" + person + " " + emotion
        if not renpy.has_image(image, exact=True):
            emotion = "v33_" + emotion
        if not renpy.has_image("ns_d1_" + person + " " + emotion, exact=True):
            raise ValueError("Unknown sprite emotion: " + str(emotion))
        if at is not None or not auto_layout or zorder is not None:
            transforms = list(at) if isinstance(at, (list,tuple)) else [at] if at is not None else [ns_middle(position)] if not auto_layout else None
            manual = dict(store.ns_stage_manual)
            manual[person] = dict(at=transforms, zorder=zorder)
            store.ns_stage_manual = manual
        if store.ns_v33_cg:
            store.ns_d1_cast = list(store.ns_d1_cast) + ([person] if person not in store.ns_d1_cast else [])
            store.ns_revision_moods = dict(store.ns_revision_moods, **{person:emotion})
            store.ns_revision_positions = dict(store.ns_revision_positions, **{person:position})
            return
        ns_stage([("show", person, emotion, position)], transition, auto_layout)

    def ns_hide(person, transition=Dissolve(.55)):
        """Hide one sprite with a native transition; update deferred legacy CG intent. Returns None."""
        person = ns_v33_cast_map.get(person, ns_character_aliases.get(person, person))
        if store.ns_v33_cg:
            store.ns_d1_cast = [p for p in store.ns_d1_cast if p != person]
        else:
            ns_stage([("hide",person)], transition)

