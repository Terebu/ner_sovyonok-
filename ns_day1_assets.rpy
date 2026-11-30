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

default r_nines = 0
default r_twob = 0
default r_a2 = 0
default r_white = 0
default r_sixo = 0
default r_twentyone = 0
default r_devola = 0
default r_popola = 0
default first_visit_d1 = None
default lunch_d1 = None
default work_d1 = None
default nines_first_friendship = False
default twob_respect_work = False
default a2_first_contact = False
default commander_first_task = False
default library_known = False
default met_a2 = False
default met_sixo = False
default met_twentyone = False
default ns_d1_cast = []
default ns_d1_distances = {}
default ns_d1_time = "10:30"
default ns_d1_scene_name = ""
default ns_d1_finished = False
default ns_d1_music = None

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

    def ns_reset_day1():
        store.ns_audio_levels = {}
        store.ns_known_names = []
        store.ns_revision_positions = {}
        store.ns_revision_moods = {}
        for key in ("r_nines", "r_twob", "r_a2", "r_white", "r_sixo", "r_twentyone", "r_devola", "r_popola"):
            setattr(store, key, 0)
        for key in ("first_visit_d1", "lunch_d1", "work_d1"):
            setattr(store, key, None)
        for key in ("nines_first_friendship", "twob_respect_work", "a2_first_contact", "commander_first_task", "library_known", "met_a2", "met_sixo", "met_twentyone", "ns_d1_finished"):
            setattr(store, key, False)
        store.ns_d1_cast = []
        store.ns_d1_distances = {}
        store.ns_d1_music = None

    def ns_d1_set_cast(people, transition=True):
        for person in store.ns_d1_cast:
            if person in ns_d1_sprite_sets:
                renpy.hide("ns_d1_" + person)
        store.ns_d1_cast = list(people)
        store.ns_d1_distances = {person: "middle" for person in people}
        visible = [person for person in people if person in ns_d1_sprite_sets]
        positions = {1: [0.5], 2: [0.29, 0.71], 3: [0.19, 0.5, 0.81]}.get(len(visible), [])
        for person, position in zip(visible, positions):
            renpy.show("ns_d1_" + person + " neutral", at_list=[ns_middle(position)])
        if transition:
            renpy.with_statement(Dissolve(0.25))

    def ns_d1_shot(person, distance="middle", mood="neutral"):
        if person not in store.ns_d1_cast or person not in ns_d1_sprite_sets:
            return
        visible = [p for p in store.ns_d1_cast if p in ns_d1_sprite_sets]
        positions = {1: [0.5], 2: [0.29, 0.71], 3: [0.19, 0.5, 0.81]}[len(visible)]
        position = positions[visible.index(person)]
        shot = {"far": ns_far, "middle": ns_middle, "close": ns_close}[distance]
        store.ns_d1_distances[person] = distance
        renpy.show("ns_d1_" + person + " " + mood, at_list=[shot(position)])
        renpy.with_statement(Dissolve(0.25))

    def ns_d1_expression(person, mood):
        if person in store.ns_d1_cast and person in ns_d1_sprite_sets:
            if renpy.get_attributes("ns_d1_" + person) == (mood,):
                return
            renpy.show("ns_d1_" + person + " " + mood)
            renpy.with_statement(Dissolve(0.18))

    def ns_d1_location(background, people, time=None):
        renpy.scene()
        renpy.show("ns_d1_bg " + background)
        ns_d1_set_cast(people, transition=False)
        if time:
            store.ns_d1_time = time
        renpy.with_statement(Dissolve(0.35))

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
    ypos 170
    yanchor 0.0
    zoom 0.52

transform ns_middle(pos=0.5):
    xpos pos
    xanchor 0.5
    ypos 75
    yanchor 0.0
    zoom 0.92

transform ns_close(pos=0.5):
    xpos pos
    xanchor 0.5
    ypos 20
    yanchor 0.0
    zoom 1.08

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
