# -*- coding: utf-8 -*-

# A live screen effect, independent of the loop baked into the background video.
# Samples the existing Movie texture; does not start a second video decoder.
init python:
    renpy.register_shader("nier.menu_signal", variables="""
        uniform sampler2D tex0;
        uniform float u_nier_time;
        uniform vec2 u_model_size;
        varying vec2 v_tex_coord;
    """, fragment_functions="""
        float nier_hash(vec2 p) {
            return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453);
        }
    """, fragment_300="""
        vec2 nier_uv = v_tex_coord;
        vec2 nier_center = nier_uv * 2.0 - 1.0;
        float nier_radius = dot(nier_center, nier_center);
        // Very slight screen curvature, with a restrained edge vignette.
        nier_uv = clamp(0.5 + (nier_uv - 0.5) * (1.0 + nier_radius * 0.004), 0.001, 0.999);

        float nier_cycle = mod(u_nier_time, 5.7);
        float nier_burst = step(1.80, nier_cycle) * (1.0 - step(2.04, nier_cycle));
        float nier_tick = floor(u_nier_time * 24.0);
        float nier_band = floor(nier_uv.y * 38.0);
        float nier_noise = nier_hash(vec2(nier_band, nier_tick));
        float nier_mask = step(0.62, nier_noise) * nier_burst;

        // Displace narrow horizontal strips, then momentarily lose X resolution.
        nier_uv.x += (nier_noise - 0.5) * 0.035 * nier_mask;
        float nier_pixel_x = floor(nier_uv.x * 180.0) / 180.0;
        nier_uv.x = mix(nier_uv.x, nier_pixel_x, nier_mask * 0.45);
        nier_uv = clamp(nier_uv, 0.001, 0.999);

        float nier_split = 0.00025 * nier_radius + nier_mask * 0.0035;
        vec4 nier_base = texture2D(tex0, nier_uv);
        vec3 nier_color = vec3(
            texture2D(tex0, clamp(nier_uv + vec2(nier_split, 0.0), 0.001, 0.999)).r,
            nier_base.g,
            texture2D(tex0, clamp(nier_uv - vec2(nier_split, 0.0), 0.001, 0.999)).b);
        float nier_gray = dot(nier_color, vec3(0.299, 0.587, 0.114));
        nier_color = mix(nier_color, vec3(nier_gray), 0.04 + 0.22 * nier_burst);

        // Sparse corruption blocks confined to the short glitch burst.
        float nier_block = nier_hash(vec2(floor(nier_uv.x * 64.0) + nier_tick, nier_band));
        nier_color *= 1.0 - step(0.965, nier_block) * nier_mask * 0.45;
        float nier_scan = 0.988 + 0.012 * sin(v_tex_coord.y * u_model_size.y * 3.14159265);
        float nier_vignette = 1.0 - 0.095 * nier_radius;
        gl_FragColor = vec4(nier_color * nier_scan * nier_vignette, nier_base.a);
    """)

    def nier_signal_clock(trans, st, at):
        trans.u_nier_time = st
        return 1.0 / 30.0

transform nier_signal_effect:
    mesh True
    shader "nier.menu_signal"
    function nier_signal_clock

transform nier_signal_sweep:
    alpha 0.0
    ypos -0.06
    pause 0.8
    alpha 0.07
    linear 5.0 ypos 1.03
    alpha 0.0
    pause 3.6
    repeat

screen nier_signal_background():
    fixed:
        id "nier_menu_video_background"
        at ns_v611_menu_fade
        # Keep working with the legacy renderer, which cannot run model shaders.
        if not persistent.ns_menu_motion:
            add "nier_menu_background_static" id "nier_menu_static_frame"
        elif renpy.get_renderer_info().get("models", False):
            add "nier_menu_background" at nier_signal_effect
        else:
            add "nier_menu_background"
        add "mods/Nier sovyonok/ui/signal_grid.webp":
            xysize (config.screen_width, config.screen_height)
        if persistent.ns_menu_motion:
            add Solid("#eee7d3"):
                xsize config.screen_width
                ysize int(config.screen_height * 0.025)
                at nier_signal_sweep
