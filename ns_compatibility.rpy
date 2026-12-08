# -*- coding: utf-8 -*-
# Compatibility only. New scripts use native commands and the current public API.
init 50 python:
    def ns_v33_show(person, mood, position):
        # Saved/legacy calls keep their original argument names.
        ns_show(person, emotion=mood, position=position)

    ns_v33_hide = ns_hide
    ns_revision_stage = ns_stage

    def ns_v611_bg(key, mode, keep_cast=False):
        ns_background(key, transition=_ns_transition(mode), keep_cast=keep_cast)

    def ns_v611_cg(cue, mode):
        # Compatibility with the older full-scene CG API, distinct from cutaways.
        transition = _ns_transition(mode)
        people, moods, positions = list(store.ns_d1_cast), dict(store.ns_revision_moods), dict(store.ns_revision_positions)
        if cue == "OFF":
            store.ns_v33_cg = None
            renpy.scene()
            if store.ns_v33_background:
                operations = [("bg", "v611_" + store.ns_v33_background, True)]
                operations += [("show", p, moods.get(p,"neutral"), positions.get(p,.5)) for p in people]
                ns_stage(operations, transition)
            return
        store.ns_v33_cg = cue
        renpy.scene()
        renpy.show("black")
        cg = ns_v611_cg_files.get(cue)
        if cg:
            renpy.show("ns611_cg", what=renpy.easy.displayable(cg))
        if transition is not None:
            renpy.with_statement(transition, always=True)

    ns_v611_reveal_opening = ns_reveal_opening


    # Old global names remain valid for saved actions and legacy scripts.
    ns_v611_amb = ns_play_ambience
    ns_v611_music = ns_play_music
    ns_v611_sfx = ns_play_sound
    ns_audio_volume = ns_set_volume
    ns_audio_stop = ns_stop_audio
    ns_audio_pause = ns_pause_audio
    ns_audio_restore = ns_restore_audio

    def ns_gallery_play_track(track):
        renpy.music.play(ns611_ost_path + track + ".ogg", channel="music",
                         loop=True, fadeout=.35, fadein=.35,
                         relative_volume=ns_v611_music_gains.get(track, .60), if_changed=True)

    def ns_gallery_resume_menu():
        renpy.music.play(nier_menu_music, channel="music", loop=True,
                         fadeout=.35, fadein=.45, relative_volume=ns_edition_menu_gain, if_changed=True)


    ns_reset_day1 = ns_reset_story
    ns_v33_reset = ns_reset_story
