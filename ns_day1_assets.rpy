# -*- coding: utf-8 -*-

define ns_twob = Character("ns_name('twob')", dynamic=True, screen="say")
define ns_nines = Character("ns_name('nines')", dynamic=True, screen="say")
define ns_a2 = Character("ns_name('a2')", dynamic=True, screen="say")
define ns_white = Character("ns_name('white')", dynamic=True, screen="say")
define ns_sixo = Character("ns_name('sixo')", dynamic=True, screen="say")
define ns_twentyone = Character("ns_name('twentyone')", dynamic=True, screen="say")
define ns_devola = Character("ns_name('devola')", dynamic=True, screen="say")
define ns_popola = Character("ns_name('popola')", dynamic=True, screen="say")
# A nameless extra: never a redacted identity.
define ns_pioneer = Character(u"Пионер", screen="say")

default r_nines = ns_state_copy.deepcopy(ns_story_defaults['r_nines'])
default r_twob = ns_state_copy.deepcopy(ns_story_defaults['r_twob'])
default r_a2 = ns_state_copy.deepcopy(ns_story_defaults['r_a2'])
default r_white = ns_state_copy.deepcopy(ns_story_defaults['r_white'])
default r_sixo = ns_state_copy.deepcopy(ns_story_defaults['r_sixo'])
default r_twentyone = ns_state_copy.deepcopy(ns_story_defaults['r_twentyone'])
default r_devola = ns_state_copy.deepcopy(ns_story_defaults['r_devola'])
default r_popola = ns_state_copy.deepcopy(ns_story_defaults['r_popola'])
default first_visit_d1 = ns_state_copy.deepcopy(ns_story_defaults['first_visit_d1'])
default lunch_d1 = ns_state_copy.deepcopy(ns_story_defaults['lunch_d1'])
default work_d1 = ns_state_copy.deepcopy(ns_story_defaults['work_d1'])
default nines_first_friendship = ns_state_copy.deepcopy(ns_story_defaults['nines_first_friendship'])
default twob_respect_work = ns_state_copy.deepcopy(ns_story_defaults['twob_respect_work'])
default a2_first_contact = ns_state_copy.deepcopy(ns_story_defaults['a2_first_contact'])
default commander_first_task = ns_state_copy.deepcopy(ns_story_defaults['commander_first_task'])
default library_known = ns_state_copy.deepcopy(ns_story_defaults['library_known'])
default met_a2 = ns_state_copy.deepcopy(ns_story_defaults['met_a2'])
default met_sixo = ns_state_copy.deepcopy(ns_story_defaults['met_sixo'])
default met_twentyone = ns_state_copy.deepcopy(ns_story_defaults['met_twentyone'])
default ns_d1_cast = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_cast'])
default ns_d1_distances = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_distances'])
default ns_d1_time = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_time'])
default ns_d1_scene_name = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_scene_name'])
default ns_d1_finished = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_finished'])
default ns_d1_music = ns_state_copy.deepcopy(ns_story_defaults['ns_d1_music'])

init python:
    ns_d1_bg_files = {
        "bus": "int_bus", "gate": "ext_camp_entrance_day",
        "square": "ext_square_day", "houses": "ext_houses_day",
        "admin_out": "ext_house_of_mt_day", "admin": "int_house_of_mt_day",
        "cabin": "int_house_of_un_day", "cabin_night": "int_house_of_un_night",
        "dining_out": "ext_dining_hall_near_day", "dining": "int_dining_hall_people_day",
        "library": "int_library_day", "radio": "int_clubs_male_day",
        "music": "int_musclub_day", "sports": "ext_playground_day",
        "medical": "int_aidpost_day", "sunset": "ext_square_sunset",
        "party": "ext_square_night_party", "night": "ext_square_night",
        "stage": "ext_stage_normal_night",
    }
    for ns_bg_key, ns_bg_file in ns_d1_bg_files.items():
        renpy.image("ns_d1_bg " + ns_bg_key, "images/bg/" + ns_bg_file + ".jpg")

    # All expressions of a character use one intact, consistent body base.
    # The source 2B idle-neutral PNG is truncated; arms_crossed is a valid
    # alternate base (the README confirms this base actually has lowered arms).
    ns_d1_sprite_sets = {
        "twob": ("2B_Emotion_Sprites", "2b", "arms_crossed"),
        "nines": ("9S_Sprites", "9s", "idle"),
        "a2": ("A2_Complete_Sprites", "a2", "idle"),
        "white": ("Commander_White_Complete_Sprites", "commander_white", "idle"),
        "sixo": ("6O_Complete_Sprites", "6o", "idle"),
        "twentyone": ("21O_Complete_Sprites", "21o", "idle"),
        "devola": ("Devola_Complete_Sprites", "devola", "idle"),
        "popola": ("Popola_Complete_Sprites", "popola", "idle"),
    }
    ns_d1_emotion_names = {
        "twob": {"smile": "soft_smile", "blush": "blush", "strict": "strict", "annoyed": "annoyed", "surprised": "surprised", "thoughtful": "thoughtful"},
        "nines": {"smile": "gentle_smile", "blush": "embarrassed", "strict": "thoughtful", "annoyed": "worried", "surprised": "surprised", "thoughtful": "thoughtful"},
        "a2": {"smile": "smirking", "blush": "embarrassed", "strict": "skeptical", "annoyed": "annoyed", "surprised": "skeptical", "thoughtful": "skeptical"},
        "white": {"smile": "slight_smile", "blush": "embarrassed", "strict": "strict", "annoyed": "displeased", "surprised": "surprised", "thoughtful": "thoughtful"},
        "sixo": {"smile": "happy", "blush": "embarrassed", "strict": "curious", "annoyed": "upset", "surprised": "surprised", "thoughtful": "curious"},
        "twentyone": {"smile": "subtle_smile", "blush": "embarrassed", "strict": "strict", "annoyed": "annoyed", "surprised": "surprised", "thoughtful": "thoughtful"},
        "devola": {"smile": "cheerful", "blush": "embarrassed", "strict": "serious", "annoyed": "serious", "surprised": "surprised", "thoughtful": "sly_smile"},
        "popola": {"smile": "gentle_smile", "blush": "embarrassed", "strict": "annoyed", "annoyed": "annoyed", "surprised": "worried", "thoughtful": "thoughtful"},
    }
    # Distinguish a smile from laughter using the supplied, unused faces.
    ns_d1_emotion_names["twob"]["laugh"] = "soft_smile"
    ns_d1_emotion_names["nines"]["laugh"] = "happy"
    ns_d1_emotion_names["a2"].update({"laugh": "smirking", "angry": "angry", "soft_smile": "gentle_smile"})
    ns_d1_emotion_names["sixo"]["laugh"] = "delighted"
    ns_d1_emotion_names["devola"]["laugh"] = "laughing"
    ns_d1_emotion_names["popola"]["laugh"] = "laughing"
    for ns_person, (ns_folder, ns_prefix, ns_pose) in ns_d1_sprite_sets.items():
        ns_poses = dict(ns_d1_emotion_names[ns_person])
        ns_poses["neutral"] = "neutral"
        for ns_mood, ns_file_mood in ns_poses.items():
            ns_path = "mods/Nier sovyonok/sp/{0}/{1}/{2}_{1}_{3}.png".format(ns_folder, ns_pose, ns_prefix, ns_file_mood)
            # Equal displayed height, preserving original aspect ratios.
            ns_height = 1672 if ns_person == "nines" else 1680
            ns_width = 941 if ns_person == "nines" else 945
            renpy.image("ns_d1_" + ns_person + " " + ns_mood,
                im.Scale(ns_path, int(ns_width * 1680.0 / ns_height), 1680))

    ns_d1_work_labels = {"nines": "ns_d1_s9a", "twob": "ns_d1_s9b", "a2": "ns_d1_s9c", "sixo": "ns_d1_s9d", "twentyone": "ns_d1_s9e", "twins": "ns_d1_s9f"}

    def ns_d1_audio(music, ambience, interior=False):
        # Music marks only a few scenes; None fades the current track out so
        # nothing from a previous scene leaks into the next one. The wanted
        # track is kept in saved state, so a repeat request never restarts it.
        # (An empty request also stops anything left over, e.g. from an old save.)
        if music != store.ns_d1_music or (not music and renpy.music.get_playing("music")):
            store.ns_d1_music = music
            if music:
                renpy.music.play(ns611_ost_path + ns611_ost_defaults.get(music, "gentle_breeze") + ".ogg", channel="music",
                                 fadeout=1.0, fadein=1.5, relative_volume=ns_music_gain)
            else:
                renpy.music.stop(channel="music", fadeout=1.5)
        if ambience:
            path = ns_bus_nature if interior else "sound/" + ambience + ".ogg"
            gain = ns_bus_exterior_gain if interior else ns_ambience_gain
            if renpy.music.get_playing("ambience") != path:
                renpy.music.play(path, channel="ambience", fadeout=0.6, fadein=0.8, relative_volume=gain)

# The original full-body PNGs stay intact. These three camera presets determine
# how much of a 1680-pixel normalized figure is visible above the dialogue panel.
# Middle is the dialogue default, as with original BL normal sprites: the lower
# legs extend below the screen. Far is reserved for explicit distant shots.
transform ns_far(pos=0.5):
    xpos pos
    xanchor 0.5
    ypos ns_scale(170)
    yanchor 0.0
    zoom ns_scale(0.52)

transform ns_middle(pos=0.5):
    xpos pos
    xanchor 0.5
    ypos ns_scale(75)
    yanchor 0.0
    zoom ns_scale(0.92)

transform ns_close(pos=0.5):
    xpos pos
    xanchor 0.5
    ypos ns_scale(20)
    yanchor 0.0
    zoom ns_scale(1.08)

screen ns_day1_clock():
    zorder 5
    text ("ДЕНЬ %d   /   %s" % (ns_current_day, ns_d1_time)):
        xpos 0.035
        ypos 0.025
        style "nier_ui_text"
        size 18
        color "#eee7d3"
        outlines [(1, "#171b17d0", 0, 1)]

screen ns_day1_complete():
    modal True
    vbox:
        align (0.5, 0.5)
        spacing 28
        text "ДЕНЬ 1 ЗАВЕРШЁН" style "nier_ui_text" color "#eee7d3" size 40 kerning 4 xalign 0.5
        text "Слава человечеству и котлетам" style "nier_ui_text" color "#d8d2bf" size 28 xalign 0.5
        textbutton "Вернуться в меню" style "nier_ui_button" text_style "nier_ui_button_text" action Return() xalign 0.5
    key "game_menu" action Return()

init python:
    def ns_space_edition_cast():
        """Перед общим dissolve разнести пересекающиеся фигуры, сохранив их порядок и образы."""
        import __builtin__ as builtin
        row = []
        for tag in renpy.get_showing_tags():
            if not tag.startswith("ns_d1_") or tag == "ns_d1_bg":
                continue
            ats = renpy.get_at_list(tag)
            if not ats:
                continue
            at = ats[0]
            pos = getattr(getattr(at, "context", None), "context", {}).get("pos", at.state.xpos)
            if pos is None:
                continue
            row.append((pos if isinstance(pos, float) else pos / float(config.screen_width), tag))
        row.sort()
        count = len(row)
        if count < 2:
            return
        # В среднем плане плечи занимают около пятой части экрана.
        slots = {2: (.28,.72), 3: (.16,.5,.84)}.get(count)
        if slots and builtin.all(b[0]-a[0] >= .24 for a,b in zip(row,row[1:])):
            return
        for index, (old, tag) in enumerate(row):
            if slots:
                at = ns_middle(slots[index])
            else:
                scale = builtin.min(ns_scale(.92), config.screen_width*.95/(count*945.0))
                at = Transform(xpos=(index+.5)/count, xanchor=.5, ypos=ns_scale(75), yanchor=0., zoom=scale)
            attrs = renpy.get_attributes(tag) or ()
            if attrs:
                renpy.show(("ns_ed_"+tag[6:],)+tuple(attrs), tag=tag, at_list=[at])
            else:
                # show expression не записывает атрибуты костюма.
                shown = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
                renpy.show(tag, what=shown.child, tag=tag, at_list=[at])
