# -*- coding: utf-8 -*-

# Original Everlasting Summer OST, Sergey Eybog / Bright Side.
# Use the installed game's archive; no duplicate audio files are required.
define ns_music_memories = "mods/Nier sovyonok/audio/ost/remembering_all_the_good_times.ogg"
define ns_music_routine = "mods/Nier sovyonok/audio/ost/gentle_breeze.ogg"
define ns_music_farewell = "mods/Nier sovyonok/audio/ost/lullaby.ogg"


# Kenney CC0 effects. Source pages and original license texts live in audio/ui.
# Files are gain-adjusted so UI sounds sit below the music and dialogue ambience.
define ns_ui_hover = "mods/Nier sovyonok/audio/ui/hover.ogg"
define ns_ui_click = "mods/Nier sovyonok/audio/ui/click.ogg"
define ns_ui_confirm = "mods/Nier sovyonok/audio/ui/confirm.ogg"
define ns_ui_start = "mods/Nier sovyonok/audio/ui/start.ogg"

default ns_active_ambience_cue = None

init python:
    renpy.music.register_channel("nier_intro", mixer="sfx", loop=False)
    renpy.music.register_channel("nier_crowd", mixer="nier_ambience", loop=True)


# Track gain is independent of the user's saved mixer preferences.
define ns_ambience_gain = 0.35
define ns_bus_exterior_gain = 0.07
define ns_pioneer_chatter = "mods/Nier sovyonok/audio/ambience/pioneer_chatter.ogg"
define ns_bus_nature = "mods/Nier sovyonok/audio/ambience/nature_through_bus.ogg"
define ns_music_gain = 0.8
define ns_bus_effect_gain = 0.40

init python:
    _preferences.volumes.setdefault("nier_ambience", _preferences.volumes.get("voice", 0.75))
    _preferences.mute.setdefault("nier_ambience", False)

    class NierAudioScope(object):
        # Runtime routing only; never restore mixer preferences from a save slot.
        previous = {}
        previous_volumes = {}
        outside_mixers = {}
        outside_volumes = {}
        bindings = {"music": "nier_music", "sound": "nier_sfx",
                    "audio": "nier_sfx", "ambience": "nier_ambience",
                    "nier_intro": "nier_sfx"}

    def ns_room_ambience(location):
        for channel in ("ambience", "nier_crowd"):
            _ns_audio_apply_volume(channel, delay=.65, location=location)

    def nier_sync_audio(active):
        if active:
            if not NierAudioScope.previous_volumes:
                for channel in ns_audio_control_channels:
                    NierAudioScope.previous_volumes[channel] = renpy.audio.audio.get_channel(channel).get_context().secondary_volume
            # Original BL's ambience channel uses the voice mixer, not sfx.
            for target, source in [("nier_music", "music"), ("nier_sfx", "sfx"),
                                   ("nier_ambience", "voice")]:
                _preferences.volumes.setdefault(target, _preferences.volumes.get(source, 1.0))
                _preferences.mute.setdefault(target, _preferences.mute.get(source, False))
            for channel, target in NierAudioScope.bindings.items():
                current = renpy.audio.audio.get_channel(channel).mixer
                if current != target:
                    NierAudioScope.previous[channel] = current
                    renpy.music.set_mixer(channel, target)
        else:
            leaving = bool(NierAudioScope.previous or NierAudioScope.previous_volumes)
            for channel, original in NierAudioScope.previous.items():
                renpy.music.set_mixer(channel, original)
            NierAudioScope.previous.clear()
            for channel, original in NierAudioScope.previous_volumes.items():
                renpy.music.set_volume(original, delay=.4, channel=channel)
            NierAudioScope.previous_volumes.clear()
            for channel in NierAudioScope.bindings:
                NierAudioScope.outside_mixers[channel] = renpy.audio.audio.get_channel(channel).mixer
            for channel in ns_audio_control_channels:
                NierAudioScope.outside_volumes[channel] = renpy.audio.audio.get_channel(channel).get_context().secondary_volume
            renpy.music.stop(channel="nier_intro")
            renpy.music.stop(channel="nier_crowd")
            if leaving:
                renpy.save_persistent()

    def ns_restore_audio_after_load():
        if not getattr(store, "nier_ui_active", False) or getattr(store, "main_menu", False):
            return
        ns_audio_restore()
