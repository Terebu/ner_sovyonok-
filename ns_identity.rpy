# -*- coding: utf-8 -*-
# Saved, rollback-aware introductions; names never leak into dialogue history.
default ns_known_names = []

init python:
    ns_unknown_name = u"████"
    ns_character_names = {
        "twob": u"2B", "nines": u"9S", "a2": u"A2", "white": u"Белая",
        "sixo": u"6O", "twentyone": u"21O", "devola": u"Девола", "popola": u"Попола",
    }

    def ns_name(person):
        if person in store.ns_known_names:
            return ns_character_names.get(person, ns_unknown_name)
        return ns_unknown_name

    def ns_reveal_name(*people):
        store.ns_known_names = list(store.ns_known_names) + [p for p in people if p not in store.ns_known_names]

    def ns_unknown_name_frame(st, at):
        # Most frames are a redacted rectangle. Brief symbol bursts never
        # contain a character's real name and do not restart the say screen.
        tick = int(st * 18)
        burst = st % 2.3 < 0.28
        parts = [Solid("#d8d2bf", xpos=0, ypos=5, xsize=170, ysize=25)]
        for band in range(3):
            offset = (tick * 17 + band * 43) % 145
            parts.append(Solid("#45483f", xpos=offset, ypos=9 + band * 7,
                               xsize=15 + (tick + band) % 22, ysize=2))
        if burst:
            symbols = [u"∴ / 0x7F", u"≠ > : ∆", u"0101 // ?", u"∑ # 09"]
            parts.append(Solid("#45483f", xsize=190, ysize=34))
            parts.append(Text(symbols[tick % len(symbols)], font="DejaVuSans.ttf",
                              size=25, color="#eee7d3", xpos=(tick % 3) * 3, ypos=0))
            parts.append(Solid("#72c9c0", xpos=4, ypos=27, xsize=150, ysize=1))
        return Fixed(*parts, xysize=(200, 34)), 1.0 / 18.0

    def ns_unknown_name_displayable():
        return DynamicDisplayable(ns_unknown_name_frame)
