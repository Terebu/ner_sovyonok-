# -*- coding: utf-8 -*-

init python:
    import time as nier_reveal_time

    class NierRevealTiming(object):
        # Runtime-only timestamps must not travel into saves or rollback data.
        speech_started = 0.0
        speech_typing = False
        credit_started = 0.0
        speech_serial = 0
        credit_serial = 0
        speech_rendered = -1
        credit_rendered = -1

    def nier_reset_speech_reveal():
        NierRevealTiming.speech_serial += 1

    def nier_reset_credit_reveal():
        NierRevealTiming.credit_serial += 1

    def nier_speech_reveal_event(event, **kwargs):
        if not getattr(store, "nier_ui_active", False):
            return
        if event == "show_done":
            nier_reset_speech_reveal()
            NierRevealTiming.speech_typing = True
        elif event in ("slow_done", "end"):
            NierRevealTiming.speech_typing = False

    config.all_character_callbacks.append(nier_speech_reveal_event)
    config.after_load_callbacks.append(nier_reset_speech_reveal)
    config.after_load_callbacks.append(nier_reset_credit_reveal)

    def nier_update_reveal(trans, started, typing=False):
        elapsed = max(0.0, nier_reveal_time.time() - started)
        if typing and elapsed >= .60:
            # A short, faint pulse during long lines. The engine still owns typing and skip.
            pulse = (elapsed - .60) % .62
            if pulse < .11:
                elapsed = .45 + pulse
        if renpy.get_renderer_info().get("models", False):
            trans.u_nier_reveal_time = elapsed
        else:
            # Same short entrance on renderers without model shaders.
            strength = max(0.0, 1.0 - elapsed / 0.55)
            trans.xoffset = int(((-1) ** int(elapsed * 32)) * 5 * strength)
        return 1.0 / 30.0

    def nier_speech_reveal_clock(trans, st, at, typed=False):
        if NierRevealTiming.speech_rendered != NierRevealTiming.speech_serial:
            NierRevealTiming.speech_rendered = NierRevealTiming.speech_serial
            NierRevealTiming.speech_started = nier_reveal_time.time()
        return nier_update_reveal(trans, NierRevealTiming.speech_started, typed and NierRevealTiming.speech_typing)

    def nier_typed_reveal_clock(trans, st, at):
        return nier_speech_reveal_clock(trans, st, at, typed=True)

    def nier_credit_reveal_clock(trans, st, at):
        if NierRevealTiming.credit_rendered != NierRevealTiming.credit_serial:
            NierRevealTiming.credit_rendered = NierRevealTiming.credit_serial
            NierRevealTiming.credit_started = nier_reveal_time.time()
        return nier_update_reveal(trans, NierRevealTiming.credit_started)

    renpy.register_shader("nier.text_reveal", variables="""
        uniform sampler2D tex0;
        uniform float u_nier_reveal_time;
        uniform vec2 u_model_size;
        varying vec2 v_tex_coord;
    """, fragment_functions="""
        float nier_text_noise(vec2 p) {
            return fract(sin(dot(p, vec2(91.7, 283.3))) * 43758.5453);
        }
        vec4 nier_text_sample(sampler2D image, vec2 uv) {
            float inside = step(0.0, uv.x) * step(uv.x, 1.0);
            return texture2D(image, clamp(uv, 0.0, 1.0)) * inside;
        }
    """, fragment_300="""
        // The final frame is the untouched original texture and text color.
        if (u_nier_reveal_time >= 0.60) {
            gl_FragColor = texture2D(tex0, v_tex_coord);
        } else {
            float nr_t = u_nier_reveal_time;
            float nr_power = 1.0 - smoothstep(0.16, 0.60, nr_t);
            float nr_tick = floor(nr_t * 32.0);
            float nr_band = floor(v_tex_coord.y * u_model_size.y / 4.0);
            float nr_noise = nier_text_noise(vec2(nr_band, nr_tick));
            vec2 nr_uv = v_tex_coord;
            nr_uv.x += (nr_noise - 0.5) * 16.0 * nr_power / max(1.0, u_model_size.x);
            vec4 nr_base = nier_text_sample(tex0, nr_uv);

            // Colored echoes live outside the original glyph, preserving alpha.
            float nr_split = 4.0 * nr_power / max(1.0, u_model_size.x);
            float nr_red = nier_text_sample(tex0, nr_uv + vec2(nr_split, 0.0)).a;
            float nr_blue = nier_text_sample(tex0, nr_uv - vec2(nr_split, 0.0)).a;
            nr_red = max(0.0, nr_red - nr_base.a) * nr_power * 0.72;
            nr_blue = max(0.0, nr_blue - nr_base.a) * nr_power * 0.72;
            float nr_alpha = max(nr_base.a, max(nr_red, nr_blue));
            vec3 nr_rgb = nr_base.rgb + vec3(0.85, 0.19, 0.29) * nr_red + vec3(0.16, 0.68, 0.76) * nr_blue;

            float nr_tile = nier_text_noise(vec2(floor(v_tex_coord.x * u_model_size.x / 12.0), nr_band + nr_tick));
            float nr_dropout = 1.0 - step(0.84, nr_tile) * 0.65 * nr_power;
            float nr_fade = smoothstep(0.0, 0.045, nr_t);
            gl_FragColor = vec4(min(nr_rgb, vec3(nr_alpha)), nr_alpha) * nr_dropout * nr_fade;
        }
    """)

transform nier_speech_text_reveal:
    mesh (renpy.get_renderer_info().get("models", False))
    shader ("nier.text_reveal" if renpy.get_renderer_info().get("models", False) else None)
    function nier_speech_reveal_clock

transform nier_credit_text_reveal:
    mesh (renpy.get_renderer_info().get("models", False))
    shader ("nier.text_reveal" if renpy.get_renderer_info().get("models", False) else None)
    function nier_credit_reveal_clock

transform nier_typed_text_reveal:
    mesh (renpy.get_renderer_info().get("models", False))
    shader ("nier.text_reveal" if renpy.get_renderer_info().get("models", False) else None)
    function nier_typed_reveal_clock
