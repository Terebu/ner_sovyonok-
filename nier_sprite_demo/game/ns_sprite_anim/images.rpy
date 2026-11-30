# -*- coding: utf-8 -*-
# Реестр спрайтов. Порядок атрибутов: поза, эмоция, необязательный calm.
init -8 python:
    ns_sprite_asset_root = "mods/Nier sovyonok/nier_sprite_demo/game/ns_sprite_anim/art/"
    ns_sprite_catalog = {}

    def ns_sprite_register(who, pose, size, bottom, origin, area, body, face, wind, emotions, seed):
        root = ns_sprite_asset_root + who + "/" + pose + "/"
        body_path = root + "body.png"
        wind_paths = tuple(root + "wind_%d.png" % i for i in range(7))
        ns_sprite_catalog.setdefault(who, []).append((pose, tuple(name for name, _ in emotions)))
        for emotion, blinks in emotions:
            suffixes = ("open", "half", "shut") if blinks else ("open",)
            face_paths = tuple(root + emotion + "_" + suffix + ".png" for suffix in suffixes)
            # Композиция в одну текстуру до масштабирования убирает швы между PNG.
            frames = tuple(tuple(im.Composite(area, body, body_path, wind, wind_path, face, face_path)
                                 for wind_path in wind_paths) for face_path in face_paths)
            tag = "ns_" + who + " " + pose + " " + emotion
            renpy.image(tag, NsSpriteIdle(size, bottom, origin, frames, False, seed))
            renpy.image(tag + " calm", NsSpriteIdle(size, bottom, origin, frames, True, seed))

    ns_sprite_register('6o', 'excited', (945, 1680), 1654, (244, 29), (436, 1625),
                       (0, 0), (159, 111), (69, 351),
                       [['neutral', True], ['curious', True], ['delighted', True], ['embarrassed', True], ['happy', True], ['surprised', True], ['upset', True]], 0)
    ns_sprite_register('6o', 'happy', (945, 1680), 1664, (240, 4), (467, 1660),
                       (0, 0), (160, 126), (75, 230),
                       [['neutral', True], ['curious', True], ['delighted', True], ['embarrassed', True], ['happy', True], ['surprised', True], ['upset', True]], 0)
    ns_sprite_register('6o', 'idle', (945, 1680), 1676, (222, 5), (463, 1671),
                       (0, 0), (171, 120), (93, 365),
                       [['neutral', True], ['curious', True], ['delighted', True], ['embarrassed', True], ['happy', True], ['surprised', True], ['upset', True]], 0)
    ns_sprite_register('6o', 'shy', (945, 1680), 1676, (234, 4), (461, 1672),
                       (0, 0), (173, 111), (57, 327),
                       [['neutral', True], ['curious', True], ['delighted', True], ['embarrassed', True], ['happy', True], ['surprised', True], ['upset', True]], 0)
    ns_sprite_register('9s', 'idle', (941, 1672), 1656, (259, 19), (399, 1637),
                       (0, 0), (122, 138), (91, 126),
                       [['neutral', True], ['embarrassed', True], ['gentle_smile', True], ['happy', True], ['surprised', True], ['thoughtful', True], ['worried', True]], 1)
    ns_sprite_register('9s', 'reading', (941, 1672), 1656, (289, 14), (392, 1642),
                       (0, 0), (110, 137), (77, 132),
                       [['neutral', True], ['embarrassed', True], ['gentle_smile', True], ['happy', True], ['surprised', True], ['thoughtful', True], ['worried', True]], 1)
    ns_sprite_register('9s', 'shy', (941, 1672), 1660, (306, 16), (342, 1644),
                       (0, 0), (84, 140), (44, 127),
                       [['neutral', True], ['embarrassed', True], ['gentle_smile', True], ['happy', True], ['surprised', True], ['thoughtful', True], ['worried', True]], 1)
    ns_sprite_register('9s', 'thinking', (941, 1672), 1662, (267, 11), (452, 1651),
                       (0, 0), (63, 142), (30, 107),
                       [['neutral', True], ['embarrassed', True], ['gentle_smile', True], ['happy', True], ['surprised', True], ['thoughtful', True], ['worried', True]], 1)
    ns_sprite_register('21o', 'formal', (945, 1680), 1662, (264, 16), (413, 1646),
                       (0, 0), (138, 103), (102, 158),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['strict', True], ['subtle_smile', True], ['surprised', True], ['thoughtful', True]], 2)
    ns_sprite_register('21o', 'idle', (945, 1680), 1676, (248, 20), (444, 1656),
                       (0, 0), (153, 104), (118, 153),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['strict', True], ['subtle_smile', True], ['surprised', True], ['thoughtful', True]], 2)
    ns_sprite_register('21o', 'relaxed', (945, 1680), 1676, (240, 4), (442, 1672),
                       (0, 0), (153, 113), (127, 164),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['strict', True], ['subtle_smile', True], ['surprised', True], ['thoughtful', True]], 2)
    ns_sprite_register('21o', 'reserved', (945, 1680), 1662, (228, 10), (474, 1652),
                       (0, 0), (168, 102), (142, 179),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['strict', True], ['subtle_smile', True], ['surprised', True], ['thoughtful', True]], 2)
    ns_sprite_register('a2', 'annoyed', (945, 1680), 1676, (45, 4), (769, 1672),
                       (0, 0), (368, 104), (5, 377),
                       [['neutral', True], ['angry', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['skeptical', True], ['smirking', True]], 3)
    ns_sprite_register('a2', 'arms_crossed', (945, 1680), 1676, (59, 4), (688, 1672),
                       (40, 0), (353, 104), (0, 350),
                       [['neutral', True], ['angry', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['skeptical', True], ['smirking', True]], 3)
    ns_sprite_register('a2', 'idle', (945, 1680), 1676, (61, 12), (644, 1664),
                       (59, 0), (350, 100), (0, 336),
                       [['neutral', True], ['angry', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['skeptical', True], ['smirking', True]], 3)
    ns_sprite_register('a2', 'relaxed', (945, 1680), 1676, (63, 4), (715, 1672),
                       (28, 0), (351, 104), (0, 431),
                       [['neutral', True], ['angry', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['skeptical', True], ['smirking', True]], 3)
    ns_sprite_register('commander_white', 'idle', (945, 1680), 1666, (238, 9), (438, 1657),
                       (0, 0), (168, 115), (47, 300),
                       [['neutral', True], ['displeased', True], ['embarrassed', True], ['slight_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 4)
    ns_sprite_register('commander_white', 'reserved', (945, 1680), 1665, (271, 4), (390, 1661),
                       (0, 0), (143, 112), (20, 282),
                       [['neutral', True], ['displeased', True], ['embarrassed', True], ['slight_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 4)
    ns_sprite_register('commander_white', 'thoughtful', (945, 1680), 1676, (271, 8), (379, 1668),
                       (0, 0), (140, 114), (27, 368),
                       [['neutral', True], ['displeased', True], ['embarrassed', True], ['slight_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 4)
    ns_sprite_register('devola', 'idle', (945, 1680), 1676, (226, 21), (435, 1655),
                       (0, 0), (164, 119), (37, 165),
                       [['neutral', True], ['cheerful', True], ['embarrassed', True], ['laughing', False], ['serious', True], ['sly_smile', True], ['surprised', True]], 5)
    ns_sprite_register('devola', 'laugh', (945, 1680), 1676, (187, 17), (514, 1659),
                       (0, 0), (186, 128), (34, 219),
                       [['neutral', True], ['cheerful', True], ['embarrassed', True], ['laughing', False], ['serious', True], ['sly_smile', True], ['surprised', True]], 5)
    ns_sprite_register('devola', 'teasing', (945, 1680), 1666, (220, 12), (525, 1654),
                       (0, 0), (169, 125), (14, 159),
                       [['neutral', True], ['cheerful', True], ['embarrassed', True], ['laughing', False], ['serious', True], ['sly_smile', True], ['surprised', True]], 5)
    ns_sprite_register('popola', 'idle', (945, 1680), 1676, (263, 14), (427, 1662),
                       (0, 0), (156, 163), (21, 289),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['laughing', True], ['thoughtful', True], ['worried', True]], 6)
    ns_sprite_register('popola', 'reserved', (945, 1680), 1664, (287, 20), (379, 1644),
                       (0, 0), (141, 161), (3, 289),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['laughing', True], ['thoughtful', True], ['worried', True]], 6)
    ns_sprite_register('popola', 'thoughtful', (945, 1680), 1676, (279, 15), (386, 1661),
                       (0, 0), (146, 158), (6, 274),
                       [['neutral', True], ['annoyed', True], ['embarrassed', True], ['gentle_smile', True], ['laughing', True], ['thoughtful', True], ['worried', True]], 6)
    ns_sprite_register('2b', 'arms_crossed', (945, 1680), 1676, (84, 17), (810, 1659),
                       (0, 0), (332, 108), (251, 158),
                       [['neutral', True], ['annoyed', True], ['blush', True], ['soft_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 7)
    ns_sprite_register('2b', 'clipboard', (945, 1680), 1662, (35, 4), (892, 1658),
                       (0, 0), (367, 147), (287, 186),
                       [['neutral', True], ['annoyed', True], ['soft_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 7)
    ns_sprite_register('2b', 'idle', (945, 1680), 1676, (60, 4), (847, 1672),
                       (0, 0), (351, 121), (267, 167),
                       [['neutral', True], ['annoyed', True], ['blush', True], ['soft_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 7)
    ns_sprite_register('2b', 'relaxed', (945, 1680), 1676, (37, 21), (876, 1655),
                       (0, 0), (367, 142), (296, 173),
                       [['neutral', True], ['annoyed', True], ['blush', True], ['soft_smile', True], ['strict', True], ['surprised', True], ['thoughtful', True]], 7)
