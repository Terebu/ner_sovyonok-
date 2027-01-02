# -*- coding: utf-8 -*-
# Shared virtual coordinate data. Never changes the base game's config dimensions.
init -20 python:
    ns_design_size = (1920, 1080)
    def ns_find_asset_root():
        marker = "edition_2026/backgrounds/literary/bg_x_path_seam.webp"
        roots = set(p[:-len(marker)] for p in renpy.list_files() if p == marker or p.endswith("/" + marker))
        if len(roots) == 1:
            return next(iter(roots))
        # Loader paths, never physical paths or relpath outside config.gamedir.
        raise RuntimeError("NieR asset root is missing or ambiguous: " + repr(sorted(roots)))
    ns_asset_root = ns_find_asset_root()

    def ns_scale(value, viewport=None):
        """Scale an authored pixel/zoom to a contained virtual viewport. Preserves int pixels / float zoom; no side effects.
        value: number in the 1920x1080 design space; viewport: optional (width,height).
        Physical device scaling remains native Ren'Py. Example: ns_scale(75), ns_scale(.92).
        """
        # Local module import avoids names shadowed by characters/old saves in store.
        import sys as ns_builtin_sys; builtin = __import__("builtins" if ns_builtin_sys.version_info[0] >= 3 else "__builtin__")
        width, height = viewport or (config.screen_width, config.screen_height)
        scaled = value * builtin.min(width / builtin.float(ns_design_size[0]), height / builtin.float(ns_design_size[1]))
        # Ren'Py treats a float position as a fraction of the viewport, even 75.0.
        return builtin.int(builtin.round(scaled)) if builtin.isinstance(value, (builtin.int, getattr(builtin, "long", builtin.int))) else scaled
