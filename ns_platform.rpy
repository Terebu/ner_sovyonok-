# -*- coding: utf-8 -*-
# Shared virtual coordinate data. Never changes the base game's config dimensions.
init -20 python:
    ns_design_size = (1920, 1080)
    ns_asset_root = "mods/Nier sovyonok/"

    def ns_scale(value, viewport=None):
        """Scale an authored pixel/zoom to a contained virtual viewport. Preserves int pixels / float zoom; no side effects.
        value: number in the 1920x1080 design space; viewport: optional (width,height).
        Physical device scaling remains native Ren'Py. Example: ns_scale(75), ns_scale(.92).
        """
        # Local module import avoids names shadowed by characters/old saves in store.
        import __builtin__ as builtin
        width, height = viewport or (config.screen_width, config.screen_height)
        scaled = value * builtin.min(width / builtin.float(ns_design_size[0]), height / builtin.float(ns_design_size[1]))
        # Ren'Py treats a float position as a fraction of the viewport, even 75.0.
        return builtin.int(builtin.round(scaled)) if builtin.isinstance(value, (builtin.int, builtin.long)) else scaled
