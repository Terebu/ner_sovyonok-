# -*- coding: utf-8 -*-
# Only logical channel levels are ours. Playback/loops/pause belong to Ren'Py.
default ns_audio_levels = None

init 40 python:
    import math as ns_audio_math
    from renpy.compat import basestring as ns_audio_string

    ns_sound_files = ns_v611_sfx_files
    ns_sound_gains = ns_v611_sfx_gains

    ns_audio_control_channels = ("music", "ambience", "sound", "nier_crowd")
    ns_room_sensitive_audio = set([ns_bus_nature, ns_pioneer_chatter] + [
        path for cue, path in ns_v611_ambience_files.items()
        if cue not in ("ambience_dining_hall_full", "ambience_library_day",
                       "ambience_medstation_inside_day") and not cue.startswith("ambience_int_")])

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
                _ns_audio_number(fadein, "fadein"), _ns_audio_number(fadeout, "fadeout"))

    def _ns_audio_resolve(cue, files, gains):
        if not isinstance(cue, ns_audio_string):
            raise ValueError("Use a library key or game-relative file path")
        path = files.get(cue, cue)
        if not renpy.loadable(path):
            raise ValueError("Audio file not found: " + repr(cue))
        return path, _ns_audio_number(gains.get(cue, 1.0), "library gain", 1.0)

    def _ns_audio_apply_volume(channel, delay=0, location=None, path=None):
        level = (store.ns_audio_levels or {}).get(channel, 1.0)
        path = path or renpy.music.get_playing(channel=channel)
        location = location if location is not None else (getattr(store, "ns_v33_background", None) or "")
        if channel in ("ambience", "nier_crowd") and path in ns_room_sensitive_audio and location.startswith("int_"):
            level *= .08
        if renpy.audio.audio.get_channel(channel).context.secondary_volume != level:
            renpy.music.set_volume(level, delay=delay, channel=channel)

    def _ns_play_track(cue, path, channel, gain, volume, fadein, fadeout, loop, restart=False):
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        relative = gain * volume
        _ns_audio_apply_volume(channel, path=path)
        same = (renpy.music.get_playing(channel=channel) == path
                and (renpy.music.get_loop(channel=channel) or []) == ([path] if loop else []))
        if same and not restart:
            # 7.4 has no public live relative-volume setter. Keep this version-specific
            # bridge here: update native context/loop entries, never a second queue.
            with renpy.audio.audio.lock:
                native = renpy.audio.audio.get_channel(channel)
                context = native.copy_context()
                old_gain = context.tertiary_volume
                context.tertiary_volume = relative
                base = context.secondary_volume
                if relative > 0 and fadein:
                    native.set_secondary_volume(base * old_gain / relative, 0)
                native.set_secondary_volume(base, fadein if relative > 0 else 0)
                for queued in native.queue:
                    if queued.filename == path:
                        queued.relative_volume = relative
            renpy.music.set_pause(False, channel=channel)
            return
        renpy.music.play(path, channel=channel, loop=loop, fadein=fadein,
                         fadeout=(0 if restart else fadeout), relative_volume=relative)

    def ns_set_volume(channel, volume, delay=.4):
        """Set a channel fader (0..1), independently of recording and mixer gains. Returns None."""
        if channel not in ns_audio_control_channels:
            raise ValueError("Unsupported audio channel " + repr(channel))
        volume = _ns_audio_number(volume, "volume", 1.0)
        delay = _ns_audio_number(delay, "delay")
        levels = dict(store.ns_audio_levels or {})
        levels[channel] = volume
        store.ns_audio_levels = levels
        _ns_audio_apply_volume(channel, delay)

    def ns_stop_audio(channel, fadeout=.5):
        """Native stop; no saved active flag can resurrect the recording. Returns None."""
        fadeout = _ns_audio_number(fadeout, "fadeout")
        if not renpy.music.channel_defined(channel):
            raise ValueError("Unknown channel " + repr(channel))
        if channel == "music":
            store.ns_v611_last_underscore = None
        renpy.music.stop(channel=channel, fadeout=fadeout)

    def ns_pause_audio(channel, paused=True):
        """Pause/resume the native channel; its context handles save/rollback. Returns None."""
        if channel not in ns_audio_control_channels or not isinstance(paused, bool):
            raise ValueError("Use a supported channel and paused=True/False")
        renpy.music.set_pause(paused, channel=channel)

    def ns_restore_audio():
        """Migrate RC4.2 levels once, then restore only native looping contexts. Returns None."""
        if store.ns_audio_levels is None:
            levels = {}
            for channel, old in getattr(store, "ns_audio_channels", {}).items():
                if channel not in ns_audio_control_channels:
                    continue
                levels[channel] = old.get("channel_volume", 1.0)
                native = renpy.audio.audio.get_channel(channel)
                if channel != "sound" and old.get("path") in native.context.last_filenames:
                    native.copy_context().tertiary_volume *= old.get("volume", 1.0)
            store.ns_audio_levels = levels
        # A retired dictionary is read only for migration, never playback authority.
        if hasattr(store, "ns_audio_channels"):
            store.ns_audio_channels = {}
        for channel in ns_audio_control_channels:
            native = renpy.audio.audio.get_channel(channel)
            context = native.context
            paths, relative, paused = list(context.last_filenames), context.tertiary_volume, context.pause
            _ns_audio_apply_volume(channel, path=paths[0] if paths else None)
            if paths:
                renpy.music.play(paths, channel=channel, loop=True, fadeout=0,
                                 fadein=.25, relative_volume=relative)
                renpy.music.set_pause(paused, channel=channel)

    def ns_play_ambience(cue, volume=1.0, fadein=.9, fadeout=None, loop=True,
                    restart=False, crowd_volume=None):
        """Play calibrated ambience/composition; volume is recording gain, returns None."""
        fadeout = (.45 if cue == "STOP" else .85) if fadeout is None else fadeout
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if crowd_volume is not None:
            crowd_volume = _ns_audio_number(crowd_volume, "crowd_volume", 1.0)
        if cue == "STOP":
            ns_audio_stop("ambience", fadeout)
            ns_audio_stop("nier_crowd", fadeout)
            return
        nature_cue = "ns_amb_bus" if cue == "ns_amb_departure" else cue
        path, gain = _ns_audio_resolve(nature_cue, ns_v611_ambience_files, ns_v611_amb_gains)
        if cue == "ns_amb_departure":
            crowd = volume if crowd_volume is None else crowd_volume
            _ns_play_track(cue, ns_pioneer_chatter, "nier_crowd", ns_v611_amb_gains[cue],
                           crowd, fadein, fadeout, loop, restart)
        elif cue != "ns_amb_bus" or store.ns_v33_background not in ("int_bus_people_day", "int_bus_people_sunset", "int_bus_window_sunset"):
            ns_audio_stop("nier_crowd", fadeout)
        elif crowd_volume is not None:
            _ns_play_track(cue, ns_pioneer_chatter, "nier_crowd", ns_v611_amb_gains["ns_amb_departure"], crowd_volume, fadein, fadeout, loop, False)
        _ns_play_track(nature_cue, path, "ambience", gain, volume, fadein, fadeout, loop, restart)

    def ns_play_music(cue, direction=None, volume=1.0, fadein=None,
                      fadeout=None, loop=False, restart=False):
        """Play one musical intention; scene mapping and pauses are preserved. Returns None."""
        if not isinstance(cue, ns_audio_string):
            raise ValueError("Music cue must be a library key or a game-relative file path")
        legacy_kind = None
        legacy_time = None
        if direction is not None:
            if not isinstance(direction, ns_audio_string):
                raise ValueError("Use direction='fadein 2' or keyword arguments")
            parts = direction.split()
            if len(parts) != 2 or parts[0] not in ("fadein", "fadeout"):
                raise ValueError("direction must be 'fadein N' or 'fadeout N'")
            legacy_kind, legacy_time = parts[0], _ns_audio_number(parts[1], "direction time")
        if fadein is None:
            fadein = legacy_time if legacy_kind == "fadein" else .6
        if fadeout is None:
            fadeout = legacy_time if legacy_kind == "fadeout" else (.6 if cue == "STOP" else .45 if cue.startswith("dev_") else 1.5)
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if cue == "STOP":
            ns_audio_stop("music", fadeout)
            return
        track = ns611_ost_scenes.get(store.ns_v611_scene, {}).get(cue, ns611_ost_defaults.get(cue))
        if track is None:
            path, gain = _ns_audio_resolve(cue, {}, {})
            track = path
        else:
            path = ns611_ost_path + track + ".ogg"
            path, gain = _ns_audio_resolve(path, {}, {path: ns_v611_music_gains[track]})
        if (not cue.startswith("dev_") and not restart and not loop
                and store.ns_v611_last_underscore in (track, path)
                and renpy.music.get_playing(channel="music") is None):
            return
        _ns_play_track(cue, path, "music", gain, volume, fadein, fadeout, loop, restart)
        store.ns_v611_last_underscore = None if cue.startswith("dev_") else path

    def ns_play_sound(cue, volume=1.0, fadein=0, fadeout=0, loop=False, restart=True):
        """Play a calibrated effect using the native sound channel. Returns None."""
        volume, fadein, fadeout = _ns_audio_options(volume, fadein, fadeout, loop, restart)
        if cue == "STOP":
            ns_audio_stop("sound", fadeout)
            return
        path, gain = _ns_audio_resolve(cue, ns_v611_sfx_files, ns_v611_sfx_gains)
        _ns_play_track(cue, path, "sound", gain, volume, fadein, fadeout, loop, restart)

    # Old global names remain valid for saved actions and legacy scripts.
    ns_v611_amb = ns_play_ambience
    ns_v611_music = ns_play_music
    ns_v611_sfx = ns_play_sound
    ns_audio_volume = ns_set_volume
    ns_audio_stop = ns_stop_audio
    ns_audio_pause = ns_pause_audio
    ns_audio_restore = ns_restore_audio
