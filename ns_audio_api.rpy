# -*- coding: utf-8 -*-
default ns_audio_channels = {}

init 40 python:
    import math as ns_audio_math
    from renpy.compat import basestring as ns_audio_string

    ns_audio_control_channels = ("music", "ambience", "sound", "nier_crowd")

    def _ns_audio_number(value, name, limit=None):
        if isinstance(value, bool):
            raise ValueError(name + " must be a number")
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise ValueError(name + " must be a number")
        if ns_audio_math.isnan(value) or ns_audio_math.isinf(value) or value < 0 or (limit is not None and value > limit):
            raise ValueError(name + " is outside the allowed range")
        return value

    def _ns_audio_options(volume, fadein, fadeout, loop, restart):
        if not isinstance(loop, bool) or not isinstance(restart, bool):
            raise ValueError("loop and restart must be True or False")
        return (_ns_audio_number(volume, "volume", 1.0),
                _ns_audio_number(fadein, "fadein"),
                _ns_audio_number(fadeout, "fadeout"))

    def _ns_audio_resolve(cue, files, gains):
        if not isinstance(cue, ns_audio_string):
            raise ValueError("Audio cue must be a library key or a game-relative file path")
        path = files.get(cue, cue)
        if not renpy.loadable(path):
            raise ValueError("Audio file not found for cue " + repr(cue))
        return path, _ns_audio_number(gains.get(cue, 1.0), "library gain", 1.0)

    def _ns_audio_state(channel, state):
        channels = dict(store.ns_audio_channels)
        channels[channel] = dict(state)
        store.ns_audio_channels = channels

    def _ns_audio_apply_volume(channel, delay=0, location=None):
        state = store.ns_audio_channels.get(channel, {})
        level = state.get("channel_volume", 1.0) if channel == "sound" else state.get("volume", 1.0)
        if channel in ("ambience", "nier_crowd"):
            location = location if location is not None else (getattr(store, "ns_v33_background", None) or "")
            level *= .08 if location.startswith("int_") else 1.0
        current = renpy.audio.audio.get_channel(channel).get_context().secondary_volume
        if current != level:
            renpy.music.set_volume(level, delay=delay, channel=channel)

    def _ns_audio_play(cue, path, channel, gain, volume, fadein, fadeout, loop, restart=False):
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        previous = store.ns_audio_channels.get(channel, {})
        state = dict(cue=cue, path=path, gain=gain, volume=volume, loop=loop,
                     active=True, paused=False, channel_volume=previous.get("channel_volume", 1.0))
        same = (previous.get("path") == path and previous.get("loop") == loop
                and previous.get("gain") == gain and renpy.music.get_playing(channel=channel) == path)
        _ns_audio_state(channel, state)
        _ns_audio_apply_volume(channel, delay=(fadein if same and not restart else 0))
        if same and not restart and (channel != "sound" or previous.get("volume") == volume):
            renpy.music.set_pause(False, channel=channel)
            return
        relative = gain * volume if channel == "sound" else gain
        renpy.music.play(path, channel=channel, loop=loop, fadein=fadein,
                         fadeout=(0 if restart else fadeout), if_changed=False,
                         relative_volume=relative)

    def ns_audio_volume(channel, volume, delay=.4):
        if channel not in ns_audio_control_channels:
            raise ValueError("Unsupported audio channel " + repr(channel))
        volume = _ns_audio_number(volume, "volume", 1.0)
        delay = _ns_audio_number(delay, "delay")
        state = dict(store.ns_audio_channels.get(channel, {}))
        state["channel_volume" if channel == "sound" else "volume"] = volume
        _ns_audio_state(channel, state)
        _ns_audio_apply_volume(channel, delay)

    def ns_audio_stop(channel, fadeout=.5):
        if not renpy.music.channel_defined(channel):
            raise ValueError("Unknown audio channel " + repr(channel))
        fadeout = _ns_audio_number(fadeout, "fadeout")
        if channel in ns_audio_control_channels:
            state = dict(store.ns_audio_channels.get(channel, {}))
            state.update(active=False, paused=False)
            _ns_audio_state(channel, state)
        if channel == "ambience":
            store.ns_active_ambience_cue = "STOP"
        if channel == "music":
            store.ns_v611_last_underscore = None
        renpy.music.stop(channel=channel, fadeout=fadeout)

    def ns_audio_pause(channel, paused=True):
        if channel not in ns_audio_control_channels or not isinstance(paused, bool):
            raise ValueError("Use a supported channel and paused=True or False")
        state = dict(store.ns_audio_channels.get(channel, {}))
        state["paused"] = paused
        _ns_audio_state(channel, state)
        renpy.music.set_pause(paused, channel=channel)

    def ns_audio_restore():
        for channel in ns_audio_control_channels:
            _ns_audio_apply_volume(channel)
        ambience = store.ns_audio_channels.get("ambience", {})
        if "active" in ambience or ambience.get("path"):
            for channel in ("ambience", "nier_crowd"):
                state = dict(store.ns_audio_channels.get(channel, {}))
                if state.get("active") and state.get("loop"):
                    _ns_audio_play(state["cue"], state["path"], channel, state["gain"],
                                   state["volume"], .25, 0, True, True)
                    if state.get("paused"):
                        ns_audio_pause(channel)
                elif not state.get("active"):
                    renpy.music.stop(channel=channel)
            return
        cue = getattr(store, "ns_active_ambience_cue", None)
        location = getattr(store, "ns_v33_background", None) or ""
        if cue is None:
            if location in ("int_bus", "int_bus_people_day", "int_bus_people_sunset", "int_bus_window_sunset"):
                cue = "ns_amb_bus"
            elif location in ("ext_bus", "ext_bus_sunset") and store.ns_v611_scene == "V3P00":
                cue = "ns_amb_departure"
        if cue is not None:
            ns_v611_amb(cue, fadein=.25, fadeout=0, restart=True)

