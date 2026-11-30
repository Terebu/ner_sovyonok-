# -*- coding: utf-8 -*-
default persistent.ns_sprite_reduce_fx = False

# NieR: Совёнок. Независимый модуль анимации спрайтов.
init -9 python:
    import math as ns_sprite_math

    class NsSpriteIdle(renpy.Displayable):
        def __init__(self, size, bottom, origin, frames, calm, seed, **properties):
            super(NsSpriteIdle, self).__init__(**properties)
            self.sprite_size = size
            self.sole = bottom - 1
            self.origin = origin
            self.frames = frames
            self.calm = calm
            self.seed = seed

        def visit(self):
            return [self.frames[0][3]]

        def per_interact(self):
            # Обновляет спрайт при переключении настройки в меню.
            renpy.redraw(self, 0)

        def blink_frame(self, clock):
            if len(self.frames) == 1:
                return 0
            phase = (clock + self.seed * 0.61) % 13.7
            for moment in (1.7, 5.55, 5.89, 10.65):
                elapsed = phase - moment
                if 0.0 <= elapsed < 0.19:
                    return 2 if 0.042 <= elapsed < 0.124 else 1
            return 0

        def wind_frame(self, clock):
            if self.calm:
                return 3
            wave = ns_sprite_math.sin(clock * 2.53 + self.seed * 0.79)
            gust = ns_sprite_math.sin(clock * 1.07 + self.seed * 0.53)
            return int(round(3.0 + (0.79 * wave + 0.21 * gust) * 3.0))

        def render(self, width, height, st, at):
            sw, sh = self.sprite_size
            reduce_fx = bool(persistent.ns_sprite_reduce_fx)
            face_frame = 0 if reduce_fx else self.blink_frame(at)
            wind_frame = 3 if reduce_fx else self.wind_frame(at)
            frame = self.frames[face_frame][wind_frame]
            tile = renpy.render(frame, sw, sh, st, at)
            pose = renpy.Render(sw, sh)
            pose.blit(tile, self.origin)

            if reduce_fx:
                return pose

            # Дыхание сохраняет исходный холст и положение подошв.
            phase = at * (1.34 + self.seed * 0.021) + self.seed * 0.71
            yscale = 1.0 + 0.0031 * (0.5 - 0.5 * ns_sprite_math.cos(phase))
            breathed = renpy.Render(sw, sh)
            breathed.blit(pose, (0, 0))
            breathed.zoom(1.0, yscale)
            result = renpy.Render(sw, sh)
            result.subpixel_blit(breathed, (0, self.sole * (1.0 - yscale)))
            renpy.redraw(self, 1.0 / 45.0)
            return result
