# -*- coding: utf-8 -*-
# Cropped layer positions are exported from the supplied layers.json.
default persistent.ns_cg_quality = "high"

init 36 python:
    import math as ns_cg_math

    ns_cg_layer_data = {1: ('01/CG.webp',
         [[['01/breath_1_1.png', 1295, 650, 129, 131],
           ['01/breath_1_2.png', 1295, 650, 129, 131],
           ['01/breath_1_3.png', 1295, 650, 129, 131],
           ['01/breath_1_4.png', 1295, 650, 129, 131]]],
         [],
         [['01/highlights.png', 1071, 398, 849, 501],
          ['01/dust.png', 1029, 431, 845, 436],
          ['01/rays.png', 1313, 411, 607, 475]]),
     2: ('02/CG.webp',
         [[['02/breath_1_1.png', 576, 364, 145, 175],
           ['02/breath_1_2.png', 576, 364, 145, 175],
           ['02/breath_1_3.png', 576, 364, 145, 175],
           ['02/breath_1_4.png', 576, 364, 145, 175]],
          [['02/breath_2_1.png', 1217, 394, 111, 108],
           ['02/breath_2_2.png', 1217, 394, 111, 108],
           ['02/breath_2_3.png', 1217, 394, 111, 108],
           ['02/breath_2_4.png', 1217, 394, 111, 108]]],
         [[[['02/blink_1_1_half.png', 1238, 312, 29, 29],
            ['02/blink_1_1_shut.png', 1238, 312, 29, 29]]]],
         [['02/highlights.png', 826, 0, 1094, 666],
          ['02/dust.png', 648, 0, 1230, 541],
          ['02/rays.png', 1055, 0, 812, 623]]),
     3: ('03/CG.webp',
         [[['03/breath_1_1.png', 984, 762, 85, 76],
           ['03/breath_1_2.png', 984, 762, 85, 76],
           ['03/breath_1_3.png', 984, 762, 85, 76],
           ['03/breath_1_4.png', 984, 762, 85, 76]],
          [['03/breath_2_1.png', 1354, 486, 113, 101],
           ['03/breath_2_2.png', 1354, 486, 113, 101],
           ['03/breath_2_3.png', 1354, 486, 113, 101],
           ['03/breath_2_4.png', 1354, 486, 113, 101]]],
         [[[['03/blink_1_1_half.png', 899, 767, 35, 32],
            ['03/blink_1_1_shut.png', 899, 767, 35, 32]],
           [['03/blink_1_2_half.png', 930, 760, 26, 26],
            ['03/blink_1_2_shut.png', 930, 760, 26, 26]]]],
         [['03/highlights.png', 1023, 0, 897, 706],
          ['03/dust.png', 1332, 15, 572, 728],
          ['03/rays.png', 1242, 0, 678, 665]]),
     4: ('04/CG.webp',
         [[['04/breath_1_1.png', 746, 572, 81, 97],
           ['04/breath_1_2.png', 746, 572, 81, 97],
           ['04/breath_1_3.png', 746, 572, 81, 97],
           ['04/breath_1_4.png', 746, 572, 81, 97]],
          [['04/breath_2_1.png', 1203, 451, 99, 129],
           ['04/breath_2_2.png', 1203, 451, 99, 129],
           ['04/breath_2_3.png', 1203, 451, 99, 129],
           ['04/breath_2_4.png', 1203, 451, 99, 129]]],
         [[[['04/blink_1_1_half.png', 816, 522, 34, 29],
            ['04/blink_1_1_shut.png', 816, 522, 34, 29]]]],
         [['04/highlights.png', 751, 382, 573, 403], ['04/dust.png', 769, 413, 603, 439]]),
     5: ('05/CG.webp',
         [[['05/breath_1_1.png', 560, 620, 60, 62],
           ['05/breath_1_2.png', 560, 620, 60, 62],
           ['05/breath_1_3.png', 560, 620, 60, 62],
           ['05/breath_1_4.png', 560, 620, 60, 62]],
          [['05/breath_2_1.png', 732, 623, 58, 70],
           ['05/breath_2_2.png', 732, 623, 58, 70],
           ['05/breath_2_3.png', 732, 623, 58, 70],
           ['05/breath_2_4.png', 732, 623, 58, 70]],
          [['05/breath_3_1.png', 921, 657, 69, 64],
           ['05/breath_3_2.png', 921, 657, 69, 64],
           ['05/breath_3_3.png', 921, 657, 69, 64],
           ['05/breath_3_4.png', 921, 657, 69, 64]]],
         [[[['05/blink_1_1_half.png', 595, 577, 32, 29],
            ['05/blink_1_1_shut.png', 595, 577, 32, 29]],
           [['05/blink_1_2_half.png', 619, 579, 27, 29],
            ['05/blink_1_2_shut.png', 619, 579, 27, 29]]],
          [[['05/blink_2_1_half.png', 919, 620, 20, 30],
            ['05/blink_2_1_shut.png', 919, 620, 20, 30]]]],
         [['05/highlights.png', 0, 0, 1062, 978],
          ['05/dust.png', 0, 67, 978, 803],
          ['05/rays.png', 0, 17, 715, 924]]),
     6: ('06/CG.webp',
         [[['06/breath_1_1.png', 348, 490, 228, 255],
           ['06/breath_1_2.png', 348, 490, 228, 255],
           ['06/breath_1_3.png', 348, 490, 228, 255],
           ['06/breath_1_4.png', 348, 490, 228, 255]],
          [['06/breath_2_1.png', 961, 628, 72, 55],
           ['06/breath_2_2.png', 961, 628, 72, 55],
           ['06/breath_2_3.png', 961, 628, 72, 55],
           ['06/breath_2_4.png', 961, 628, 72, 55]]],
         [[[['06/blink_1_1_half.png', 983, 554, 26, 26],
            ['06/blink_1_1_shut.png', 983, 554, 26, 26]]]],
         [['06/highlights.png', 0, 0, 925, 664],
          ['06/dust.png', 26, 1, 652, 763],
          ['06/rays.png', 0, 0, 527, 627]]),
     7: ('07/CG.webp',
         [[['07/breath_1_1.png', 395, 556, 152, 237],
           ['07/breath_1_2.png', 395, 556, 152, 237],
           ['07/breath_1_3.png', 395, 556, 152, 237],
           ['07/breath_1_4.png', 395, 556, 152, 237]],
          [['07/breath_2_1.png', 822, 618, 62, 69],
           ['07/breath_2_2.png', 822, 618, 62, 69],
           ['07/breath_2_3.png', 822, 618, 62, 69],
           ['07/breath_2_4.png', 822, 618, 62, 69]],
          [['07/breath_3_1.png', 1199, 486, 87, 80],
           ['07/breath_3_2.png', 1199, 486, 87, 80],
           ['07/breath_3_3.png', 1199, 486, 87, 80],
           ['07/breath_3_4.png', 1199, 486, 87, 80]]],
         [[[['07/blink_1_1_half.png', 1210, 399, 26, 38],
            ['07/blink_1_1_shut.png', 1210, 399, 26, 38]],
           [['07/blink_1_2_half.png', 1229, 392, 29, 41],
            ['07/blink_1_2_shut.png', 1229, 392, 29, 41]]],
          [[['07/blink_2_1_half.png', 904, 587, 29, 29],
            ['07/blink_2_1_shut.png', 904, 587, 29, 29]]]],
         [['07/highlights.png', 182, 749, 1288, 331], ['07/dust.png', 288, 767, 1228, 313]]),
     8: ('08/CG.webp',
         [[['08/breath_1_1.png', 600, 655, 74, 90],
           ['08/breath_1_2.png', 600, 655, 74, 90],
           ['08/breath_1_3.png', 600, 655, 74, 90],
           ['08/breath_1_4.png', 600, 655, 74, 90]],
          [['08/breath_2_1.png', 1002, 596, 47, 87],
           ['08/breath_2_2.png', 1002, 596, 47, 87],
           ['08/breath_2_3.png', 1002, 596, 47, 87],
           ['08/breath_2_4.png', 1002, 596, 47, 87]],
          [['08/breath_3_1.png', 1510, 458, 115, 143],
           ['08/breath_3_2.png', 1510, 458, 115, 143],
           ['08/breath_3_3.png', 1510, 458, 115, 143],
           ['08/breath_3_4.png', 1510, 458, 115, 143]]],
         [[[['08/blink_1_1_half.png', 588, 589, 26, 32],
            ['08/blink_1_1_shut.png', 588, 589, 26, 32]],
           [['08/blink_1_2_half.png', 607, 584, 33, 38],
            ['08/blink_1_2_shut.png', 607, 584, 33, 38]]],
          [[['08/blink_2_1_half.png', 1045, 516, 28, 36],
            ['08/blink_2_1_shut.png', 1045, 516, 28, 36]]]],
         [['08/highlights.png', 750, 0, 1170, 953],
          ['08/dust.png', 849, 41, 944, 876],
          ['08/rays.png', 884, 0, 864, 903]]),
     9: ('09/CG.webp',
         [[['09/breath_1_1.png', 1025, 365, 258, 235],
           ['09/breath_1_2.png', 1025, 365, 258, 235],
           ['09/breath_1_3.png', 1025, 365, 258, 235],
           ['09/breath_1_4.png', 1025, 365, 258, 235]]],
         [],
         [['09/highlights.png', 651, 0, 1269, 692],
          ['09/dust.png', 778, 12, 1072, 775],
          ['09/rays.png', 844, 0, 797, 652]]),
     10: ('10/CG.webp',
          [[['10/breath_1_1.png', 227, 457, 81, 117],
            ['10/breath_1_2.png', 227, 457, 81, 117],
            ['10/breath_1_3.png', 227, 457, 81, 117],
            ['10/breath_1_4.png', 227, 457, 81, 117]],
           [['10/breath_2_1.png', 490, 405, 131, 177],
            ['10/breath_2_2.png', 490, 405, 131, 177],
            ['10/breath_2_3.png', 490, 405, 131, 177],
            ['10/breath_2_4.png', 490, 405, 131, 177]]],
          [[[['10/blink_1_1_half.png', 249, 372, 34, 44],
             ['10/blink_1_1_shut.png', 249, 372, 34, 44]],
            [['10/blink_1_2_half.png', 281, 369, 26, 38],
             ['10/blink_1_2_shut.png', 281, 369, 26, 38]]]],
          [['10/highlights.png', 398, 637, 1522, 390],
           ['10/water_glints.png', 648, 702, 1197, 267],
           ['10/rays.png', 827, 639, 635, 386]]),
     45: ('45/CG.webp',
          [[['45/breath_1_1.png', 217, 701, 81, 79],
            ['45/breath_1_2.png', 217, 701, 81, 79],
            ['45/breath_1_3.png', 217, 701, 81, 79],
            ['45/breath_1_4.png', 217, 701, 81, 79]],
           [['45/breath_2_1.png', 464, 673, 120, 90],
            ['45/breath_2_2.png', 464, 673, 120, 90],
            ['45/breath_2_3.png', 464, 673, 120, 90],
            ['45/breath_2_4.png', 464, 673, 120, 90]]],
          [[[['45/blink_1_1_half.png', 252, 624, 31, 35],
             ['45/blink_1_1_shut.png', 252, 624, 31, 35]],
            [['45/blink_1_2_half.png', 281, 611, 28, 32],
             ['45/blink_1_2_shut.png', 281, 611, 28, 32]]],
           [[['45/blink_2_1_half.png', 493, 620, 29, 26],
             ['45/blink_2_1_shut.png', 493, 620, 29, 26]],
            [['45/blink_2_2_half.png', 469, 614, 22, 26],
             ['45/blink_2_2_shut.png', 469, 614, 22, 26]]]],
          [['45/highlights.png', 858, 679, 1062, 349],
           ['45/water_glints.png', 838, 702, 1059, 282]]),
     48: ('48/CG.webp',
          [[['48/breath_1_1.png', 688, 554, 110, 113],
            ['48/breath_1_2.png', 688, 554, 110, 113],
            ['48/breath_1_3.png', 688, 554, 110, 113],
            ['48/breath_1_4.png', 688, 554, 110, 113]]],
          [],
          [['48/highlights.png', 231, 0, 1536, 1041],
           ['48/dust.png', 182, 8, 1349, 1044],
           ['48/rays.png', 464, 21, 1003, 979]]),
     53: ('53/CG.webp',
          [[['53/breath_1_1.png', 711, 344, 74, 109],
            ['53/breath_1_2.png', 711, 344, 74, 109],
            ['53/breath_1_3.png', 711, 344, 74, 109],
            ['53/breath_1_4.png', 711, 344, 74, 109]]],
          [[[['53/blink_1_1_half.png', 719, 299, 23, 26],
             ['53/blink_1_1_shut.png', 719, 299, 23, 26]]]],
          [['53/highlights.png', 0, 0, 1537, 889],
           ['53/dust.png', 84, 31, 1181, 760],
           ['53/rays.png', 266, 17, 911, 841]]),
     57: ('57/CG.webp',
          [[['57/breath_1_1.png', 672, 491, 131, 129],
            ['57/breath_1_2.png', 672, 491, 131, 129],
            ['57/breath_1_3.png', 672, 491, 131, 129],
            ['57/breath_1_4.png', 672, 491, 131, 129]],
           [['57/breath_2_1.png', 895, 498, 67, 60],
            ['57/breath_2_2.png', 895, 498, 67, 60],
            ['57/breath_2_3.png', 895, 498, 67, 60],
            ['57/breath_2_4.png', 895, 498, 67, 60]],
           [['57/breath_3_1.png', 1056, 488, 104, 117],
            ['57/breath_3_2.png', 1056, 488, 104, 117],
            ['57/breath_3_3.png', 1056, 488, 104, 117],
            ['57/breath_3_4.png', 1056, 488, 104, 117]]],
          [[[['57/blink_1_1_half.png', 781, 416, 29, 29],
             ['57/blink_1_1_shut.png', 781, 416, 29, 29]]],
           [[['57/blink_2_1_half.png', 894, 449, 26, 26],
             ['57/blink_2_1_shut.png', 894, 449, 26, 26]],
            [['57/blink_2_2_half.png', 924, 447, 26, 27],
             ['57/blink_2_2_shut.png', 924, 447, 26, 27]]],
           [[['57/blink_3_1_half.png', 1050, 421, 26, 29],
             ['57/blink_3_1_shut.png', 1050, 421, 26, 29]],
            [['57/blink_3_2_half.png', 1074, 418, 27, 29],
             ['57/blink_3_2_shut.png', 1074, 418, 27, 29]]]],
          [['57/highlights.png', 473, 0, 1090, 667], ['57/dust.png', 647, 3, 991, 563]]),
     59: ('59/CG.webp',
          [[['59/breath_1_1.png', 561, 660, 150, 118],
            ['59/breath_1_2.png', 561, 660, 150, 118],
            ['59/breath_1_3.png', 561, 660, 150, 118],
            ['59/breath_1_4.png', 561, 660, 150, 118]],
           [['59/breath_2_1.png', 1079, 646, 155, 145],
            ['59/breath_2_2.png', 1079, 646, 155, 145],
            ['59/breath_2_3.png', 1079, 646, 155, 145],
            ['59/breath_2_4.png', 1079, 646, 155, 145]]],
          [],
          [['59/highlights.png', 557, 0, 1363, 1080],
           ['59/dust.png', 834, 75, 972, 866],
           ['59/rays.png', 772, 0, 1046, 1039]]),
     61: ('61/CG.webp',
          [[['61/breath_1_1.png', 918, 608, 125, 132],
            ['61/breath_1_2.png', 918, 608, 125, 132],
            ['61/breath_1_3.png', 918, 608, 125, 132],
            ['61/breath_1_4.png', 918, 608, 125, 132]]],
          [[[['61/blink_1_1_half.png', 808, 574, 33, 35],
             ['61/blink_1_1_shut.png', 808, 574, 33, 35]],
            [['61/blink_1_2_half.png', 785, 589, 21, 26],
             ['61/blink_1_2_shut.png', 785, 589, 21, 26]]]],
          [['61/highlights.png', 735, 0, 1185, 887],
           ['61/dust.png', 906, 36, 943, 795],
           ['61/rays.png', 958, 0, 923, 847]]),
     67: ('67/CG.webp',
          [[['67/breath_1_1.png', 817, 696, 95, 97],
            ['67/breath_1_2.png', 817, 696, 95, 97],
            ['67/breath_1_3.png', 817, 696, 95, 97],
            ['67/breath_1_4.png', 817, 696, 95, 97]],
           [['67/breath_2_1.png', 1055, 695, 127, 133],
            ['67/breath_2_2.png', 1055, 695, 127, 133],
            ['67/breath_2_3.png', 1055, 695, 127, 133],
            ['67/breath_2_4.png', 1055, 695, 127, 133]]],
          [[[['67/blink_1_1_half.png', 854, 625, 29, 29],
             ['67/blink_1_1_shut.png', 854, 625, 29, 29]],
            [['67/blink_1_2_half.png', 886, 633, 24, 27],
             ['67/blink_1_2_shut.png', 886, 633, 24, 27]]]],
          [['67/highlights.png', 634, 0, 1286, 1040],
           ['67/dust.png', 870, 45, 1046, 840],
           ['67/rays.png', 856, 0, 1020, 993]])}

    class NsAnimatedCg(renpy.Displayable):
        def __init__(self, number, quality=None):
            if number not in ns_cg_layer_data:
                raise ValueError("Unknown CG: " + str(number))
            if quality not in (None, "high", "low", "static"):
                raise ValueError("CG quality must be high, low or static")
            self.number = number
            self.quality_override = quality
            super(NsAnimatedCg, self).__init__()
            base, breath, eyes, effects = ns_cg_layer_data[number]
            self.images = {}
            self.base = self.asset(base)
            self.breath = [[self.tile(frame) for frame in frames] for frames in breath]
            self.eyes = [[[self.tile(frame) for frame in eye] for eye in group] for group in eyes]
            self.effects = [self.tile(frame) for frame in effects]

        def asset(self, filename):
            if filename not in self.images:
                self.images[filename] = Image(ns_asset_root + "cg/animated/"+filename)
            return self.images[filename]

        def tile(self, frame):
            filename, x, y, _, _ = frame
            return self.asset(filename), x, y

        def quality(self):
            value = getattr(self, "quality_override", None) or getattr(persistent, "ns_cg_quality", "high")
            return value if value in ("high", "low", "static") else "high"

        def per_interact(self):
            # A static CG must respond when the user's quality setting changes.
            renpy.redraw(self, 0)

        def visit(self):
            if self.quality() == "high":
                return list(self.images.values())
            if self.quality() == "static":
                return [self.base]
            return ([self.base] + [tile[0] for group in self.breath for tile in group]
                    + [tile[0] for group in self.eyes for eye in group for tile in eye]
                    + [tile[0] for tile in self.effects[:1]])

        def render(self, width, height, st, at):
            result = renpy.Render(1920, 1080)
            result.blit(renpy.render(self.base, 1920, 1080, st, at), (0, 0))
            quality = self.quality()
            if quality == "static":
                return result

            def draw(tile, opacity=1.0, dx=0.0, dy=0.0):
                image, x, y = tile
                if opacity < 1.0:
                    image = Transform(image, alpha=opacity)
                result.subpixel_blit(renpy.render(image, 1920, 1080, st, at),
                                     (x + dx, y + dy))

            for i, frames in enumerate(self.breath):
                phase = 2.0 - 2.0 * ns_cg_math.cos(st * 2.0 * ns_cg_math.pi / (3.9 + .37 * i) + i * .8)
                index = int(ns_cg_math.ceil(phase)) - 1
                if index >= 0:
                    draw(frames[index], phase / (index + 1))

            for i, group in enumerate(self.eyes):
                period = 4.4 + i * .77
                age = (st - 1.15 + i * .71) % period
                if age < .21:
                    state = 1 if .044 < age < .137 else 0
                    for eye in group:
                        draw(eye[state])

            for i, tile in enumerate(self.effects if quality == "high" else self.effects[:1]):
                opacity = .64 + .22 * ns_cg_math.sin(st * (.8 + i * .34) + i)
                # The preview drifts its second overlay, typically dust.
                dx = ns_cg_math.sin(st * .66) * 8 if i == 1 else 0
                dy = ns_cg_math.sin(st * .78) * 11 if i == 1 else 0
                draw(tile, opacity, dx, dy)

            renpy.redraw(self, 1.0 / (30.0 if quality == "high" else 15.0))
            return result

    def ns_cg(number=None, transition=Dissolve(.65), quality=None):
        """Show/hide a full-screen animated cutaway above the scene; returns None."""
        if number is None:
            renpy.hide("ns611_cg_cutaway")
        else:
            renpy.show("ns611_cg_cutaway", what=Transform(NsAnimatedCg(number, quality=quality), xsize=config.screen_width, ysize=config.screen_height, fit="contain", xalign=.5, yalign=.5), zorder=100)
        transition = _ns_transition(transition)
        if transition is not None:
            renpy.with_statement(transition, always=True)

    ns_cg_cutaway = ns_cg

    ns_v611_cg_files["cg_v6_dev_campfire_story"] = NsAnimatedCg(45)

    ns_cg_gallery_items = [
        (u"Красная лента", 1),
        (u"Метла и берёзовые ветки", 2),
        (u"9S чертит ряд", 3),
        (u"Открытая книга", 4),
        (u"Сахар у миски с кашей", 5),
        (u"Встреча у ворот", 6),
        (u"Крыльцо и разговор о рыбалке", 7),
        (u"Посылки в медпункте", 8),
        (u"Ржавая пластина", 9),
        (u"Рыбалка у лодочного сарая", 10),
        (u"Гитара у лодочного сарая", 45),
        (u"Мой сосед", 48),
        (u"Он всё равно прочитал", 53),
        (u"Что вы не сказали", 57),
        (u"Пайка антенны", 59),
        (u"Цветные мелки", 61),
        (u"Травы, чай и старый плед", 67),
    ]

screen ns_cg_preview(number, size):
    default displayed_cg = None
    if isinstance(number, (int, long)):
        if displayed_cg is None or getattr(displayed_cg, "number", None) != number:
            $ displayed_cg = NsAnimatedCg(number)
        add displayed_cg:
            id "cg_preview_image"
            xysize size
            fit "contain"
    else:
        add number:
            id "cg_preview_image"
            xysize size
            fit "contain"
