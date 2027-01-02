# -*- coding: utf-8 -*-
# Optional 9S video graph: validated WebM VP9 side-mask. Original sprites remain available.
default ns_video_nines_state = None
default ns_video_nines_view = None
default ns_video_nines_transition_armed = False
default ns_video_nines_queue = None
init 101 python:
    import sys as ns_video_sys
    ns_video_builtin = __import__("builtins" if ns_video_sys.version_info[0] >= 3 else "__builtin__")
    try:
        ns_video_text_types = (ns_video_builtin.basestring,)
    except AttributeError:
        ns_video_text_types = (ns_video_builtin.str,)
    ns_video_nines_states = {'pioneer_idle_neutral': ('neutral', 'video_sprites/nines/neutral.webp', 'video_sprites/nines/neutral_loop.webm'), 'pioneer_idle_gentle_smile': ('smile', 'video_sprites/nines/smile.webp', 'video_sprites/nines/smile_loop.webm'), 'pioneer_idle_happy': ('happy', 'video_sprites/nines/happy.webp', 'video_sprites/nines/happy_loop.webm'), 'pioneer_thinking_thoughtful': ('thoughtful', 'video_sprites/nines/thoughtful.webp', 'video_sprites/nines/thoughtful_loop.webm'), 'pioneer_reading_gentle_smile': ('reading', 'video_sprites/nines/reading.webp', 'video_sprites/nines/reading_loop.webm'), 'pioneer_idle_surprised': ('surprised', 'video_sprites/nines/surprised.webp', 'video_sprites/nines/surprised_loop.webm'), 'automata_idle_worried': ('automata_worried', 'video_sprites/nines/automata_worried.webp', 'video_sprites/nines/automata_worried_loop.webm'), 'automata_thinking_thoughtful': ('automata_thoughtful', 'video_sprites/nines/automata_thoughtful.webp', 'video_sprites/nines/automata_thoughtful_loop.webm'), 'automata_idle_neutral': ('automata_neutral', 'video_sprites/nines/automata_neutral.webp', 'video_sprites/nines/automata_neutral_loop.webm'), 'pioneer_reading_neutral': ('reading_neutral', 'video_sprites/nines/reading_neutral.webp', 'video_sprites/nines/reading_neutral_loop.webm'), 'pioneer_reading_happy': ('reading_happy', 'video_sprites/nines/reading_happy.webp', 'video_sprites/nines/reading_happy_loop.webm'), 'pioneer_reading_thoughtful': ('reading_thoughtful', 'video_sprites/nines/reading_thoughtful.webp', 'video_sprites/nines/reading_thoughtful_loop.webm'), 'pioneer_reading_surprised': ('reading_surprised', 'video_sprites/nines/reading_surprised.webp', 'video_sprites/nines/reading_surprised_loop.webm'), 'pioneer_shy_embarrassed': ('shy', 'video_sprites/nines/shy.webp', 'video_sprites/nines/shy_loop.webm')}
    ns_video_nines_edges = {('pioneer_idle_neutral', 'pioneer_idle_gentle_smile'): ('neutral_to_smile', 'video_sprites/nines/neutral_to_smile.webm', 5.041666666666667, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_idle_neutral'): ('smile_to_neutral', 'video_sprites/nines/smile_to_neutral.webm', 5.041666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_idle_happy'): ('smile_to_happy', 'video_sprites/nines/smile_to_happy.webm', 6.333333333333333, 'video_sprites/nines/smile.webp', 'video_sprites/nines/happy.webp', 'happy', 'video_sprites/nines/happy_loop.webm'), ('pioneer_idle_happy', 'pioneer_idle_gentle_smile'): ('happy_to_smile', 'video_sprites/nines/happy_to_smile.webm', 6.333333333333333, 'video_sprites/nines/happy.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_thinking_thoughtful'): ('smile_to_thoughtful', 'video_sprites/nines/smile_to_thoughtful.webm', 11.041666666666666, 'video_sprites/nines/smile.webp', 'video_sprites/nines/thoughtful.webp', 'thoughtful', 'video_sprites/nines/thoughtful_loop.webm'), ('pioneer_thinking_thoughtful', 'pioneer_idle_gentle_smile'): ('thoughtful_to_smile', 'video_sprites/nines/thoughtful_to_smile.webm', 11.041666666666666, 'video_sprites/nines/thoughtful.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_reading_gentle_smile'): ('smile_to_reading', 'video_sprites/nines/smile_to_reading.webm', 6.5, 'video_sprites/nines/smile.webp', 'video_sprites/nines/reading.webp', 'reading', 'video_sprites/nines/reading_loop.webm'), ('pioneer_reading_gentle_smile', 'pioneer_idle_gentle_smile'): ('reading_to_smile', 'video_sprites/nines/reading_to_smile.webm', 6.5, 'video_sprites/nines/reading.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_happy', 'pioneer_idle_neutral'): ('happy_to_neutral', 'video_sprites/nines/happy_to_neutral.webm', 4.833333333333333, 'video_sprites/nines/happy.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_idle_neutral', 'pioneer_idle_happy'): ('neutral_to_happy', 'video_sprites/nines/neutral_to_happy.webm', 4.833333333333333, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/happy.webp', 'happy', 'video_sprites/nines/happy_loop.webm'), ('pioneer_idle_neutral', 'pioneer_thinking_thoughtful'): ('neutral_to_thoughtful', 'video_sprites/nines/neutral_to_thoughtful.webm', 3.9583333333333335, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/thoughtful.webp', 'thoughtful', 'video_sprites/nines/thoughtful_loop.webm'), ('pioneer_thinking_thoughtful', 'pioneer_idle_neutral'): ('thoughtful_to_neutral', 'video_sprites/nines/thoughtful_to_neutral.webm', 3.9583333333333335, 'video_sprites/nines/thoughtful.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_idle_surprised'): ('smile_to_surprised', 'video_sprites/nines/smile_to_surprised.webm', 4.666666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/surprised.webp', 'surprised', 'video_sprites/nines/surprised_loop.webm'), ('pioneer_idle_surprised', 'pioneer_idle_gentle_smile'): ('surprised_to_smile', 'video_sprites/nines/surprised_to_smile.webm', 4.666666666666667, 'video_sprites/nines/surprised.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_neutral', 'pioneer_idle_surprised'): ('neutral_to_surprised', 'video_sprites/nines/neutral_to_surprised.webm', 3.9583333333333335, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/surprised.webp', 'surprised', 'video_sprites/nines/surprised_loop.webm'), ('pioneer_idle_surprised', 'pioneer_idle_neutral'): ('surprised_to_neutral', 'video_sprites/nines/surprised_to_neutral.webm', 3.9583333333333335, 'video_sprites/nines/surprised.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_idle_happy', 'pioneer_idle_surprised'): ('happy_to_surprised', 'video_sprites/nines/happy_to_surprised.webm', 6.708333333333333, 'video_sprites/nines/happy.webp', 'video_sprites/nines/surprised.webp', 'surprised', 'video_sprites/nines/surprised_loop.webm'), ('pioneer_idle_surprised', 'pioneer_idle_happy'): ('surprised_to_happy', 'video_sprites/nines/surprised_to_happy.webm', 6.708333333333333, 'video_sprites/nines/surprised.webp', 'video_sprites/nines/happy.webp', 'happy', 'video_sprites/nines/happy_loop.webm'), ('automata_idle_worried', 'automata_thinking_thoughtful'): ('automata_worried_to_thoughtful', 'video_sprites/nines/automata_worried_to_thoughtful.webm', 4.416666666666667, 'video_sprites/nines/automata_worried.webp', 'video_sprites/nines/automata_thoughtful.webp', 'automata_thoughtful', 'video_sprites/nines/automata_thoughtful_loop.webm'), ('automata_thinking_thoughtful', 'automata_idle_worried'): ('automata_thoughtful_to_worried', 'video_sprites/nines/automata_thoughtful_to_worried.webm', 4.416666666666667, 'video_sprites/nines/automata_thoughtful.webp', 'video_sprites/nines/automata_worried.webp', 'automata_worried', 'video_sprites/nines/automata_worried_loop.webm'), ('pioneer_idle_neutral', 'pioneer_reading_neutral'): ('neutral_to_reading_neutral', 'video_sprites/nines/neutral_to_reading_neutral.webm', 7.541666666666667, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/reading_neutral.webp', 'reading_neutral', 'video_sprites/nines/reading_neutral_loop.webm'), ('pioneer_reading_neutral', 'pioneer_idle_neutral'): ('reading_neutral_to_neutral', 'video_sprites/nines/reading_neutral_to_neutral.webm', 7.541666666666667, 'video_sprites/nines/reading_neutral.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_reading_happy'): ('smile_to_reading_happy', 'video_sprites/nines/smile_to_reading_happy.webm', 4.916666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/reading_happy.webp', 'reading_happy', 'video_sprites/nines/reading_happy_loop.webm'), ('pioneer_reading_happy', 'pioneer_idle_gentle_smile'): ('reading_happy_to_smile', 'video_sprites/nines/reading_happy_to_smile.webm', 4.916666666666667, 'video_sprites/nines/reading_happy.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_reading_happy', 'pioneer_reading_thoughtful'): ('reading_happy_to_thoughtful', 'video_sprites/nines/reading_happy_to_thoughtful.webm', 4.916666666666667, 'video_sprites/nines/reading_happy.webp', 'video_sprites/nines/reading_thoughtful.webp', 'reading_thoughtful', 'video_sprites/nines/reading_thoughtful_loop.webm'), ('pioneer_reading_thoughtful', 'pioneer_reading_happy'): ('reading_thoughtful_to_happy', 'video_sprites/nines/reading_thoughtful_to_happy.webm', 4.916666666666667, 'video_sprites/nines/reading_thoughtful.webp', 'video_sprites/nines/reading_happy.webp', 'reading_happy', 'video_sprites/nines/reading_happy_loop.webm'), ('pioneer_reading_neutral', 'pioneer_reading_surprised'): ('reading_neutral_to_surprised', 'video_sprites/nines/reading_neutral_to_surprised.webm', 4.0, 'video_sprites/nines/reading_neutral.webp', 'video_sprites/nines/reading_surprised.webp', 'reading_surprised', 'video_sprites/nines/reading_surprised_loop.webm'), ('pioneer_reading_surprised', 'pioneer_reading_neutral'): ('reading_surprised_to_neutral', 'video_sprites/nines/reading_surprised_to_neutral.webm', 4.0, 'video_sprites/nines/reading_surprised.webp', 'video_sprites/nines/reading_neutral.webp', 'reading_neutral', 'video_sprites/nines/reading_neutral_loop.webm'), ('pioneer_idle_happy', 'pioneer_thinking_thoughtful'): ('idle_happy_to_thinking_thoughtful', 'video_sprites/nines/idle_happy_to_thinking_thoughtful.webm', 5.25, 'video_sprites/nines/happy.webp', 'video_sprites/nines/thoughtful.webp', 'thoughtful', 'video_sprites/nines/thoughtful_loop.webm'), ('pioneer_thinking_thoughtful', 'pioneer_idle_happy'): ('thinking_thoughtful_to_idle_happy', 'video_sprites/nines/thinking_thoughtful_to_idle_happy.webm', 5.25, 'video_sprites/nines/thoughtful.webp', 'video_sprites/nines/happy.webp', 'happy', 'video_sprites/nines/happy_loop.webm'), ('pioneer_reading_surprised', 'pioneer_idle_gentle_smile'): ('reading_surprised_to_idle_gentle_smile', 'video_sprites/nines/reading_surprised_to_idle_gentle_smile.webm', 5.791666666666667, 'video_sprites/nines/reading_surprised.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_reading_surprised'): ('idle_gentle_smile_to_reading_surprised', 'video_sprites/nines/idle_gentle_smile_to_reading_surprised.webm', 5.791666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/reading_surprised.webp', 'reading_surprised', 'video_sprites/nines/reading_surprised_loop.webm'), ('pioneer_reading_thoughtful', 'pioneer_idle_gentle_smile'): ('reading_thoughtful_to_idle_gentle_smile', 'video_sprites/nines/reading_thoughtful_to_idle_gentle_smile.webm', 5.916666666666667, 'video_sprites/nines/reading_thoughtful.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_reading_thoughtful'): ('idle_gentle_smile_to_reading_thoughtful', 'video_sprites/nines/idle_gentle_smile_to_reading_thoughtful.webm', 5.916666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/reading_thoughtful.webp', 'reading_thoughtful', 'video_sprites/nines/reading_thoughtful_loop.webm'), ('pioneer_reading_neutral', 'pioneer_reading_gentle_smile'): ('reading_neutral_to_reading_gentle_smile', 'video_sprites/nines/reading_neutral_to_reading_gentle_smile.webm', 7.541666666666667, 'video_sprites/nines/reading_neutral.webp', 'video_sprites/nines/reading.webp', 'reading', 'video_sprites/nines/reading_loop.webm'), ('pioneer_reading_gentle_smile', 'pioneer_reading_neutral'): ('reading_gentle_smile_to_reading_neutral', 'video_sprites/nines/reading_gentle_smile_to_reading_neutral.webm', 7.541666666666667, 'video_sprites/nines/reading.webp', 'video_sprites/nines/reading_neutral.webp', 'reading_neutral', 'video_sprites/nines/reading_neutral_loop.webm'), ('pioneer_idle_neutral', 'pioneer_reading_thoughtful'): ('idle_neutral_to_reading_thoughtful', 'video_sprites/nines/idle_neutral_to_reading_thoughtful.webm', 8.416666666666666, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/reading_thoughtful.webp', 'reading_thoughtful', 'video_sprites/nines/reading_thoughtful_loop.webm'), ('pioneer_reading_thoughtful', 'pioneer_idle_neutral'): ('reading_thoughtful_to_idle_neutral', 'video_sprites/nines/reading_thoughtful_to_idle_neutral.webm', 8.416666666666666, 'video_sprites/nines/reading_thoughtful.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm'), ('pioneer_reading_thoughtful', 'pioneer_reading_gentle_smile'): ('reading_thoughtful_to_reading_gentle_smile', 'video_sprites/nines/reading_thoughtful_to_reading_gentle_smile.webm', 4.875, 'video_sprites/nines/reading_thoughtful.webp', 'video_sprites/nines/reading.webp', 'reading', 'video_sprites/nines/reading_loop.webm'), ('pioneer_reading_gentle_smile', 'pioneer_reading_thoughtful'): ('reading_gentle_smile_to_reading_thoughtful', 'video_sprites/nines/reading_gentle_smile_to_reading_thoughtful.webm', 4.875, 'video_sprites/nines/reading.webp', 'video_sprites/nines/reading_thoughtful.webp', 'reading_thoughtful', 'video_sprites/nines/reading_thoughtful_loop.webm'), ('pioneer_reading_neutral', 'pioneer_idle_gentle_smile'): ('reading_neutral_to_idle_gentle_smile', 'video_sprites/nines/reading_neutral_to_idle_gentle_smile.webm', 6.666666666666667, 'video_sprites/nines/reading_neutral.webp', 'video_sprites/nines/smile.webp', 'smile', 'video_sprites/nines/smile_loop.webm'), ('pioneer_idle_gentle_smile', 'pioneer_reading_neutral'): ('idle_gentle_smile_to_reading_neutral', 'video_sprites/nines/idle_gentle_smile_to_reading_neutral.webm', 6.666666666666667, 'video_sprites/nines/smile.webp', 'video_sprites/nines/reading_neutral.webp', 'reading_neutral', 'video_sprites/nines/reading_neutral_loop.webm'), ('pioneer_idle_neutral', 'pioneer_reading_gentle_smile'): ('idle_neutral_to_reading_gentle_smile', 'video_sprites/nines/idle_neutral_to_reading_gentle_smile.webm', 6.666666666666667, 'video_sprites/nines/neutral.webp', 'video_sprites/nines/reading.webp', 'reading', 'video_sprites/nines/reading_loop.webm'), ('pioneer_reading_gentle_smile', 'pioneer_idle_neutral'): ('reading_gentle_smile_to_idle_neutral', 'video_sprites/nines/reading_gentle_smile_to_idle_neutral.webm', 6.666666666666667, 'video_sprites/nines/reading.webp', 'video_sprites/nines/neutral.webp', 'neutral', 'video_sprites/nines/neutral_loop.webm')}
    ns_video_nines_movies = {}
    ns_video_nines_stills = {}
    ns_video_nines_channels = {}
    def ns_video_nines_still(path):
        if path not in ns_video_nines_stills:
            ns_video_nines_stills[path] = Transform(ns_asset_root + path, xysize=(941,1672))
        return ns_video_nines_stills[path]
    def ns_video_nines_movie(key, path, start, end, loop):
        if key not in ns_video_nines_movies:
            channel = "ns_vid_9s_" + key
            renpy.music.register_channel(channel, mixer="sfx", loop=False, movie=True)
            ns_video_nines_channels[key] = channel
            ns_video_nines_movies[key] = Transform(Movie(size=None, play=ns_asset_root + path, side_mask=True, channel=channel, loop=loop, start_image=ns_video_nines_still(start), image=ns_video_nines_still(end)), xysize=(941,1672))
        return ns_video_nines_movies[key]
    ns_video_nines_safe_states = {}
    ns_video_nines_safe_edges = {}
    for ns_vid_state, ns_vid_info in ns_video_nines_states.items():
        ns_vid_key, ns_vid_still, ns_vid_file = ns_vid_info
        if renpy.loadable(ns_asset_root + ns_vid_still) and renpy.loadable(ns_asset_root + ns_vid_file):
            ns_video_nines_safe_states[ns_vid_state] = (ns_video_nines_still(ns_vid_still), ns_video_nines_movie(ns_vid_key, ns_vid_file, ns_vid_still, ns_vid_still, True))
    for ns_vid_edge, ns_vid_info in ns_video_nines_edges.items():
        ns_vid_key, ns_vid_file, ns_vid_duration, ns_vid_start, ns_vid_end, ns_vid_loopkey, ns_vid_loopfile = ns_vid_info
        if ns_vid_edge[0] in ns_video_nines_safe_states and ns_vid_edge[1] in ns_video_nines_safe_states and ns_video_builtin.all(renpy.loadable(ns_asset_root + p) for p in (ns_vid_file, ns_vid_start, ns_vid_end, ns_vid_loopfile)):
            ns_video_nines_safe_edges[ns_vid_edge] = (ns_video_nines_movie(ns_vid_key, ns_vid_file, ns_vid_start, ns_vid_end, False), ns_vid_duration, ns_video_nines_movie(ns_vid_loopkey, ns_vid_loopfile, ns_vid_end, ns_vid_end, True))
    def ns_video_nines_choose(st, at, old, target):
        static, loop = ns_video_nines_safe_states[target]
        if persistent.ns_sprite_reduce_fx:
            store.ns_video_nines_transition_armed = False
            native = renpy.get_registered_image(("ns_ed_nines",target))
            return (native if native is not None else static), .10
        if not ns_video_transitions_enabled():
            store.ns_video_nines_transition_armed = False
            return loop, .10
        edge = ns_video_nines_safe_edges.get((old,target)) if store.ns_video_nines_transition_armed else None
        if edge is not None:
            if st < edge[1]:
                return edge[0], ns_video_builtin.min(.08, edge[1] - st)
            return edge[2], .10
        return loop, .10
    # Keep one active movie until its natural endpoint; coalesce rapid requests.
    # Queue is a rollback-safe tuple: (settled, destination, phase, phase_start, last_at).
    def ns_video_nines_queued_choose(st, at):
        desired = store.ns_video_nines_state
        if desired not in ns_video_nines_safe_states:
            return Solid((0,0,0,0)), .10
        static, loop = ns_video_nines_safe_states[desired]
        if ns_video_builtin.getattr(renpy, 'predicting', lambda: False)():
            return loop, .10
        at = renpy.display.core.get_time()
        if persistent.ns_sprite_reduce_fx:
            store.ns_video_nines_queue = (desired, None, 'idle', at, at)
            store.ns_video_nines_transition_armed = False
            native = renpy.get_registered_image(('ns_ed_nines',desired))
            return (native if native is not None else static), .10
        if not ns_video_transitions_enabled():
            store.ns_video_nines_queue = (desired, None, 'idle', at, at)
            store.ns_video_nines_transition_armed = False
            return loop, .10
        q = store.ns_video_nines_queue
        if q is None:
            q = (desired, None, 'idle', at, at)
        settled, destination, phase, start, last = q
        if start is None:
            start = at
        if last is not None and at + .10 < last:
            # A show can reset the local animation clock once while preserving the visible object. Preserve elapsed phase time.
            start = at - ns_video_builtin.max(0.0, last-start)
        if phase == 'edge':
            edge = ns_video_nines_safe_edges.get((settled,destination))
            if edge is not None and at - start < edge[1]:
                store.ns_video_nines_queue = (settled,destination,phase,start,at)
                return edge[0], ns_video_builtin.min(.08, edge[1] - (at-start))
            settled, destination, phase, start = destination, None, 'settle', at
        if settled not in ns_video_nines_safe_states:
            settled, destination, phase, start = desired, None, 'idle', at
        if phase == 'settle' and at-start < .30:
            store.ns_video_nines_queue = (settled,None,phase,start,at)
            return ns_video_nines_safe_states[settled][1], .05
        if settled != desired:
            next_state = desired
            edge = ns_video_nines_safe_edges.get((settled,next_state))
            if edge is None:
                # A coalesced request may not have a direct scripted edge. Use a real idle bridge only if both legs exist.
                for hub in ('pioneer_idle_neutral','pioneer_idle_gentle_smile','automata_idle_neutral'):
                    if hub != settled and hub != desired and (settled,hub) in ns_video_nines_safe_edges and (hub,desired) in ns_video_nines_safe_edges:
                        next_state = hub
                        edge = ns_video_nines_safe_edges[(settled,hub)]
                        break
            if edge is not None:
                store.ns_video_nines_queue = (settled,next_state,'edge',at,at)
                return edge[0], .08
            settled = desired
        store.ns_video_nines_queue = (settled,None,'idle',at,at)
        return ns_video_nines_safe_states[settled][1], .10
    ns_video_nines_upstream_show = config.show
    def ns_video_nines_story_show(name, *args, **kwargs):
        what = kwargs.get("what")
        if ns_video_builtin.isinstance(what, ns_video_text_types):
            parts = what.split()
        elif ns_video_builtin.isinstance(name, ns_video_text_types):
            parts = name.split()
        else:
            parts = ns_video_builtin.list(name)
        ref_name = ns_video_builtin.getattr(what, "name", None)
        if ns_video_builtin.isinstance(ref_name, (ns_video_builtin.tuple,ns_video_builtin.list)) and ns_video_builtin.len(ref_name)>1 and ref_name[0] == "ns_ed_nines":
            parts = ns_video_builtin.list(ref_name)
        tag = kwargs.get("tag") or (parts[0] if parts else None)
        layer = kwargs.get("layer")
        if tag != "ns_d1_nines" or layer not in (None,"master"):
            return ns_video_nines_upstream_show(name, *args, **kwargs)
        visible = ns_video_builtin.bool(renpy.showing(tag))
        old = store.ns_video_nines_state if visible else None
        if not parts or parts[0] != "ns_ed_nines":
            store.ns_video_nines_state = None
            store.ns_video_nines_view = None
            store.ns_video_nines_queue = None
            return ns_video_nines_upstream_show(name,*args,**kwargs)
        if ns_video_builtin.len(parts) > 1:
            target = parts[1]
        elif old is not None:
            target = old
        else:
            return ns_video_nines_upstream_show(name,*args,**kwargs)
        if target not in ns_video_nines_safe_states:
            store.ns_video_nines_state = target
            store.ns_video_nines_view = None
            store.ns_video_nines_queue = None
            return ns_video_nines_upstream_show(name,*args,**kwargs)
        if visible and store.ns_video_nines_view is not None and store.ns_video_nines_queue is not None:
            view = store.ns_video_nines_view
        else:
            store.ns_video_nines_transition_armed = (not persistent.ns_sprite_reduce_fx and ns_video_transitions_enabled())
            store.ns_video_nines_queue = (target,None,'idle',None,None)
            view = DynamicDisplayable(ns_video_nines_queued_choose)
        store.ns_video_nines_state = target
        store.ns_video_nines_view = view
        kwargs["what"] = view
        return ns_video_nines_upstream_show(("ns_ed_nines",target), *args, **kwargs)
    ns_graphics_sprite_animation_available = ns_graphics_sprite_animation_available or ns_video_builtin.bool(ns_video_nines_safe_states)
    ns_graphics_video_transitions_available = ns_graphics_video_transitions_available or ns_video_builtin.bool(ns_video_nines_safe_edges)
    config.show = ns_video_nines_story_show
